from __future__ import annotations

import os
import sys
import time
from types import SimpleNamespace

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from benchmark_suite import (
    DEFAULT_DDMIN_TIME_LIMIT_SECONDS,
    PARTITIONS,
    _collect_records,
    _resume_checkpoint,
    ensure_bugsinpy_container,
    ranking_metrics,
)
from execution_records import CandidateEvaluation, Outcome, SourceLocation
from ddmin_loc_adapter import _load_original_ddmin_module


def test_ranking_metrics_report_ties_and_exam_score():
    ranking = [
        SimpleNamespace(location=SourceLocation("code.py", 1), score=0.9),
        SimpleNamespace(location=SourceLocation("code.py", 2), score=0.8),
        SimpleNamespace(location=SourceLocation("code.py", 3), score=0.8),
        SimpleNamespace(location=SourceLocation("code.py", 4), score=0.1),
    ]

    metrics = ranking_metrics(ranking, {SourceLocation("code.py", 3)})

    assert metrics.deterministic_rank == 3
    assert metrics.tie_best_rank == 2
    assert metrics.tie_worst_rank == 3
    assert metrics.tie_average_rank == 2.5
    assert metrics.exam_score == 0.625
    assert metrics.inspect_at_1 is False
    assert metrics.inspect_at_3 is True


def test_all_comparison_partitions_are_enabled_by_default():
    assert PARTITIONS == ("baseline_hdd", "weighted_hdd", "ddmin_loc", "hdd_ddmin_loc")
    assert DEFAULT_DDMIN_TIME_LIMIT_SECONDS == 900


def test_container_is_started_when_it_is_stopped(monkeypatch):
    calls = []

    def fake_run(command, **kwargs):
        calls.append(command)
        if command[1] == "inspect":
            return SimpleNamespace(returncode=0, stdout="false\n", stderr="")
        return SimpleNamespace(returncode=0, stdout="bugsinpy_bg\n", stderr="")

    monkeypatch.setattr("benchmark_suite.subprocess.run", fake_run)

    ensure_bugsinpy_container()

    assert calls == [
        ["docker", "inspect", "-f", "{{.State.Running}}", "bugsinpy_bg"],
        ["docker", "start", "bugsinpy_bg"],
    ]


@pytest.mark.parametrize("partition", ["ddmin_loc", "hdd_ddmin_loc"])
def test_reduction_deadline_keeps_completed_candidates(partition):
    _load_original_ddmin_module()
    calls = []

    def evaluate(candidate):
        calls.append(candidate)
        if len(calls) > 1:
            time.sleep(2)
        return CandidateEvaluation(Outcome.FAIL)

    runtime = SimpleNamespace(
        structured_input=[1, 2], serializer=str,
        evaluator=evaluate, serialized_evaluator=evaluate,
    )
    case = SimpleNamespace(build_runtime=lambda **kwargs: runtime)
    _, records, timed_out, elapsed, _ = _collect_records(case, partition, 30, 0.25)

    assert timed_out
    assert len(calls) == 2
    assert len(records) == 1
    assert records[0].outcome == Outcome.FAIL
    assert 0.25 <= elapsed < 1.5


def test_resume_keeps_committed_pairs_and_saves_interrupted_evidence(tmp_path):
    completed = "black_1,ddmin_loc"
    interrupted = "black_1,hdd_ddmin_loc"
    status = tmp_path / "all_bugs_status.csv"
    status.write_text(f"case,partition,status,verification_outcome\n{completed},COMPLETED,FAIL\n")
    for name in ("all_bugs_metrics.csv", "all_bugs_rankings.csv"):
        (tmp_path / name).write_text(f"case,partition,formula\n{completed},ochiai\n{interrupted},ochiai\n")
    records_dir = tmp_path / "execution_records"
    records_dir.mkdir()
    committed = records_dir / "black_1__ddmin_loc.jsonl"
    unfinished = records_dir / "black_1__hdd_ddmin_loc.jsonl"
    committed.write_text("completed evidence\n")
    unfinished.write_text("interrupted evidence\n")

    pairs = {("black_1", "ddmin_loc"), ("black_1", "hdd_ddmin_loc")}
    assert _resume_checkpoint(tmp_path, pairs) == {("black_1", "ddmin_loc")}
    assert committed.read_text() == "completed evidence\n"
    assert not unfinished.exists()
    saved, = (tmp_path / "interrupted_attempts").glob("*.jsonl")
    assert saved.read_text() == "interrupted evidence\n"
    for name in ("all_bugs_metrics.csv", "all_bugs_rankings.csv"):
        assert (tmp_path / name).read_text() == f"case,partition,formula\n{completed},ochiai\n"

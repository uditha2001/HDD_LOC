"""Rebuild the two Raw SBFL experiment reports from the archived benchmark."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from dataclasses import dataclass
from math import isclose
from pathlib import Path
from statistics import mean, median, stdev

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from benchmark_cases import CASES_BY_KEY
from benchmark_suite import ranking_metrics
from execution_records import Outcome, read_execution_records_jsonl
from ground_truth import deleted_buggy_lines, executable_ground_truth
from passive_pipeline import DEFAULT_EXECUTION_BUDGETS
from spectrum_evidence import aggregate_observed_spectrum, build_evidence_pool, rank_observed_spectrum


LABELS = {
    "baseline_hdd": "Standard HDD",
    "weighted_hdd": "Weighted HDD",
    "ddmin_loc": "DDMIN-LOC (statement-level)",
    "hdd_ddmin_loc": "HDD + DDMIN-LOC",
}
FORMULAS = {"ochiai": "Ochiai", "jaccard": "Jaccard", "tarantula": "Tarantula", "dstar2": "DStar²"}
EXPERIMENTS = {
    "experiment_1_hdd_comparison": ("baseline_hdd", "weighted_hdd"),
    "experiment_2_ddmin_loc_comparison": ("ddmin_loc", "hdd_ddmin_loc"),
}
COLORS = dict(zip(LABELS, ("#0072B2", "#D55E00", "#0072B2", "#D55E00")))
OUTCOME_COLORS = {"pass": "#0072B2", "fail": "#009E73", "invalid": "#E69F00"}
THRESHOLDS = (1, 3, 5, 10)


@dataclass(frozen=True)
class Localization:
    exam: float
    inspect: tuple[bool, ...]
    fault_rank: int
    tie_average_rank: float
    covered: bool
    locations: str
    ranked_lines: int
    executions: int
    raw_evidence: int


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def budget_name(budget):
    return "Full" if budget is None else str(budget)


def percent(count, total):
    return 100 * count / total if total else 0


def load_results(source):
    config = json.loads((source / "run_config.json").read_text(encoding="utf-8"))
    cases = tuple(config["cases"])
    archived = {
        (r["case"], r["partition"], r["formula"], r["budget"]): r
        for r in read_csv(source / "all_bugs_metrics.csv")
        if r["method"] == "raw_sbfl"
    }
    status = {(r["case"], r["partition"]): r for r in read_csv(source / "all_bugs_status.csv")}
    if set(status) != {(case, method) for case in cases for method in LABELS}:
        raise ValueError("Archived status does not cover the configured experimental runs")

    scores = {}
    audit = []
    for key, row in status.items():
        case, method = key
        path = source / "execution_records" / f"{case}__{method}.jsonl"
        outcome_counts = {name: int(row[name]) for name in OUTCOME_COLORS}
        if row["status"] == "ERROR":
            if any(metric_key[:2] == key for metric_key in archived):
                raise ValueError(f"Error run has archived localization results: {key}")
            if path.exists():
                records = read_execution_records_jsonl(path)
                counts = Counter(record.outcome.value for record in records)
                audit.append(
                    f"- `{path.name}` contains {len(records)} retained records "
                    f"({counts['PASS']} PASS, {counts['FAIL']} FAIL, {counts['INVALID']} INVALID). "
                    f"The selected run reports {row['executions']} recorded executions and "
                    f"`{row['message']}`. The file is outside the selected error run's evidence."
                )
            continue
        if row["status"] not in {"COMPLETED", "TIME_LIMIT"}:
            raise ValueError(f"Unexpected run status: {key}, {row['status']}")
        records = read_execution_records_jsonl(path)
        actual = Counter(record.outcome.value.lower() for record in records)
        if len(records) != int(row["executions"]) or actual != Counter(outcome_counts):
            raise ValueError(f"Execution records disagree with the status CSV: {key}")
        if records and records[0].outcome != Outcome.FAIL:
            raise ValueError(f"The first execution did not reproduce the fault: {key}")

        case_spec = CASES_BY_KEY[case]
        weighting = "inverse_hdd" if method == "weighted_hdd" else "unit"
        budgets = (None,) if method in EXPERIMENTS["experiment_1_hdd_comparison"] else DEFAULT_EXECUTION_BUDGETS
        faults = None
        for budget in budgets:
            evidence = build_evidence_pool(records, deduplicate=False, budget=budget, weighting=weighting)
            spectra = aggregate_observed_spectrum(evidence)
            executions = len(records) if budget is None else min(budget, len(records))
            for formula in FORMULAS:
                ranking = rank_observed_spectrum(spectra, formula)
                if faults is None:
                    faults = executable_ground_truth(deleted_buggy_lines(case_spec.patch_path), case_spec.buggy_root)
                metrics = ranking_metrics(ranking, faults)
                inspect = tuple(getattr(metrics, f"inspect_at_{k}") for k in THRESHOLDS)
                if inspect != tuple(sorted(inspect)):
                    raise ValueError(f"Inspect thresholds are out of order: {key}, {formula}, {budget}")
                original = archived[(*key, formula, budget_name(budget).lower())]
                expected = {
                    "evidence_weighting": weighting,
                    "ranked_lines": len(ranking),
                    "fault_rank": metrics.deterministic_rank,
                    "faulty_line_covered": metrics.faulty_line_covered,
                    "executions_in_budget": executions,
                    "raw_evidence_count": len(evidence),
                    **{f"inspect_at_{k}": value for k, value in zip(THRESHOLDS, inspect)},
                }
                if (
                    any(original[field] != str(value) for field, value in expected.items())
                    or not isclose(float(original["exam_score"]), metrics.exam_score, abs_tol=1e-12)
                    or not isclose(float(original["tie_average_rank"]), metrics.tie_average_rank, abs_tol=1e-12)
                ):
                    raise ValueError(f"Recomputed Raw SBFL does not match the archive: {key}, {formula}, {budget}")
                locations = "; ".join(
                    f"{item.location.filename}:{item.location.line} (rank {rank})"
                    for rank, item in enumerate(ranking, 1) if item.location in faults
                )
                scores[(*key, formula, budget)] = Localization(
                    metrics.exam_score, inspect, metrics.deterministic_rank,
                    metrics.tie_average_rank, metrics.faulty_line_covered, locations,
                    len(ranking), executions, len(evidence),
                )
    return cases, status, scores, audit


def write_table(directory, name, rows, highlight=None):
    """Write matching CSV and Markdown views of a table."""
    header = list(rows[0])
    with (directory / f"{name}.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)

    def cells(values):
        return "| " + " | ".join(str(value).replace("|", r"\|").replace("\n", " ") for value in values) + " |"

    lines = [cells(header), cells(["---"] * len(header))]
    for index, row in enumerate(rows):
        values = [f"**{value}**" if highlight and highlight(index, field) else value for field, value in row.items()]
        lines.append(cells(values))
    (directory / f"{name}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_totals(status, cases, method):
    rows = [status[(case, method)] for case in cases]
    counts = Counter(row["status"] for row in rows)
    executions = sum(int(row["executions"]) for row in rows)
    outcomes = {name: sum(int(row[name]) for row in rows) for name in OUTCOME_COLORS}
    return {
        "Approach": LABELS[method], "Scheduled cases": len(rows),
        "Completed cases": counts["COMPLETED"], "Timeouts": counts["TIME_LIMIT"], "Errors": counts["ERROR"],
        "Recorded executions": executions,
        **{f"{name.upper()} count": count for name, count in outcomes.items()},
        **{f"{name.upper()} %": f"{percent(count, executions):.2f}" for name, count in outcomes.items()},
    }


def exam_statistics(values):
    q1, q3 = np.percentile(values, [25, 75])
    stats = {
        "Mean": mean(values), "Median": median(values),
        "Sample SD": stdev(values) if len(values) > 1 else 0.0,
        "Minimum": min(values), "Maximum": max(values), "Q1": q1, "Q3": q3, "IQR": q3 - q1,
    }
    return {label: f"{value:.6f}" for label, value in stats.items()}


def save_figure(fig, directory, name, caption):
    fig.text(0.02, 0.035, caption, fontsize=9, color="#333333", linespacing=1.4)
    fig.savefig(directory / f"{name}.png", dpi=300, facecolor="white")
    fig.savefig(directory / f"{name}.pdf", facecolor="white")
    plt.close(fig)


def execution_figures(directory, methods, totals, scheduled):
    cases = totals[0]["Scheduled cases"]
    labels = [LABELS[method] for method in methods]
    counts = [row["Recorded executions"] for row in totals]
    fig, ax = plt.subplots(figsize=(8, 4))
    fig.subplots_adjust(left=0.15, right=0.97, bottom=0.24, top=0.87)
    bars = ax.bar(labels, counts, color=[COLORS[m] for m in methods], width=0.46)
    ax.bar_label(bars, labels=[f"{count:,}" for count in counts], padding=4)
    ax.set(ylim=(0, max(counts) * 1.18), ylabel="Recorded candidate executions", title="Candidate execution counts")
    caption = f"Paired cohort (n = {cases} bugs)."
    if cases != scheduled[0]["Scheduled cases"]:
        all_counts = " and ".join(f"{row['Recorded executions']:,}" for row in scheduled)
        caption += f" Scheduled totals were {all_counts}, respectively."
    save_figure(fig, directory, "figure_a_candidate_executions", caption)

    fig, ax = plt.subplots(figsize=(9.5, 3.65))
    fig.subplots_adjust(left=0.30, right=0.86, bottom=0.37, top=0.85)
    left = np.zeros(len(methods))
    for name, color in OUTCOME_COLORS.items():
        widths = [percent(row[f"{name.upper()} count"], count) for row, count in zip(totals, counts)]
        ax.barh(labels, widths, left=left, color=color, height=0.46, label=name.upper())
        for index, width in enumerate(widths):
            if width >= 8:
                ax.text(left[index] + width / 2, index, f"{width:.2f}%", ha="center", va="center",
                        color="white" if name == "pass" else "#161616", fontsize=9, weight="bold")
        left += widths
    for index, count in enumerate(counts):
        ax.text(102, index, f"n = {count:,}", va="center")
    ax.invert_yaxis()
    ax.set(xlim=(0, 100), xlabel="Share of recorded executions (%)", title="Candidate outcome distribution")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.30), ncol=3, frameon=False)
    details = [
        f"{label}  " + "  |  ".join(
            f"{name.upper()} {row[f'{name.upper()} count']:,} ({row[f'{name.upper()} %']}%)"
            for name in OUTCOME_COLORS
        )
        for label, row in zip(labels, totals)
    ]
    save_figure(fig, directory, "figure_b_candidate_outcomes", "\n".join(details))


def exam_figure(directory, methods, paired, distributions):
    fig, ax = plt.subplots(figsize=(9, 5.2))
    fig.subplots_adjust(left=0.10, right=0.98, bottom=0.19, top=0.79)
    for index, method in enumerate(methods):
        color = COLORS[method]
        for i, formula in enumerate(FORMULAS):
            values = distributions[(method, formula)]
            position = i + (-0.19, 0.19)[index]
            ax.boxplot(
                values, positions=[position], widths=0.30, manage_ticks=False,
                patch_artist=True, showmeans=True, showfliers=False,
                boxprops={"facecolor": color, "alpha": 0.22, "edgecolor": color},
                medianprops={"color": color, "linewidth": 2},
                whiskerprops={"color": color}, capprops={"color": color},
                meanprops={"marker": "D", "markerfacecolor": "white", "markeredgecolor": "#222222", "markersize": 5},
                zorder=3,
            )
            ax.scatter(position + np.linspace(-0.09, 0.09, len(values)), values,
                       s=15, color=color, alpha=0.55, zorder=2, clip_on=False)
    ax.set(xticks=range(len(FORMULAS)), xticklabels=list(FORMULAS.values()),
           xlim=(-0.50, len(FORMULAS) - 0.50), ylim=(0, 1), ylabel="EXAM score")
    fig.suptitle("Full-budget EXAM score distributions", y=0.97, fontsize=15)
    fig.legend(handles=[
        *(Patch(facecolor=COLORS[m], alpha=0.45, label=LABELS[m]) for m in methods),
        Line2D([], [], marker="D", linestyle="none", markerfacecolor="white", markeredgecolor="#222222", label="Mean"),
    ], loc="upper center", bbox_to_anchor=(0.5, 0.91), ncol=3, frameon=False)
    save_figure(
        fig, directory, "figure_c_full_budget_exam",
        f"Paired Raw SBFL, n = {len(paired)} bug cases per approach and formula. Lower EXAM is better.\n"
        "Points show all bugs once, including outliers. Whiskers use the 1.5 × IQR rule.",
    )


def budget_figure(directory, methods, paired, scores):
    fig, axes = plt.subplots(2, 2, figsize=(9, 6.5), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.11, right=0.97, bottom=0.19, top=0.79, hspace=0.33, wspace=0.18)
    budgets = DEFAULT_EXECUTION_BUDGETS
    rows = []
    for ax, (formula, label) in zip(axes.flat, FORMULAS.items()):
        for method in methods:
            means = []
            for budget in budgets:
                average = mean(scores[(case, method, formula, budget)].exam for case in paired)
                means.append(average)
                rows.append({"SBFL Formula": label, "Approach": LABELS[method], "Budget": budget_name(budget),
                             "Cases": len(paired), "Mean EXAM": f"{average:.6f}"})
            ax.plot(range(len(budgets)), means, marker="o", markersize=4, color=COLORS[method], label=LABELS[method])
        ax.set(title=label, xticks=range(len(budgets)), xticklabels=[budget_name(b) for b in budgets], ylim=(0, 1))
    fig.suptitle("Effect of candidate-execution budget on EXAM", y=0.97, fontsize=15)
    fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.5, 0.91),
               ncol=2, frameon=False)
    fig.supylabel("Mean EXAM score", x=0.025, fontsize=10)
    fig.supxlabel("Candidate-execution budget", y=0.115, fontsize=10)
    save_figure(
        fig, directory, "figure_d_execution_budget",
        f"Raw SBFL, n = {len(paired)} paired bugs at each budget. Lower EXAM is better.\n"
        "Short runs contribute every available execution. Full uses all recorded executions per run.",
    )
    return rows


def runtime_report(figures, tables, status, methods, paired):
    rows = []
    for case in paired:
        for method in methods:
            run = status[(case, method)]
            if run.get("reduction_seconds"):
                rows.append({
                    "Case": case, "Approach": LABELS[method], "Run status": run["status"],
                    "Reduction seconds": float(run["reduction_seconds"]),
                })
    if not rows:
        return
    write_table(tables, "reduction_runtime", [
        {**row, "Reduction seconds": f"{row['Reduction seconds']:.3f}"} for row in rows
    ])
    write_table(tables, "reduction_runtime_summary", [
        {"Approach": LABELS[method], "Completed runs": len(times),
         "Time-limited observations": sum(
             row["Approach"] == LABELS[method] and row["Run status"] == "TIME_LIMIT" for row in rows
         ),
         "Median completion seconds": f"{median(times):.3f}" if times else "N/A",
         "Minimum completion seconds": f"{min(times):.3f}" if times else "N/A",
         "Maximum completion seconds": f"{max(times):.3f}" if times else "N/A"}
        for method in methods
        for times in [[row["Reduction seconds"] for row in rows
                       if row["Approach"] == LABELS[method] and row["Run status"] == "COMPLETED"]]
    ])
    fig, ax = plt.subplots(figsize=(9, 4.6))
    fig.subplots_adjust(left=0.31, right=0.97, bottom=0.30, top=0.86)
    for index, method in enumerate(methods):
        group = [row for row in rows if row["Approach"] == LABELS[method]]
        for row, position in zip(group, index + np.linspace(-0.17, 0.17, len(group))):
            complete = row["Run status"] == "COMPLETED"
            ax.scatter(row["Reduction seconds"], position, marker="o" if complete else ">",
                       color=COLORS[method], facecolor=COLORS[method] if complete else "none", alpha=0.8)
    ax.set(xscale="log", yticks=range(len(methods)), yticklabels=[LABELS[m] for m in methods],
           xlabel="Reduction time (seconds, log scale)", title="Recorded reduction times")
    ax.set_ylim(-0.4, len(methods) - 0.6)
    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.22)
    ax.legend(handles=[
        Line2D([], [], ls="none", marker="o", color="#555555", label="Completed reduction"),
        Line2D([], [], ls="none", marker=">", color="#555555", mfc="none", label="Time limit reached"),
    ], loc="upper center", bbox_to_anchor=(0.5, -0.23), ncol=2, frameon=False)
    save_figure(fig, figures, "figure_e_reduction_runtime",
                f"Paired cohort (n = {len(paired)} bugs). Time-limit markers show elapsed time at cutoff.")


def report_experiment(output, methods, cases, status, scores):
    tables = output / "tables"
    figures = output / "figures"
    for directory in (tables, figures):
        directory.mkdir(parents=True, exist_ok=True)
    paired = [
        case for case in cases
        if all((case, method, formula, None) in scores for method in methods for formula in FORMULAS)
    ]
    if not paired:
        raise ValueError(f"No paired cases for {methods}")

    scheduled = [run_totals(status, cases, method) for method in methods]
    totals = [run_totals(status, paired, method) for method in methods]
    write_table(tables, "execution_summary", [
        {"Cohort": cohort, **row}
        for cohort, summary in [("All scheduled", scheduled), ("Paired", totals)] for row in summary
    ])
    write_table(tables, "case_execution_results", [
        {"Case": case, "Approach": LABELS[method], "Paired": case in paired,
         "Run status": row["status"], "Recorded executions": row["executions"],
         "PASS": row["pass"], "FAIL": row["fail"], "INVALID": row["invalid"],
         "INVALID %": f"{percent(int(row['invalid']), int(row['executions'])):.2f}" if int(row["executions"]) else "N/A",
         **({"Returned input verification": row.get("verification_outcome") or "N/A"}
            if "verification_outcome" in row else {}),
         "Run note": row["message"]}
        for case in cases for method in methods for row in [status[(case, method)]]
    ])

    distributions = {}
    exam_rows = []
    inspect_rows = []
    inspect_counts = []
    per_bug_rows = []
    paired_differences = []
    for formula, label in FORMULAS.items():
        for method in methods:
            observations = [scores[(case, method, formula, None)] for case in paired]
            values = [result.exam for result in observations]
            distributions[(method, formula)] = values
            exam_rows.append({"SBFL Formula": label, "Approach": LABELS[method], "Cases": len(paired), **exam_statistics(values)})
            counts = [sum(results) for results in zip(*(result.inspect for result in observations))]
            inspect_counts.append(dict(zip((f"Inspect@{k}" for k in THRESHOLDS), counts)))
            inspect_rows.append({
                "SBFL Formula": label, "Approach": LABELS[method],
                **{field: f"{count}/{len(paired)} ({percent(count, len(paired)):.2f}%)"
                   for field, count in inspect_counts[-1].items()},
            })
        for case in paired:
            first, second = (scores[(case, method, formula, None)] for method in methods)
            difference = second.exam - first.exam
            comparison = "Tie" if isclose(difference, 0, abs_tol=1e-12) else LABELS[methods[int(difference < 0)]]
            paired_differences.append({
                "Case": case, "SBFL Formula": label,
                **{f"{LABELS[method]} EXAM": f"{result.exam:.6f}" for method, result in zip(methods, (first, second))},
                "EXAM change (second − first)": f"{difference:+.6f}" if comparison != "Tie" else "0.000000",
                "Lower EXAM": comparison,
            })
            for method, result in zip(methods, (first, second)):
                per_bug_rows.append({
                    "Case": case, "SBFL Formula": label, "Approach": LABELS[method],
                    "Run status": status[(case, method)]["status"], "EXAM": f"{result.exam:.9f}",
                    "Fault covered": result.covered, "Fault rank": result.fault_rank,
                    "Tie-average rank": result.tie_average_rank, "Ranked lines": result.ranked_lines,
                    "Ranked faulty locations": result.locations, "Raw evidence": result.raw_evidence,
                })

    def highlight(index, field):
        if field not in inspect_counts[index]:
            return False
        other = index + 1 if index % 2 == 0 else index - 1
        return inspect_counts[index][field] >= inspect_counts[other][field]

    write_table(tables, "full_budget_exam_statistics", exam_rows)
    write_table(tables, "full_budget_inspect_at_k", inspect_rows, highlight)
    write_table(tables, "full_budget_per_bug_localization", per_bug_rows)
    write_table(tables, "full_budget_paired_exam_differences", paired_differences)
    execution_figures(figures, methods, totals, scheduled)
    exam_figure(figures, methods, paired, distributions)
    if methods == EXPERIMENTS["experiment_2_ddmin_loc_comparison"]:
        write_table(tables, "execution_budget_mean_exam", budget_figure(figures, methods, paired, scores))
    runtime_report(figures, tables, status, methods, paired)
    return paired


def write_findings(output, cohorts, status, scores):
    lines = ["# Benchmark results", ""]
    for index, (directory, methods) in enumerate(EXPERIMENTS.items(), 1):
        paired = cohorts[directory]
        first, second = [run_totals(status, paired, method) for method in methods]
        difference = second["Recorded executions"] - first["Recorded executions"]
        lines.extend([
            f"## Experiment {index}", "",
            f"{first['Approach']} recorded **{first['Recorded executions']:,}** executions and "
            f"{second['Approach']} recorded **{second['Recorded executions']:,}** on the {len(paired)} paired bugs "
            f"({difference:+,} executions, {percent(difference, first['Recorded executions']):+.2f}%). "
            f"Invalid rates were **{first['INVALID %']}%** and **{second['INVALID %']}%**, respectively.",
            "",
            "Full-budget Raw SBFL means and paired comparisons are below. Lower EXAM is better.",
            "",
            f"| SBFL formula | {first['Approach']} | {second['Approach']} | Second approach lower / equal / higher |",
            "| --- | ---: | ---: | ---: |",
        ])
        for formula, label in FORMULAS.items():
            a, b = [[scores[(case, method, formula, None)].exam for case in paired] for method in methods]
            ties = sum(isclose(x, y, abs_tol=1e-12) for x, y in zip(a, b))
            wins = sum(y < x and not isclose(x, y, abs_tol=1e-12) for x, y in zip(a, b))
            lines.append(f"| {label} | {mean(a):.6f} | {mean(b):.6f} | {wins} / {ties} / {len(paired) - wins - ties} |")
        lines.extend([
            "",
            f"[Execution totals and run status](../{directory}/tables/execution_summary.md) · "
            f"[Full distributions](../{directory}/tables/full_budget_exam_statistics.md) · "
            f"[Inspect@K](../{directory}/tables/full_budget_inspect_at_k.md) · "
            f"[Per-bug EXAM changes](../{directory}/tables/full_budget_paired_exam_differences.md)",
            "",
        ])
        if index == 2:
            lines.extend([f"[Execution-budget results](../{directory}/tables/execution_budget_mean_exam.md)", ""])
    lines.extend([
        "[Combined run summary](run_summary.md) · [Cohorts and methodology](methodology.md)", "",
    ])
    (output / "results_summary.md").write_text("\n".join(lines), encoding="utf-8")


def generate(source, output):
    cases, status, scores, audit = load_results(source)
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                         "axes.axisbelow": True, "font.size": 10, "pdf.fonttype": 42})
    cohorts = {name: report_experiment(output / name, methods, cases, status, scores)
               for name, methods in EXPERIMENTS.items()}
    summary = output / "combined_summary"
    summary.mkdir(parents=True, exist_ok=True)
    write_table(summary, "run_summary", [run_totals(status, cases, method) for method in LABELS])
    config = json.loads((source / "run_config.json").read_text(encoding="utf-8"))
    timed_partitions = config.get("wall_clock_limited_partitions")
    notes = [
        "# HDD-LOC evaluation methodology", "",
        "This report uses the selected archived run and recomputes Raw SBFL from its JSONL records. "
        f"All {len(scores):,} recomputed case/formula/budget results match the archived Raw SBFL rows. "
        "Figures and paired localization tables use the case lists below. The overall summary covers every scheduled case.",
        "",
        *[f"- Experiment {index} ({len(paired)} paired bugs) — " + ", ".join(f"`{case}`" for case in paired)
          for index, paired in enumerate(cohorts.values(), 1)],
        "",
        "## Scoring and budgets", "",
        "Both experiments use statement-level Ochiai, Jaccard, Tarantula, and DStar². "
        "Every eligible PASS or FAIL execution contributes separately. INVALID executions and records failing "
        "the existing validity checks are excluded from suspiciousness scores. Weighted HDD retains its saved "
        "inverse HDD weights. The other approaches use unit weights. Both DDMIN-LOC approaches use the same scoring.",
        "",
        "EXAM divides the midpoint of the best-scoring faulty line's tie block by the number of ranked lines. "
        "Inspect@K compares that tie-average rank with K. A run with no ranked faulty line has EXAM 1 "
        "and misses every Inspect threshold. The table's standard deviation is the sample SD. Quartiles use linear interpolation.",
        "",
        "Experiment 1 uses full-budget results. In Experiment 2, a budget of K retains the first K chronological records "
        "before validity filtering. INVALID candidates consume budget slots. A run with fewer than K records uses all "
        "available records and stays in the paired cohort. Full is a separate category and uses all records available "
        "for that run. Time-limited runs contribute only their completed, recorded candidates.",
        "",
        "## Record integrity and timing", "",
        *[f"- `{case}` / {LABELS[method]} — {row['message']}"
          for (case, method), row in status.items() if row["status"] == "ERROR"],
        *audit, "",
    ]
    if timed_partitions:
        notes.extend([
            f"Both Experiment 2 approaches use a {config['ddmin_time_limit_seconds']:g}-second wall-clock limit. "
            "Reduction time includes candidate evaluation and excludes SBFL, file export, and final verification. "
            "Time-limited observations are shown separately and are excluded from completion-time summaries.",
            "",
            "The harness re-evaluates each completed reducer output outside the experiment time limit. "
            "These checks are recorded in the case execution tables and excluded from execution counts and Raw SBFL.",
            "",
            *[f"- `{case}` / {LABELS[method]} — returned input verification was "
              f"`{row.get('verification_outcome') or 'unavailable'}`."
              for (case, method), row in status.items()
              if row["status"] == "COMPLETED" and row.get("verification_outcome") != "FAIL"],
            "",
        ])
    else:
        notes.extend([
        "Reduction runtime is omitted. The archived status timer spans candidate collection, record writing, "
        "and analysis. Per-candidate timers do not measure the entire reduction. The DDMIN-LOC cutoff is 900 seconds "
        "and time-limited runs have no observed completion time. The HDD + DDMIN-LOC branch does not apply that same "
        "reducer-wide cutoff, so completion counts are descriptive under the recorded configuration.",
        "",
        "The hybrid can temporarily restore descendants when it tests an ancestor-level deletion. "
        "A controlled check showed that the final returned input can differ from the tested failing candidate. "
        "These reports evaluate the recorded candidate spectra and do not validate the final minimized inputs.",
        "",
        ])
    (summary / "methodology.md").write_text("\n".join(notes), encoding="utf-8")
    write_findings(summary, cohorts, status, scores)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, nargs="?", default=Path(__file__).resolve().parent / "benchmark_results")
    parser.add_argument("--output", type=Path, help="Destination directory (defaults to the source directory)")
    args = parser.parse_args()
    generate(args.source, args.output or args.source)


if __name__ == "__main__":
    main()

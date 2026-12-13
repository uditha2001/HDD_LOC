# HDD-LOC BugsInPy benchmark suite


## Thesis experiment reports

Regenerate the two experiments from the saved benchmark records with:

```bash
python3 experiment_reports.py
```

Run this command from the `HDD_LOC` directory. It reads the archived status,
per-bug metrics, and JSONL execution records, recomputes Raw statement-level
SBFL, and checks the recomputed metrics against the archive. The command does
not execute BugsInPy candidates or rewrite the source records.

- `benchmark_results/experiment_1_hdd_comparison/` compares Standard HDD
  and Weighted HDD. It reports scheduled and paired execution totals and
  full-budget localization for the 11 shared cases. The Weighted HDD error
  on `youtube-dl_2` remains in the scheduled results.
- `benchmark_results/experiment_2_ddmin_loc_comparison/` compares DDMIN-LOC
  (statement-level) and HDD + DDMIN-LOC on all 12 paired cases. The proposed
  reducer uses Standard HDD. This experiment includes budget analysis and
  retains the available executions from the six time-limited baseline runs.
- `benchmark_results/combined_summary/` contains the four-approach run summary
  and the evaluation methodology.

Each experiment has 300-DPI PNG and PDF figures, and CSV and Markdown tables.
Inspect@K tables use the full budget and bold the leading values, including
ties. The shared scoring formulas are Ochiai, Jaccard, Tarantula, and DStar².
Weighted HDD retains its original structural evidence weights. The archived
timers do not isolate reduction time, so the reports omit runtime comparisons.

For another archive, pass its directory as the first argument. Use
`--output DIRECTORY` to place the reports elsewhere.

## Fresh benchmark runs

From the `HDD_LOC` directory, launch a fresh benchmark with:

```bash
python3 main_pipeline.py --results-dir benchmark_results/my_new_run
```

The default runs all 12 cases with all four approaches. When no destination
is supplied, a timestamped directory under `benchmark_results/` is used.
An existing benchmark directory is protected from overwrites. The runner
uses the existing `bugsinpy_bg` container and saves chronological JSONL
records, status, per-case Raw SBFL metrics, and ranked lines. The full suite
exports the curated experiment reports. To regenerate them independently:

```bash
python3 experiment_reports.py benchmark_results/my_new_run
```

If an interrupted process has exited, repeat its benchmark command with
`--resume` and the same results directory and options. Committed runs are
kept. Uncommitted derived rows are rebuilt, and any JSONL from an
interrupted attempt is saved under `interrupted_attempts/`.

Fresh runs apply the same default 900-second reduction cutoff to DDMIN-LOC
(statement-level) and HDD + DDMIN-LOC. Fetching a new candidate after the
deadline is prevented, and an interrupted candidate is excluded from the
recorded prefix. Use `--ddmin-time-limit SECONDS` to set the cutoff for both.
The status CSV records reduction seconds separately from full harness time.
Completed runs also re-evaluate the returned input. This check is kept
outside the deadline and the candidate evidence. Runtime figures distinguish
completion times from time-limited observations.

For a smaller collection run, select `--cases` and/or `--partitions`.
Use `experiment_reports.py` for report regeneration. Fresh collections use
Raw SBFL and the shared published formulas. Standard and Weighted HDD use
only the Full budget. Experiment 2 uses budgets 5, 10, 20, 30, 50, and Full.

The older four-approach plots and deduplicated tables are historical
artifacts. The curated report command does not generate them. The
`benchmark_visualization.py` script remains available for inspecting an
older archive.

For direct Black2 source reduction, pass `--black2-seed-file PATH`. That path
uses `PythonParserWeightedDeltaDebugger`, so every candidate is serialized from
the Python AST and parsed again before it is evaluated. It never removes source
lines directly.

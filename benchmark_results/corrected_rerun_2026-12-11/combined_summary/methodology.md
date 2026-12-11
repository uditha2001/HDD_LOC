# HDD-LOC evaluation methodology

This report uses the selected archived run and recomputes Raw SBFL from its JSONL records. All 668 recomputed case/formula/budget results match the archived Raw SBFL rows. Figures and paired localization tables use the case lists below. The overall summary covers every scheduled case.

- Experiment 1 (11 paired bugs) — `black_1`, `black_2`, `black_3`, `tornado_1`, `tornado_2`, `tornado_3`, `tornado_4`, `youtube-dl_1`, `tqdm_1`, `tqdm_2`, `luigi_1`
- Experiment 2 (12 paired bugs) — `black_1`, `black_2`, `black_3`, `tornado_1`, `tornado_2`, `tornado_3`, `tornado_4`, `youtube-dl_1`, `youtube-dl_2`, `tqdm_1`, `tqdm_2`, `luigi_1`

## Scoring and budgets

Both experiments use statement-level Ochiai, Jaccard, Tarantula, and DStar². Every eligible PASS or FAIL execution contributes separately. INVALID executions and records failing the existing validity checks are excluded from suspiciousness scores. Weighted HDD retains its saved inverse HDD weights. The other approaches use unit weights. Both DDMIN-LOC approaches use the same scoring.

EXAM divides the midpoint of the best-scoring faulty line's tie block by the number of ranked lines. Inspect@K compares that tie-average rank with K. A run with no ranked faulty line has EXAM 1 and misses every Inspect threshold. The table's standard deviation is the sample SD. Quartiles use linear interpolation.

Experiment 1 uses full-budget results. In Experiment 2, a budget of K retains the first K chronological records before validity filtering. INVALID candidates consume budget slots. A run with fewer than K records uses all available records and stays in the paired cohort. Full is a separate category and uses all records available for that run. Time-limited runs contribute only their completed, recorded candidates.

## Record integrity and timing

- `youtube-dl_2` / Weighted HDD — ValueError: candidate must contain exactly the original XML root

Both Experiment 2 approaches use a 900-second wall-clock limit. Reduction time includes candidate evaluation and excludes SBFL, file export, and final verification. Time-limited observations are shown separately and are excluded from completion-time summaries.

The harness re-evaluates each completed reducer output outside the experiment time limit. These checks are recorded in the case execution tables and excluded from execution counts and Raw SBFL.


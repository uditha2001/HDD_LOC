# HDD-LOC evaluation methodology

This report uses the selected archived run and recomputes Raw SBFL from its JSONL records. All 668 recomputed case/formula/budget results match the archived Raw SBFL rows. Figures and paired localization tables use the case lists below. The overall summary covers every scheduled case.

- Experiment 1 (11 paired bugs) — `black_1`, `black_2`, `black_3`, `tornado_1`, `tornado_2`, `tornado_3`, `tornado_4`, `youtube-dl_1`, `tqdm_1`, `tqdm_2`, `luigi_1`
- Experiment 2 (12 paired bugs) — `black_1`, `black_2`, `black_3`, `tornado_1`, `tornado_2`, `tornado_3`, `tornado_4`, `youtube-dl_1`, `youtube-dl_2`, `tqdm_1`, `tqdm_2`, `luigi_1`

## Scoring and budgets

Both experiments use statement-level Ochiai, Jaccard, Tarantula, and DStar². Every eligible PASS or FAIL execution contributes separately. INVALID executions and records failing the existing validity checks are excluded from suspiciousness scores. Weighted HDD retains its saved inverse HDD weights. The other approaches use unit weights. Both DDMIN-LOC approaches use the same scoring.

EXAM divides the midpoint of the best-scoring faulty line's tie block by the number of ranked lines. Inspect@K compares that tie-average rank with K. A run with no ranked faulty line has EXAM 1 and misses every Inspect threshold. The table's standard deviation is the sample SD. Quartiles use linear interpolation.

Experiment 1 uses full-budget results. In Experiment 2, a budget of K retains the first K chronological records before validity filtering. INVALID candidates consume budget slots. A run with fewer than K records uses all available records and stays in the paired cohort. Full is a separate category and uses all records available for that run. Time-limited runs contribute only their completed, recorded candidates.

## Record integrity and timing

The Weighted HDD run on `youtube-dl_2` remains an error in the scheduled totals and has no paired localization result for Experiment 1. Both Experiment 2 approaches have results on that case.

- `youtube-dl_2__weighted_hdd.jsonl` contains 16 retained records (8 PASS, 8 FAIL, 0 INVALID). The selected run reports 0 recorded executions and `ValueError: candidate must contain exactly the original XML root`. The file is outside the selected error run's evidence.

Reduction runtime is omitted. The archived status timer spans candidate collection, record writing, and analysis. Per-candidate timers do not measure the entire reduction. The DDMIN-LOC cutoff is 900 seconds and time-limited runs have no observed completion time. The HDD + DDMIN-LOC branch does not apply that same reducer-wide cutoff, so completion counts are descriptive under the recorded configuration.

The hybrid can temporarily restore descendants when it tests an ancestor-level deletion. A controlled check showed that the final returned input can differ from the tested failing candidate. These reports evaluate the recorded candidate spectra and do not validate the final minimized inputs.

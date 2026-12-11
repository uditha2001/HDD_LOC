# Benchmark results

## Experiment 1

Standard HDD recorded **114** executions and Weighted HDD recorded **174** on the 11 paired bugs (+60 executions, +52.63%). Invalid rates were **10.53%** and **12.64%**, respectively.

Full-budget Raw SBFL means and paired comparisons are below. Lower EXAM is better.

| SBFL formula | Standard HDD | Weighted HDD | Second approach lower / equal / higher |
| --- | ---: | ---: | ---: |
| Ochiai | 0.383478 | 0.384759 | 3 / 7 / 1 |
| Jaccard | 0.383478 | 0.384759 | 3 / 7 / 1 |
| Tarantula | 0.343126 | 0.344454 | 3 / 7 / 1 |
| DStar² | 0.383478 | 0.384759 | 3 / 7 / 1 |

[Execution totals and run status](../experiment_1_hdd_comparison/tables/execution_summary.md) · [Full distributions](../experiment_1_hdd_comparison/tables/full_budget_exam_statistics.md) · [Inspect@K](../experiment_1_hdd_comparison/tables/full_budget_inspect_at_k.md) · [Per-bug EXAM changes](../experiment_1_hdd_comparison/tables/full_budget_paired_exam_differences.md)

## Experiment 2

DDMIN-LOC (statement-level) recorded **3,230** executions and HDD + DDMIN-LOC recorded **94** on the 12 paired bugs (-3,136 executions, -97.09%). Invalid rates were **69.16%** and **7.45%**, respectively.

Full-budget Raw SBFL means and paired comparisons are below. Lower EXAM is better.

| SBFL formula | DDMIN-LOC (statement-level) | HDD + DDMIN-LOC | Second approach lower / equal / higher |
| --- | ---: | ---: | ---: |
| Ochiai | 0.317765 | 0.393146 | 3 / 5 / 4 |
| Jaccard | 0.317855 | 0.393146 | 3 / 5 / 4 |
| Tarantula | 0.318677 | 0.356199 | 3 / 6 / 3 |
| DStar² | 0.317765 | 0.393146 | 3 / 5 / 4 |

[Execution totals and run status](../experiment_2_ddmin_loc_comparison/tables/execution_summary.md) · [Full distributions](../experiment_2_ddmin_loc_comparison/tables/full_budget_exam_statistics.md) · [Inspect@K](../experiment_2_ddmin_loc_comparison/tables/full_budget_inspect_at_k.md) · [Per-bug EXAM changes](../experiment_2_ddmin_loc_comparison/tables/full_budget_paired_exam_differences.md)

[Execution-budget results](../experiment_2_ddmin_loc_comparison/tables/execution_budget_mean_exam.md)

[Combined run summary](run_summary.md) · [Cohorts and methodology](methodology.md)

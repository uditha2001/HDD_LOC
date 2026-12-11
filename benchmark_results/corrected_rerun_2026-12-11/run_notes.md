# Corrected BugsInPy rerun

The run began on 2026-12-11 in the BugsInPy container `bugsinpy_bg`. The correction preserves previously removed descendants when HDD + DDMIN-LOC tests a parent-level candidate. Experiment 2 applies the same 900-second reduction cutoff to both approaches. Completed reducer outputs are re-evaluated separately from reduction time and SBFL evidence.

An assistant-server restart interrupted the runner after 18 of 48 scheduled runs had been recorded. The benchmark resumed from those 18 checkpoint rows with the same experiment configuration. The interrupted `tornado_2` DDMIN-LOC attempt had no committed status row and was restarted. Its replacement run counts from a fresh 900-second limit.

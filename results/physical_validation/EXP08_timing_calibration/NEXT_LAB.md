# Independent lab validation checklist
- Keep 40 kHz, 250 us, 128 averages and scope mapping CH4/2/3/1 = H1/2/3/4.
- Measure all six hydrophone pair distances and sensing-center heights, source face XYZ in a documented bench frame; record temperature and source orientation.
- Capture at least three new positions spanning azimuth and elevation, with three ON and three matched OFF captures per position where feasible. Record actual coordinates rather than assuming nominal geometry.
- Freeze P4/P5 relative onset corrections before evaluating fresh captures. Compare against theoretical relative travel times. Do not tune on the holdout.
- H2 residual varies by position; inspect direct path obstruction and reflections. GCC-PHAT has competing peaks (second/first >=0.918 in all 27 comparisons); do not silently select a convenient cycle.
- Only attempt scored XYZ after measured geometry and independent source ground truth exist. Report rejected trials, residuals and Euclidean error, not just successes.
- Offline raw calculations: 36/36 ON, 0/36 OFF channel detections, maximum OFF ratio 3.4183. These are averaged channel observations, not independent pulses. Reprocess.py is a Python reproduction of executed JavaScript calculations; Python execution still pending.

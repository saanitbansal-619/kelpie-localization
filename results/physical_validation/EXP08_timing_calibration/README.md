# EXP08 — exploratory timing calibration
December 15, 2026. Uses archived EXP06/07 screening CSVs (250 us, AVG128), not a fresh raw-waveform reprocessing. Scope CH1=H4, CH2=H2, CH3=H3, CH4=H1. Run python analyze.py; standard library only. Tip distances in metres, assumed air speed 343 m/s. Fit fixed-speed additive onset residuals on P4/P5; P6 is a retrospective holdout already examined during EXP07, not independent validation.

Mean residuals (us), H1–H4:
P4: 158.53, 47.90, 434.51, 122.13
P5: 144.51, -194.39, 466.32, 183.02
P6: 126.29, -241.76, 494.76, 140.64

P6 relative TDOA MAE decreases from 250.29 to 75.38 us (about 70%). Corrected signed errors H2/H3/H4 relative to H1: -143.29, +69.57, +13.29 us. H2 residual is position-dependent. These offsets absorb detector bias, filter delay, reflections, geometry error and possible interference; they are not verified hardware calibration. Do not enable production calibration or claim XYZ accuracy. Fresh measured source positions with different azimuth/elevation, matched controls and verified geometry are required. GCC-PHAT comparison and corrected plots remain pending. Script not execution-tested in Python; numerical calculation independently performed from archived CSV rows.

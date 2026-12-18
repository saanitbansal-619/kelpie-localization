# Independent timing validation — P7–P9
All 19 archived CSVs were processed in JavaScript using the EXP08 81-tap Hamming FIR (30–50 kHz at 400 kSa/s), trailing 10-sample RMS, baseline indices 100:960, search 1000:1800, and ten consecutive samples at six times baseline RMS. FIR scalar normalization cancels in the ratio. Physical channel order CH4, CH2, CH3, CH1.
40/40 ON channel detections, 0/36 OFF detections. Maximum OFF ratio 3.785. These are averaged observations, not independent pulses. Labels inferred from manifest.
Expected relative delays use measured tip distances and 345.27 m/s. Frozen relative corrections from P4/P5 (343 m/s original assumption) are H1 0, H2 -224.76312, H3 298.89577, H4 1.05807 us; subtract these from raw delays.
MAE in us (raw / corrected): P7 264.02 / 89.12; P8 276.41 / 450.61; P9 275.98 / 450.18; pooled 272.56 / 342.03. All 30 comparisons retained. Fixed corrections fail independent generalization and must not be enabled in production. Tip distances are approximate; orientation-dependent propagation/detection bias is plausible but not established.
See independent_holdout_tdoa.csv. XYZ accuracy not established.

# EXP07 — Acoustic propagation delay verification
December 15, 2026. Air bench, 40 kHz commanded carrier, 250 us burst, 128 averages, 5 V transmitter supply, external trigger, 500 us/div. Scope CH1=H4, CH2=H3, CH3=H2 (retrospective reconciliation; physical identity unverified), CH4=H1. Raw files preserved. ON/OFF labels inferred from capture order and screenshots; operator confirmation pending. OFF denotes transmitter supply disabled, not Arduino/conditioner power. P4 raw reference remains in EXP06; its onset means are calculated directly from the regenerated EXP06 screening CSV.

Measured distances (cm), operator supplied:

| Position | Mast | H1 | H2 | H3 | H4 |
|---|---:|---:|---:|---:|---:|
| P4 |25|16|33|28|38|
| P5 |37|28|50|40|43|
| P6 |48|38|61|49|53|

Run `python analyze.py` with numpy, scipy and matplotlib. Same causal 81-tap Hamming FIR 30–50 kHz and trailing 10-sample RMS as EXP06; baseline indices 100:960, search 1000:1800, ten consecutive samples at >=6 times baseline RMS. Exported sampling rate 400 kSa/s, 2000 samples/channel. All 12 captures unique. 24/24 ON channel detections and 0/24 OFF. Onsets include filter delay; differences reduce constant latency but do not eliminate threshold or multipath bias. Expected shifts use 343 m/s and tip distances, not calibrated acoustic centers. P5–P6 mean absolute shift error approximately 25.35 us. Distance-dependent shifts support acoustic propagation; direct-path TOF, TDOA and XYZ accuracy remain unverified. Mast shadowing is a hypothesis, not established. Repetition period not independently confirmed.

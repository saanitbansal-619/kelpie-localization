# EXP03 — Physical TOF screening

Offline analysis of all 12 EXP02 captures (CH1 reference, CH3 receiver), one ON/OFF pair per distance. Each export contains 2000 samples at 400 kSa/s. First CH1 sample above 2 V occurs at t=0 in every capture.

Method: causal 81-tap Hamming-window FIR, 30–50 kHz, unscaled; group delay 100 us. Receiver values converted to microvolts. Baseline filtered RMS uses indices 100:960 (Python half-open). Trailing 10-sample RMS envelope; search indices 1000:1800 for ten consecutive samples at or above six times baseline RMS. Threshold chosen as conservative exploratory screening, not independently validated. Peak ratio is not SNR. `screening.csv` records results calculated directly from source CSVs; `screen.py` reproduces the method using SciPy (not execution-tested in this environment).

Only 10 cm ON crossed the threshold (900 us uncorrected); no OFF capture crossed. This is a candidate, not a verified acoustic arrival. Filter delay, envelope latency, transducer response and interference remain unresolved. One candidate cannot establish a distance-dependent slope or latency calibration. No physical range accuracy, localization accuracy, or detection limit is claimed. No failed arrival is replaced with a theoretical value. The different baseline levels across captures also limit direct amplitude comparison.

Next: controlled acoustic obstruction and/or repeat distance sweep with stable cable routing, improved coupling/orientation and repeated captures. Four-channel localization remains unverified.

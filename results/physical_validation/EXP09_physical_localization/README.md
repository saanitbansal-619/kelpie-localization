# EXP09 — Physical localization capture evidence
2026-12-15. Air bench testing, inverted frame. P7 distance variation, P8 frame rotation, P9 pinger raised.

19 captures: 10 ON and 9 OFF, each with CSV and PNG. Original bytes preserved. ON/OFF and screenshot pairings inferred from sequential filenames and waveform activity; operator confirmation pending. All CSVs verified unique, finite and 2000 rows by five columns including time.

Raw scope mapping: CH1=H4, CH2=H2, CH3=H3, CH4=H1. Do not swap raw columns in archive. Original processing order was CH4, CH2, CH3, CH1. Final retrospective processing order is CH4, CH3, CH2, CH1; only H2/H3 assignments change. Physical wiring identity remains unverified.

Settings: 40 kHz commanded, 250 us burst, 5 V transmitter supply (carried forward from previous setup); screenshots show 128 averages, 500 us/div, external trigger 2 V, AC coupling, bandwidth limit, 1x probes.

Geometry values are approximate tip-to-tip measurements. Heights from previous session assumed unchanged. P7/P8 pinger height and P8/P9 mast distance carried forward from planned unchanged setup, not independently reconfirmed. Source distances measured to tips, not acoustic centers. Exact rotation angle not recorded. No independent XYZ ground truth; reconstructed references are used for the localization discrepancy evaluation.

## Environmental conditions and firmware
Operator reported 72–75 °F near the setup from two digital thermostats (22.22–23.89 °C). Midpoint 23.06 °C; using c = 331.3 + 0.606 T, nominal air sound speed 345.27 m/s (range 344.77–345.78 m/s). Humidity and thermometer calibration unknown. This applies to the final session; earlier sessions retain their original assumptions unless explicitly reanalyzed.

Archived operator-supplied sketch: `hardware/pinger/firmware/experimental/v5_burst_250us/v5_burst_250us.ino`. Arduino UNO R4 hardware PWM on D9, commanded 40 kHz, 50% duty during 250 us burst, nominal period 100000 us, 2 s startup delay. Integer division truncates the off delay to 99 ms, so programmed burst plus delay is 99.25 ms before execution overhead; actual repetition period not independently measured. Sketch preserved unchanged.

## Final production solver evaluation (P4–P9)
See `compare_mappings.py`, `production_mapping_comparison.csv`, and `production_mapping_summary.csv`. Operator ran 116 regression tests successfully in 8.53 s and the comparison script successfully. Both mappings produced 19/19 ON candidates and zero detections across 72 OFF channel observations. The final retrospective mapping gives mean/median/p95/max XYZ discrepancy 4.66/4.85/6.12/6.36 cm, mean angular discrepancy 6.25 degrees, range discrepancy 3.13 cm and TDOA MAE 34.64 us. Original mapping mean XYZ discrepancy 37.53 cm. No timing offsets applied. These are averaged air captures at six source positions, not independent underwater trials. References reconstructed from tip distances using approximate geometry; no independent coordinate metrology. Mapping selected retrospectively; no blind validation or verified physical channel identity. Nominal production configuration remains unverified and unchanged.

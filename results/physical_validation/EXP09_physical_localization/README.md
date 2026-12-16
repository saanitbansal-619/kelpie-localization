# EXP09 — Physical localization capture evidence
2026-12-15. Air bench testing, inverted frame. P7 distance variation, P8 frame rotation, P9 pinger raised.

19 captures: 10 ON and 9 OFF, each with CSV and PNG. Original bytes preserved. ON/OFF and screenshot pairings inferred from sequential filenames and waveform activity; operator confirmation pending. All CSVs verified unique, finite and 2000 rows by five columns including time.

Raw scope mapping: CH1=H4, CH2=H2, CH3=H3, CH4=H1. Do not swap raw columns in archive. Physical order for processing is CH4, CH2, CH3, CH1.

Settings: 40 kHz commanded, 250 us burst, 5 V transmitter supply (carried forward from previous setup); screenshots show 128 averages, 500 us/div, external trigger 2 V, AC coupling, bandwidth limit, 1x probes.

Geometry values are approximate tip-to-tip measurements. Heights from previous session assumed unchanged. P7/P8 pinger height and P8/P9 mast distance carried forward from planned unchanged setup, not independently reconfirmed. Source distances measured to tips, not acoustic centers. Exact rotation angle not recorded. No independent XYZ ground truth or localization results claimed.

## Environmental conditions and firmware
Operator reported 72–75 °F near the setup from two digital thermostats (22.22–23.89 °C). Midpoint 23.06 °C; using c = 331.3 + 0.606 T, nominal air sound speed 345.27 m/s (range 344.77–345.78 m/s). Humidity and thermometer calibration unknown. This applies to the final session; earlier sessions retain their original assumptions unless explicitly reanalyzed.

Archived operator-supplied sketch: `hardware/pinger/firmware/experimental/v5_burst_250us/v5_burst_250us.ino`. Arduino UNO R4 hardware PWM on D9, commanded 40 kHz, 50% duty during 250 us burst, nominal period 100000 us, 2 s startup delay. Integer division truncates the off delay to 99 ms, so programmed burst plus delay is 99.25 ms before execution overhead; actual repetition period not independently measured. Sketch preserved unchanged.

# Bench methodology and limitations

Date: 2026-12-12. Medium: air. Single receiver, continuous nominal 40 kHz transmission. Distance is operator-reported, not a calibrated sensing-tip coordinate.

CH1 monitors the Arduino reference; CH2 monitors the conditioned hydrophone output. ON/OFF refers to pinger supply enable/disable, not Arduino shutdown. Scope averaging 16 and timebase 5 us/div were reported. Replacement-probe trial 01B records CH1 10x DC, 2 V/div and CH2 1x AC, 1 mV/div. Supply ON display 5.01 V, 0.02 A in trial 01B. Settings are not independently verified for every trial; bandwidth limit may have changed.

Trial 01 was excluded from the primary sweep after unreliable CH1 probe readings; 01B is the replacement measurement at an assumed unchanged 15 cm. Trial 02 CH1 ON voltage is approximate; trial 04 OFF amplitude and CH1 voltage are approximate. All readings are photograph transcriptions, not raw samples. Blank frequencies indicate unavailable readings, not zero.

The five primary ON/OFF Vpp ratios are descriptive only, not calibrated SNR. The largest observed ratio is 3.04 at 15 cm. At 30 cm the difference is only 20 uV and neither condition has a reliable CH2 frequency reading. No monotonic distance trend, acoustic propagation proof, detection limit, repeatability estimate or localization accuracy can be inferred. No error bars are justified.

Next experiment: capture isolated bursts at known distances and compare arrival-delay slope with expected propagation; then collect simultaneous four-channel raw waveforms with measured geometry. These are planned, not completed.

# Physical validation protocol (draft)
Use the physical-validation branch. Run from repository root. Install numpy, scipy, matplotlib, pytest. Run python -m pytest before experiments. Tests are not evidence of physical operation.

## Single receiver
CH1 is a suitable probe on Arduino D9, ground on common logic ground; CH2 is the conditioner output. Never attach a grounded probe clip to the switched MOSFET node. Keep hydrophone connectors dry. Do not immerse an unverified transmitter.
Use existing burst firmware: FREQ 40000, PERIOD 1000, PULSE 10, START. Confirm actual burst and quiet interval on scope. Capture a single burst with pretrigger quiet baseline (e.g. 500 us) and enough posttrigger time to contain the burst. Use at least 1 MS/s if practical. Export synchronized samples to standardized CSV time_s,CH1_V,CH2_V or repository NPZ. Native CSV can be converted using the explicit column and unit selection below. Verify volts and seconds. Save raw captures and scope settings separately. Keep wiring geometry fixed, compare transmitter powered on/off, repeat at 4,8,16,32 cm in air. Measure sensing-tip separation. Air speed 343 m/s is an assumption.
Example:
    python -m scripts.bench_tof capture.csv --baseline-us 500 --speed 343 --output trial.json
Baseline duration is measured from first recorded sample, not trigger. Must be quiet and precede both arrivals. Review onset manually. Fit CSV distance_m,delay_s using:
    python -m scripts.calibrate_tof calibration.csv --speed 343 --output calibration.json
Review fitted slope against 1/c and residuals; use independent held-out distances. Supply reviewed latency in microseconds via --latency-us. Detector delay varies with amplitude and waveform. No automatic proof of acoustic propagation or clipping.

## Four receivers
CH1..4 correspond to H1..4 conditioner outputs. No transmitter reference on these four inputs. Measure sensing coordinates, confirm channel mapping and update config/physical_array.json. H4 is below upper triangle. Export all four waveforms from one stopped acquisition to USB; see acquisition/README.md. Confirm simultaneous sampling and waveform scaling against scope screen. Use a quiet pretrigger baseline before earliest arrival.
    python -m scripts.localize_capture capture.npz --baseline-us 500 --speed 1480 --output trial.json
Use 343 for air. Inspect candidate/rejected status. Narrowband cycle ambiguity and multipath can invalidate estimates even with small residual.
For calibration collect known positions and raw TDOAs in JSON positions_m (N x 3), tdoas_s (N x 4).
    python -m scripts.calibrate_channels calibration.json --speed 1480 --output offsets.json
Review residuals and independent trials before copying offsets into config and marking verified.

## Evidence
Keep raw captures, actual source coordinates, medium, temperature, scope settings, calibration and processing outputs. For distance reporting create JSON list of trial outputs with actual_distance_m added, retaining failures. Never mix physical and synthetic records.
    python -m scripts.report_trials manifest.json --kind physical --output results/bench/session01
Report scored fraction, MAE, RMSE and PNG/PDF distance plot. Candidate status is not verification. Proposed acceptance: propagation slope consistent with sound speed within measured uncertainty, repeated held-out distances, synchronized four-channel recordings, and comparison of estimated vs measured XYZ. Set numerical tolerances with supervisor before testing.
Limitations: initial scripts, clipping metrics standalone, native export layout not yet verified, no automatic evidence index or full XYZ plots yet. Physical acquisition and regression execution not verified at authoring.

## Manual CSV conversion
Inspect the original header and units first. Example only (replace labels with exact exported labels):

    python -m scripts.convert_scope_csv raw.csv --time-column Time --channels CH1 CH2 --output converted.csv

For four channels list CH1 CH2 CH3 CH4 in physical mapping order. Defaults assume seconds and volts; use --time-scale 0.000001 for microseconds or --voltage-scale 0.001 for millivolts only when the original units warrant it. Converter accepts a shared numeric time column, rejects malformed or nonuniform samples, and does not overwrite files. Separate-channel exports or other layouts require inspection before use. Preserve originals.

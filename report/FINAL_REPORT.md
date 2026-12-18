# Design and Preliminary Experimental Evaluation of a Four-Hydrophone Acoustic Localization System for RoboSub

NYU Tandon School of Engineering | Senior Design | December 2026

Technical report for team review. Author details and course formatting remain pending.

## Abstract

This project develops a four-hydrophone acoustic localization system for the Kelpie RoboSub platform. The software estimates time differences of arrival (TDOA) using generalized cross-correlation with phase transform (GCC-PHAT), then estimates source coordinates through nonlinear least squares. A 9,000-trial geometry simulation examined five array layouts. A separate 5,400-trial study compared four, five and six hydrophones. The mechanical prototype uses a three-plus-one arrangement with a nominal 250 mm triangular baseline and 400 mm vertical separation.

Air bench testing evaluated 19 transmitter-ON averaged captures and 18 OFF controls at six source positions. A retrospective H2/H3 channel reassignment, with no timing offsets or solver changes, yielded a mean XYZ discrepancy of 4.66 cm and mean angular discrepancy of 6.25 degrees against reconstructed references. All ON captures produced solver candidates; no OFF channel crossed the detection threshold. All 116 regression tests passed. Physical channel identity, independent XYZ ground truth and underwater performance remain unverified.

## 1. Introduction

Kelpie requires a way to estimate the direction and position of an acoustic source. A hydrophone measures pressure variations at one location; an array provides spatial information through differences in signal arrival time. The design problem is to recover source coordinates from those differences while working within the available mechanical space and acquisition channel count.

The project investigates the geometry of the receiving array before attempting physical localization. The work includes simulation, a mechanical prototype, transmitter firmware, receiving electronics and offline waveform processing. The intended application is underwater localization, but the preliminary bench measurements were made in air. Vehicle integration and underwater performance are outside the demonstrated results at this stage.

The objectives are to compare candidate sensor arrangements, implement a TDOA estimator and position solver, manufacture a non-coplanar mounting frame, and establish a repeatable procedure for physical measurements. Direction error, position error and solver success are reported separately because a plausible direction or a successful numerical fit does not necessarily imply an accurate range.

## 2. Engineering background

### 2.1 Propagation and relative arrival time

For a source at position p and hydrophone i at position h_i, the direct-path distance is d_i = ||p - h_i||. Under a constant sound-speed assumption, the propagation time is d_i/c. Referencing all measurements to hydrophone 0 removes the unknown emission time:

$$
\Delta t_{i0}=\frac{\|p-h_i\|-\|p-h_0\|}{c}.
$$

The triangle inequality bounds the magnitude of a pairwise delay by the distance between the sensors divided by sound speed. This provides a useful constraint when searching for correlation peaks. The simulations use c = 1480 m/s. The proposed air experiments use 343 m/s as an approximation; these values must not be interchanged when processing recordings.

### 2.2 Array observability

Four hydrophones provide three reference delays for three unknown spatial coordinates. The arrangement of the sensors determines whether those equations constrain a unique position. A linear array cannot distinguish sources related by rotation about its axis. A planar array cannot distinguish a source from its reflection through the sensor plane without an additional constraint. A non-coplanar array avoids these particular symmetries, although multiple solutions and poor numerical conditioning remain possible.

Range is particularly difficult to estimate when the source distance is large relative to the array aperture. In that case the wavefront approaches a plane across the array, so the delays carry more information about direction than about wavefront curvature.

### 2.3 GCC-PHAT and position estimation

GCC-PHAT normalizes the cross-spectrum of two received signals by its magnitude before transforming it back to the lag domain. The peak of the resulting correlation provides an estimate of relative arrival time. The implementation uses a magnitude floor to avoid unstable division near zero. A physically bounded lag search limits candidate peaks.

The position solver minimizes the difference between estimated delays and delays predicted from the sensor coordinates. It uses multiple starting points and rejects certain ambiguous or unbounded solutions. A small residual is insufficient to establish physical accuracy, particularly when the number of independent reference delays equals the number of unknown coordinates.

At 40 kHz, one carrier cycle lasts 25 microseconds. A narrowband burst can produce several plausible correlation peaks separated by approximately this interval. This is one reason the physical processing pipeline records competing peaks and why isolated burst measurements are needed.

## 3. System architecture

The prototype consists of an acoustic transmitter, four receiving hydrophones, signal conditioning, an oscilloscope and a Python processing pipeline. The Arduino UNO R4 Minima generates the transmitter carrier. The oscilloscope records the conditioned receiver voltages; the physical workflow uses manual waveform export. The analysis software converts the exported data into a common time and voltage format, estimates delays and attempts localization.

The nominal mechanical layout places three hydrophones on an equilateral triangle and the fourth below its centroid. The coordinate convention and nominal positions are stored in [physical_array.json](../config/physical_array.json). The assembled frame is shown below. Its photograph does not establish the actual sensing coordinates.

![Assembled V6 hydrophone frame](../hardware/mechanical/photos/assembled_v6_frame.webp)

*Figure 1. Assembled V6 frame. Source: repository mechanical evidence.*

## 4. Simulation results

### 4.1 Geometry comparison

The geometry study used 300 source positions, six SNR levels and five geometries, for 9,000 waveform trials. Source range was 2–8 m, sample rate was 256 kHz and sound speed was 1480 m/s. The simulated signal was an approximately 4 ms chirp spanning 18–42 kHz. Source positions, noise draws and processing settings were matched across geometries. Each array had a maximum baseline of 0.25 m.

| Geometry | Median absolute TDOA error at 20 dB (µs) | Successful solves at 20 dB |
|---|---:|---:|
| Linear | 0.094 | 0/300 |
| Square planar | 0.097 | 0/300 |
| Cross planar | 0.097 | 0/300 |
| Tetrahedral | 0.083 | 298/300 |
| Three plus one | 0.093 | 297/300 |

Source: [geometry study summary](../results/simulation/geometry_study/geometry_summary.csv).

The median timing errors are similar across the five layouts. The difference in localization success comes primarily from geometric observability. The solver rejects the linear and planar arrays because the unconstrained three-dimensional position is ambiguous.

At 20 dB, the tetrahedral and three-plus-one layouts had median angular errors of 0.079° and 0.112°, respectively, among successful solves. Their median position errors were 0.635 m and 0.785 m, and their 95th-percentile angular errors were 0.424° and 0.515°. These values are taken directly from the saved geometry-study CSV, rather than the separate hydrophone-count study. Direction and position accuracy must be evaluated separately.

### 4.2 Hydrophone count

A second study used the same 300 sources and six SNR levels to compare four, five and six hydrophones within a 0.25 m maximum baseline. The total was 5,400 trials. The geometries were a tetrahedron, triangular bipyramid and octahedron, respectively.

| Hydrophones | Median angular error at 20 dB (deg) | Median position error at 20 dB (m) | Successful solves |
|---|---:|---:|---:|
| 4 | 0.139 | 1.53 | 299/300 |
| 5 | 0.077 | 0.551 | 298/300 |
| 6 | 0.065 | 0.491 | 300/300 |

Source: [hydrophone count study summary](../results/simulation/hydrophone_count_study/hydrophone_count_summary.csv).

Additional sensors reduced the median errors under these simulated conditions. The improvement from five to six sensors was smaller than the improvement from four to five. At 0 dB, the 95th-percentile position errors were 7.82 m, 32.2 m and 16.5 m for four, five and six sensors, respectively. Additional channels therefore did not eliminate large position errors. Four channels were retained for the prototype, which matches the available four-channel acquisition chain.

### 4.3 Remaining simulation studies

The noise, waveform, geometry-pair, H4-height and joint-geometry studies are recorded in the [research index](../docs/RESEARCH_INDEX.md). Their quantitative results and design-selection rationale require a further evidence review before inclusion in this draft.

## 5. Prototype and software verification

### Receiving-chain specifications

The Aquarian S1f hydrophone has a nominal linear frequency range of 4.4 Hz–108 kHz and receive sensitivity of −180 dBV re 1 µPa. Its typical IEPE excitation is 24 V at 4 mA. The PCB 482C05 provides 26 V excitation, adjustable current of 2–20 mA (factory setting 4 mA), and a specified frequency range of 0.1 Hz–1 MHz. These ratings support nominal compatibility at 40 kHz; actual excitation and system sensitivity have not been measured. The transmitter specification lists 40 kHz nominal frequency, but inconsistent part identifiers and the absence of an immersion rating prevent a verified underwater suitability claim.

Manufacturer references: [Aquarian S1, pp. 5–6](../hardware/datasheets/Aquarian_S1_datasheet.pdf); [PCB 482/483, p. 2](../hardware/datasheets/PCB_482_483_signal_conditioners.pdf); [ultrasonic transducer, pp. 1–2, 4](../hardware/datasheets/40kHz_ultrasonic_transducer.pdf).


The V6 frame has been assembled. The nominal upper triangle has a side length of 250 mm, and H4 is 400 mm below the triangle centroid. Actual sensing coordinates remain to be measured. The nominal geometry is therefore a design input rather than a metrology result.

The offline processing tools accept standardized waveform CSV or NPZ files. The manual CSV converter requires explicit channel labels and unit scales and rejects nonuniform sample timing. TOF processing detects a transmitter reference edge and receiver burst onset. Four-channel processing uses a shared window, bandpass filtering, GCC-PHAT and the position solver. Calibration tools estimate TOF latency and relative channel offsets. Signal-quality diagnostics and reporting tools retain rejected trials.

The Python regression suite passed 116 tests in 4.79 s at commit 11c713a. Arduino IDE verification reported 45,340 bytes of program storage out of 262,144 bytes and 4,124 bytes of dynamic memory out of 32,768 bytes. The IDE reported 17% and 12% usage, respectively, with 28,644 bytes remaining for local variables. Compilation was performed without a connected board. It establishes build success, not physical operation of the firmware revision.

Source: [host verification](../hardware/pinger/documentation/HOST_VERIFICATION.md).

## 6. Preliminary physical experiments

On December 12, 2026, a single-hydrophone bench experiment in air compared the receiver voltage with the transmitter powered and disabled. The nominal carrier frequency was 40 kHz and supply voltage was 5 V. The recorded values are transcriptions, not raw waveform samples. The retained sweep uses one ON/OFF pair at each distance; the earlier trial with the old probe was excluded.

| Separation (cm) | ON peak-to-peak (µV) | OFF peak-to-peak (µV) | ON/OFF ratio |
|---:|---:|---:|---:|
| 5 | 710 | 350 | 2.0286 |
| 10 | 640 | 340 | 1.8824 |
| 15 | 820 | 270 | 3.0370 |
| 20 | 550 | 290 | 1.8966 |
| 30 | 490 | 470 | 1.0426 |

Source: [measurements.csv](../results/physical_validation/2026-12-12/measurements.csv). The 10 cm OFF value is approximate.

The receiver voltage increased when the transmitter was powered at each recorded separation. The response was nonmonotonic, and the difference at 30 cm was only 20 µV. The ON/OFF peak-to-peak ratio is not a calibrated SNR measurement. With one pair per distance, repeatability and uncertainty cannot be quantified. Electrical coupling and reflections remain possible explanations for the observed response.

### 6.1 Burst optimization and propagation

EXP06 recorded 13 unique captures across three burst/averaging settings. The selected 250 µs/128-average setting detected all 12 ON channel observations and none of the 12 OFF observations. EXP07 recorded 12 unique captures at P5/P6, with 24/24 ON and 0/24 OFF channel detections. The P5–P6 mean absolute arrival-time shift discrepancy was 25.35 µs (approximately 8.7 mm equivalent path-length change at 343 m/s), supporting distance-dependent acoustic propagation without establishing absolute TOF accuracy.

![Propagation trend](../results/physical_validation/EXP07_propagation/analysis/propagation_trend.png)

### 6.2 Final four-channel physical evaluation

The inverted array used approximate tip geometry: 255 mm triangle side and 326 mm vertical separation. The transmitter commanded 40 kHz bursts of 250 µs; recordings used 128 averages and exported 400 kSa/s samples. P4–P6 retained 343 m/s and P7–P9 used 345.27 m/s based on reported room temperature. Processing used an 81-tap Hamming FIR bandpass (30–50 kHz), trailing ten-sample RMS, a six-times-baseline threshold sustained for ten samples, pairwise delay bounds and the unchanged nonlinear solver. This onset-based physical method is distinct from the simulated GCC-PHAT estimator.

The frame labels were used for distance measurements and wiring remained unchanged throughout the final day. Channel assignments were reconciled retrospectively to scope channel order 4,3,2,1; all other settings and raw data were preserved. No timing offsets were applied because fitted offsets worsened held-out timing discrepancies. Physical channel identity was not independently verified.

| Position | ON captures | Mean XYZ discrepancy (cm) |
|---|---:|---:|
| P4 | 3 | 5.90 |
| P5 | 3 | 4.52 |
| P6 | 3 | 4.12 |
| P7 | 3 | 3.30 |
| P8 | 4 | 5.21 |
| P9 | 3 | 4.75 |
| Overall | 19 | 4.66 |

Median, 95th percentile (linear interpolation) and maximum XYZ discrepancies were 4.85, 6.12 and 6.36 cm. Mean angular discrepancy was 6.25 degrees, mean range discrepancy 3.13 cm and mean TDOA absolute error 34.64 µs. All 19 ON captures produced candidates and zero of 72 OFF channel observations crossed the threshold. All trials and historical diagnostics are retained in the repository. The operator reran the final analysis and 116 regression tests successfully in 6.15 s.

![Horizontal localization projection](../results/physical_validation/EXP09_physical_localization/final_xy_projection.svg)

References were reconstructed from measured tip distances and approximate geometry, not independently surveyed coordinates. The 19 captures represent six source positions and averaged waveforms, not independent single bursts. The mapping was selected retrospectively. These results establish offline air-bench localization feasibility, not independently validated underwater accuracy.

## 7. Discussion and conclusion

The simulation results support non-coplanar geometry and show that accurate timing does not guarantee accurate range. The assembled four-channel prototype detected averaged acoustic bursts and produced physically bounded localization candidates at six air-bench positions. The final retrospective channel assignment was applied consistently without changing the solver. Further work should independently verify channel identity and acoustic-center coordinates, establish timing performance on independent captures, and validate the system in its intended environment before deployment.

## Appendix A — Project costs

Listed procurement totals $753.97. Reported ABS printing ($28.00) and TPU printing ($4.00) add $32.00, bringing the documented project cost to **$785.97**. Mechanical costs including PVC and printing total $44.00. Hydrophone costs and shared equipment are excluded; receipts have not been verified.

Sources: [BOM](../hardware/bom/README.md) and [fabrication costs](../hardware/bom/fabrication_costs.csv).

## Evidence and references

- [Repository research index](../docs/RESEARCH_INDEX.md)
- [Mechanical documentation](../hardware/mechanical/documentation/README.md)
- [Physical testing guide](../docs/PHYSICAL_TESTING_GUIDE.md)
- [December 12 experiment evidence](../results/physical_validation/2026-12-12/README.md)
- [Bill of materials](../hardware/bom/README.md)

Final physical evidence: [EXP09](../results/physical_validation/EXP09_physical_localization/README.md), [trial-level comparison](../results/physical_validation/EXP09_physical_localization/final_comparison.csv), [summary statistics](../results/physical_validation/EXP09_physical_localization/final_summary.csv). External theoretical references, course-template formatting, author details and remaining simulation coverage are pending.

# Project status — 2026-12-10

| Subsystem | Status |
| --- | --- |
| Localization algorithms | Implemented and covered by the software tests |
| Simulation research | Complete. Geometry, hydrophone count, noise, waveform, geometry pair, H4 height, and joint geometry studies are recorded |
| Virtual acquisition | Complete on synthetic `FourChannelRecord` inputs. `physical_measurement` is false |
| Mechanical frame | V6 CAD imported. Assembly and acceptance checks are reported complete by the team. Assembly photograph: `hardware/mechanical/photos/assembled_v6_frame.webp`. Measured coordinates are not in the repository |
| Pinger firmware | Active sketch is the Uno R4 Minima source. Upload and serial commands are reported working. Oscilloscope and acoustic checks are not recorded |
| Pinger electrical bench | Pending. Amplifier, supply, and transducer are unspecified. D8 still needs a hardware pull-down before a driver is attached |
| Receiving electronics | Physical integration pending |
| Acquisition | Software and mock path present. The MSOX2014A has not been read by this repository |
| Underwater localization | Not validated |
| Bill of materials | Structured BOM in [hardware/bom](hardware/bom/README.md). Nine advisor-approved entries total $753.97 in listed order costs. Purchase, delivery, and actual cost are not verified. Hydrophone cost and several package sizes are unknown |

## Evidence boundaries

Keep simulation tables, virtual-validation trials, bench captures, and underwater trials in separate directories. Do not label a synthetic result as a measurement.

## Not yet in the repository

Measured hydrophone coordinates, wiring and signal-conditioning notes, purchase receipts or confirmed actual costs, oscilloscope captures, synchronized four-channel recordings, and an in-water localization trial.

Historical simulation status: [snapshot](docs/history/PROJECT_STATUS_simulation_phase.md).

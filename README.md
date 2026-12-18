# Kelpie localization

Four-hydrophone acoustic localization for a RoboSub vehicle. The Python pipeline estimates time differences of arrival with GCC-PHAT and solves for source position. Simulation studies are complete. Underwater localization has not been measured.

## Status

| Area | State |
| --- | --- |
| Simulation research | Complete. Recorded studies are in [the research index](docs/RESEARCH_INDEX.md). |
| Virtual acquisition validation | Complete on synthetic records. No oscilloscope was connected. |
| Mechanical assembly | V6 frame reported assembled. CAD is in [hardware/mechanical](hardware/mechanical/documentation/README.md). The assembly photograph is in [Mechanical prototype](#mechanical-prototype). Measured sensor coordinates are not in the repository. |
| Pinger firmware | Uno R4 Minima sketch uploaded and serial commands reported working. See [pinger notes](hardware/pinger/documentation/README.md). |
| Electrical bench | Completed air-bench electrical and acoustic capture experiments. |
| Physical acquisition | Completed manual scope exports and offline four-channel localization. |
| Underwater localization | Not validated; outside completed bench scope. |

Nominal array used for the selected prototype: 3+1, 250 mm triangle, 400 mm vertical separation. Nominal coordinates are not a measurement of the built frame.

## Final physical validation

[Canonical experimental results](results/physical_validation/EXP09_physical_localization/README.md): 19/19 ON localization candidates at six air-bench positions, 0/72 OFF channel detections, mean XYZ discrepancy 4.66 cm, mean angular discrepancy 6.25 degrees. References reconstructed from tip distances; retrospective channel assignment not independently verified. Zero timing offsets. The physical onset estimator is distinct from the simulation GCC-PHAT estimator. All 116 regression tests passed on the verified analysis revision.

## Mechanical prototype

Assembled V6 hydrophone frame. The photograph shows the built array. It is not a measurement of hydrophone coordinates.

![Assembled V6 hydrophone frame](hardware/mechanical/photos/assembled_v6_frame.webp)

## Layout

| Path | Contents |
| --- | --- |
| [src](src/) | Preprocessing, GCC-PHAT, geometry, localization |
| [acquisition](acquisition/) | Synthetic acquisition model and manual export guidance |
| [simulations](simulations/) | Study runners. They read and write the result directories below |
| [results/simulation](results/simulation/) | Recorded simulation outputs, one directory per study |
| [results/virtual_validation](results/virtual_validation/) | Synthetic acquisition-to-localization run |
| [hardware](hardware/) | V6 mechanical files, the active R4 pinger, and the [bill of materials](hardware/bom/README.md) |
| [data](data/) | Synthetic captures and processed demo tables |
| [tests](tests/) | Software regression tests |
| [archive](archive/) | V2 CAD and the Uno R3 pinger |
| [docs](docs/) | Theory notes, research index, and historical snapshots |
| [report](report/) | Evidence index for the senior design report |

## Run the tests

Python 3.11 or newer, from the repository root:

```sh
python -m venv .venv
pip install -r requirements.txt
python -m pytest -v
```

Study runners rewrite their own result directory. Do not point them at another study's files. The output guards refuse those paths. Simulation and virtual-validation numbers are not underwater measurements.

See [project status](PROJECT_STATUS.md) and [changelog](CHANGELOG.md).

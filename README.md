# Kelpie — RoboSub acoustic localization

Four-hydrophone underwater acoustic localization research and prototype. The Python pipeline uses shared-window preprocessing, GCC-PHAT time differences of arrival and nonlinear localization.

## Status (2026-12-10)

- Simulation studies and virtual acquisition validation are recorded in the repository.
- Selected prototype: 3+1 array, nominal 250 mm triangle and 400 mm vertical separation.
- Mechanical assembly and acceptance checks reported complete by the project team; measured coordinates and photos still need to be committed.
- Arduino Uno R4 firmware upload and serial commands reported working; the tracked firmware remains the legacy AVR implementation until the actual R4 source is added.
- Pinger waveform, receiving electronics, synchronized physical acquisition and underwater localization remain unvalidated.

## Repository guide

| Location | Purpose |
|---|---|
| [src](src/) | Signal processing and localization |
| [acquisition](acquisition/) | Capture interfaces and virtual acquisition |
| [simulations](simulations/) | Reproducible study code |
| [Research index](docs/RESEARCH_INDEX.md) | Study outputs and evidence |
| [arduino_pinger](arduino_pinger/) | Legacy AVR firmware and verification procedures |
| [hardware](hardware/) | Current prototype documentation |
| [archive/cad_v2](archive/cad_v2/) | Superseded mechanical design |
| [tests](tests/) | Software regression tests |
| [report](report/) | Final report evidence index |

## Quick start

Python 3.11 or newer. From the repository root:

```sh
python -m venv .venv
# Activate the environment for your platform
pip install -r requirements.txt
python -m pytest -v
```

See [historical simulation instructions](docs/history/README_simulation_phase.md) and individual study READMEs for reproduction commands. Do not overwrite preserved experiment results unintentionally. Simulation and virtual results are not underwater measurements.

See [project status](PROJECT_STATUS.md), [software readiness audit](SOFTWARE_READINESS_AUDIT.md), and [changelog](CHANGELOG.md).

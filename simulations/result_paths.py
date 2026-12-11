"""Canonical experiment output directories.

Each study writes only under its own directory. Sibling experiment
directories stay protected so one runner cannot replace another's evidence.
"""

from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SIMULATION_RESULTS = PROJECT_ROOT / "results" / "simulation"
VIRTUAL_VALIDATION_RESULTS = PROJECT_ROOT / "results" / "virtual_validation"

STUDY_OUTPUTS = {
    "geometry_study": SIMULATION_RESULTS / "geometry_study",
    "hydrophone_count_study": SIMULATION_RESULTS / "hydrophone_count_study",
    "noise_study": SIMULATION_RESULTS / "noise_study",
    "waveform_study": SIMULATION_RESULTS / "waveform_study",
    "geometry_pair": SIMULATION_RESULTS / "geometry_pair",
    "h4_height_study": SIMULATION_RESULTS / "h4_height_study",
    "joint_geometry_study": SIMULATION_RESULTS / "joint_geometry_study",
    "virtual_validation": VIRTUAL_VALIDATION_RESULTS,
    "tdoa_demo": SIMULATION_RESULTS / "tdoa_demo",
}


def study_output(name: str) -> Path:
    try:
        return STUDY_OUTPUTS[name]
    except KeyError as exc:
        raise KeyError(f"unknown study output {name}") from exc


def protected_outputs(owner: str) -> tuple[Path, ...]:
    """Every recorded experiment directory except the caller's own."""
    if owner not in STUDY_OUTPUTS:
        raise KeyError(f"unknown study output {owner}")
    return tuple(path for key, path in STUDY_OUTPUTS.items() if key != owner)

"""Output guard. This study writes only under ``results/simulation/h4_height_study/``."""

from __future__ import annotations

from pathlib import Path

from simulations.result_paths import protected_outputs, study_output

OUTPUT_ROOT = study_output("h4_height_study")
PROTECTED_DIRS = protected_outputs("h4_height_study")


def assert_output_path(path: Path) -> Path:
    """Refuse every other experiment directory."""
    resolved = Path(path).resolve()
    root = OUTPUT_ROOT.resolve()
    if resolved != root and root not in resolved.parents:
        raise RuntimeError(f"refusing to write outside {root}: {resolved}")
    for protected in PROTECTED_DIRS:
        protected_resolved = protected.resolve()
        if resolved == protected_resolved or protected_resolved in resolved.parents:
            raise RuntimeError(f"refusing to write into protected results: {resolved}")
    return resolved


def output_path(*parts: str) -> Path:
    return assert_output_path(OUTPUT_ROOT.joinpath(*parts))

"""Output guard. This study writes only under ``results/virtual_validation/``."""

from __future__ import annotations

from pathlib import Path

from simulations.result_paths import PROJECT_ROOT, protected_outputs, study_output

OUTPUT_ROOT = study_output("virtual_validation")
PROTECTED_DIRS = protected_outputs("virtual_validation")


def assert_output_path(path: Path) -> Path:
    """Refuse every historical result directory."""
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

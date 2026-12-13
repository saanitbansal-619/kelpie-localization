"""Save one four-channel capture as NPZ, with an optional CSV copy.

Examples, from the repository root:

    python -m acquisition.cli capture --mock -o capture.npz --csv capture.csv
    python -m acquisition.cli replay capture.npz -o capture-copy.npz --csv capture.csv
"""

from __future__ import annotations

import argparse
import sys

from .errors import ScopeError
from .mock import open_mock
from .waveform import load_npz, save_csv, save_npz


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m acquisition.cli", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    capture = sub.add_parser("capture", help="Digitize CH1..CH4 once and save the record.")
    capture.add_argument("--mock", action="store_true", required=True, help="Use synthetic scope data.")
    capture.add_argument("-o", "--output", required=True, help="NPZ path.")
    capture.add_argument("--csv", help="Optional CSV path. Time and four voltage columns.")
    capture.add_argument("--points", type=int, default=None, help="Waveform points. Omit to ask the scope for the maximum.")
    capture.set_defaults(func=_capture)

    replay = sub.add_parser("replay", help="Reload an NPZ record and write it again. No instrument.")
    replay.add_argument("source")
    replay.add_argument("-o", "--output", required=True)
    replay.add_argument("--csv")
    replay.set_defaults(func=_replay)

    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except ScopeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


def _capture(args: argparse.Namespace) -> int:
    scope = open_mock()
    with scope:
        record = scope.capture(points=args.points)
    _write_outputs(record, args.output, args.csv)
    print(
        f"saved {args.output} backend={record.metadata['backend']} "
        f"points={record.samples.shape[1]} instrument_verified={record.metadata['instrument_verified']}"
    )
    return 0


def _replay(args: argparse.Namespace) -> int:
    record = load_npz(args.source)
    _write_outputs(record, args.output, args.csv)
    print(f"replayed {args.source} -> {args.output}")
    return 0


def _write_outputs(record, npz_path: str, csv_path: str | None) -> None:
    save_npz(npz_path, record)
    if csv_path:
        save_csv(csv_path, record)


if __name__ == "__main__":
    raise SystemExit(main())

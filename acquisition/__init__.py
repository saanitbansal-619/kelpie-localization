"""Laptop-side acquisition for a Keysight MSOX2014A.

Physical records are exported manually. ``open_mock`` exercises the same
parser and four-channel assembly with synthetic inputs.
"""

from .mock import open_mock
from .scope import KeysightMSOX2014A, parse_idn
from .waveform import FourChannelRecord, load_npz, save_csv, save_npz

__all__ = [
    "FourChannelRecord",
    "KeysightMSOX2014A",
    "load_npz",
    "open_mock",
    "parse_idn",
    "save_csv",
    "save_npz",
]

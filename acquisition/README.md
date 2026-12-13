# Waveform acquisition

Physical measurements use manual oscilloscope USB waveform CSV export. Stop a single acquisition with all required channels enabled; save the shared time axis and channel voltages, not screenshots alone. Preserve original files and compare exported values against the display. Native CSV layout must be checked on the actual instrument before conversion to `time_s,CH1_V,CH2_V,CH3_V,CH4_V` (two channels for TOF).

The synthetic protocol model and mock capture remain for regression testing only:

```bash
python -m pytest tests/test_msox_acquisition.py -v
python -m acquisition.cli capture --mock -o capture.npz --csv capture.csv
python -m acquisition.cli replay capture.npz -o capture-copy.npz
```

No physical acquisition is implied by these tests.

## Manual CSV conversion
Inspect the original header and units first. Example only (replace labels with exact exported labels):

    python -m scripts.convert_scope_csv raw.csv --time-column Time --channels CH1 CH2 --output converted.csv

For four channels list CH1 CH2 CH3 CH4 in physical mapping order. Defaults assume seconds and volts; use --time-scale 0.000001 for microseconds or --voltage-scale 0.001 for millivolts only when the original units warrant it. Converter accepts a shared numeric time column, rejects malformed or nonuniform samples, and does not overwrite files. Separate-channel exports or other layouts require inspection before use. Preserve originals.

# Waveform acquisition

Physical measurements use manual oscilloscope USB waveform CSV export. Stop a single acquisition with all required channels enabled; save the shared time axis and channel voltages, not screenshots alone. Preserve original files and compare exported values against the display. Native CSV layout must be checked on the actual instrument before conversion to `time_s,CH1_V,CH2_V,CH3_V,CH4_V` (two channels for TOF).

The synthetic protocol model and mock capture remain for regression testing only:

```bash
python -m pytest tests/test_msox_acquisition.py -v
python -m acquisition.cli capture --mock -o capture.npz --csv capture.csv
python -m acquisition.cli replay capture.npz -o capture-copy.npz
```

No physical acquisition is implied by these tests.

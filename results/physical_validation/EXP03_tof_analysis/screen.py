"""Conservative screening of EXP02 raw oscilloscope exports."""
from pathlib import Path
import csv
import numpy as np
from scipy.signal import firwin, lfilter

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "EXP02_final_distance_sweep"

def screen(path):
    a = np.loadtxt(path, delimiter=",", skiprows=2)
    t, tx, rx = a.T
    if len(t) != 2000 or not np.allclose(np.diff(t), 2.5e-6, rtol=1e-3, atol=0):
        raise ValueError("Unexpected capture sampling")
    k = np.flatnonzero(tx > 2)[0]
    if k != 1000 or abs(t[k]) > 1e-9:
        raise ValueError("Unexpected reference onset")
    h = firwin(81, [30000, 50000], pass_zero=False, fs=400000, window="hamming", scale=False)
    z = lfilter(h, [1], rx * 1e6)
    noise = np.sqrt(np.mean(z[100:960]**2))
    env = np.array([np.sqrt(np.mean(z[max(0,i-9):i+1]**2)) for i in range(len(z))])
    peak = np.max(env[1000:1800])
    hit = next((i for i in range(1000,1800) if np.all(env[i:i+10] >= 6*noise)), None)
    return noise, peak, peak/noise, None if hit is None else (hit-k)*2.5

if __name__ == "__main__":
    for d in range(5,31,5):
        for condition in ("ON","OFF"):
            values = screen(SOURCE / f"EXP02_{d:02d}cm_{condition}.csv")
            print(d, condition, *values)

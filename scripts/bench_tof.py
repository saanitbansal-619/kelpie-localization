"""Offline burst TOF measurement; run python -m scripts.bench_tof."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt

def load_capture(path, count):
    if path.suffix.lower() == ".npz":
        with np.load(path, allow_pickle=False) as data:
            t, x = data["time_s"], data["samples"]
    else:
        data = np.genfromtxt(path, delimiter=",", names=True)
        t = data["time_s"]
        x = np.array([data[f"CH{i+1}_V"] for i in range(count)])
    if t.ndim != 1 or x.ndim != 2 or x.shape[0] < count or x.shape[1] != len(t) or len(t)<100:
        raise ValueError("Invalid capture shape")
    if not np.isfinite(t).all() or not np.isfinite(x).all():
        raise ValueError("Nonfinite capture")
    dt = np.diff(t)
    step = np.median(dt)
    if step <= 0 or not np.allclose(dt, step, rtol=1e-3, atol=0):
        raise ValueError("Nonuniform time axis")
    return t, x[:count], float(1/step)

def arrival(x, fs, baseline, frequency=40000):
    if not np.isfinite(fs) or not np.isfinite(frequency) or frequency <= 0 or not 0 < baseline < len(x) or fs < 5*frequency or baseline < 5*fs/frequency:
        raise ValueError("Need >=5 samples/cycle and >=5 baseline cycles")
    y = sosfilt(butter(2, [frequency*.75, frequency*1.25], fs=fs,
                       btype="bandpass", output="sos"), x-np.mean(x[:baseline]))
    n = max(1, round(fs/frequency))
    # Causal RMS: no future samples enter the arrival detector.
    cs = np.r_[0., np.cumsum(y*y)]
    rms = np.sqrt(np.maximum(0, (cs[n:]-cs[:-n])/n))
    rms = np.r_[np.zeros(n-1), rms]
    noise = float(np.sqrt(np.mean(y[n:baseline]**2)))
    threshold = max(6*noise, .08*float(np.max(rms)), 1e-12)
    above = rms > threshold
    counts = np.r_[0, np.cumsum(above, dtype=np.int64)]
    hits = np.flatnonzero(counts[n:] - counts[:-n] == n)
    if not len(hits) or hits[0] < baseline:
        raise ValueError("No isolated burst after quiet baseline")
    return int(hits[0]), noise, threshold

def measure(t, x, fs, baseline, speed, latency=None):
    if not np.isfinite(speed) or speed <= 0 or (latency is not None and not np.isfinite(latency)):
        raise ValueError("Invalid speed or latency")
    if not 0 < baseline < len(t):
        raise ValueError("Invalid baseline")
    ref = x[0]
    low = np.median(ref[:baseline])
    high = np.max(ref)
    if high-low < 1:
        raise ValueError("Missing logic reference")
    edges = np.flatnonzero(ref > low+(high-low)/2)
    if not len(edges) or edges[0]<baseline:
        raise ValueError("Reference must start after quiet baseline")
    tx = int(edges[0])
    rx, noise, threshold = arrival(x[1], fs, baseline)
    delay = float(t[rx]-t[tx])
    corrected = None if latency is None else delay-latency
    return dict(delay_s=delay, tx_s=float(t[tx]), rx_s=float(t[rx]),
                noise_rms_v=noise, threshold_v=threshold,
                sound_speed_mps=speed, latency_s=latency,
                distance_m=None if corrected is None or corrected<0 else corrected*speed,
                status="uncalibrated" if corrected is None else ("negative_delay" if corrected<0 else "candidate"),
                warning="Arrival includes detector and hardware latency; EMI and clipping require independent checks.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("capture",type=Path)
    p.add_argument("--baseline-us",type=float,required=True)
    p.add_argument("--speed",type=float,default=343)
    p.add_argument("--latency-us",type=float)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    t,x,fs=load_capture(a.capture,2)
    if not np.isfinite(a.speed) or a.speed<=0 or not 0<a.baseline_us*1e-6<t[-1]-t[0]:
        p.error("Invalid speed or baseline")
    try:
        result=measure(t,x,fs,round(a.baseline_us*1e-6*fs),a.speed,
                       None if a.latency_us is None else a.latency_us*1e-6)
    except ValueError as exc:
        result={"status":"failed","reason":str(exc)}
    result.update(capture=str(a.capture),sample_rate_hz=fs)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open("x") as f:
        json.dump(result,f,indent=2,allow_nan=False)
    print(json.dumps(result,indent=2))
if __name__=="__main__":
    main()

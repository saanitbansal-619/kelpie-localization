"""Offline four-channel candidate localization from one isolated burst."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks
from scripts.bench_tof import load_capture, arrival
from src.signal_quality import metrics
from src.preprocessing import preprocess_multichannel
from src.tdoa import estimate_tdoas
from src.localization import localize_from_tdoa, direction_angles_deg

def analyze(t,x,fs,cfg,baseline,speed):
    if not np.isfinite(speed) or speed <= 0 or x.shape != (4, len(t)):
        raise ValueError("Invalid speed or channel count")
    if cfg.get("channel_mapping") != ["H1", "H2", "H3", "H4"]:
        raise ValueError("Expected CH1..CH4 mapped to H1..H4")
    h=np.asarray(cfg["coordinates_m"],float)
    offsets=np.asarray(cfg["relative_offsets_s"],float)
    if h.shape!=(4,3) or offsets.shape!=(4,) or not np.isfinite(h).all() or not np.isfinite(offsets).all() or offsets[0]!=0:
        raise ValueError("Invalid geometry or offsets")
    if not cfg["calibration_verified"] and np.any(offsets):
        raise ValueError("Unverified nonzero offsets")
    quality=[metrics(row,fs,baseline) for row in x]
    detections=[arrival(row,fs,baseline) for row in x]
    arrivals=[d[0] for d in detections]
    bounds=np.linalg.norm(h-h[0],axis=1)/speed
    # Shared window; keep relative sample timing intact.
    start=max(0,min(arrivals)-round(fs*.0005))
    stop=min(len(t),max(arrivals)+round(fs*.012))
    # Limit FFT memory while preserving the 40 kHz band and common timing.
    from scipy.signal import resample_poly
    factor=max(1,int(fs//500000))
    window=x[:,start:stop]
    if factor>1:
        window=resample_poly(window,1,factor,axis=1)
        fs=fs/factor
    y=preprocess_multichannel(window,fs,30000,50000)
    delays,diag=estimate_tdoas(y,fs,max_taus=bounds+np.abs(offsets),interpolation=8)
    corrected=delays-offsets
    flags=[]
    warnings=[]
    for i,q in enumerate(quality):
        if q['estimated_snr_db'] is None or q['estimated_snr_db'] < 6:
            warnings.append(f'CH{i+1}: low or undefined windowed SNR')
        if q['dominant_frequency_hz'] is None or not 30000 <= q['dominant_frequency_hz'] <= 50000:
            warnings.append(f'CH{i+1}: dominant frequency outside expected band')
    warnings.append('Clipping not checked; inspect scope and ADC rails')
    for i,d in enumerate(diag):
        if d is None: continue
        peaks,_=find_peaks(d.correlation)
        other=[j for j in peaks if abs(d.lags_seconds[j]-d.tau)>10e-6]
        if other and max(d.correlation[other])>=.8*d.peak_value:
            flags.append(f"CH{i+1}: competing correlation peaks")
        if d.peak_index in (0,len(d.correlation)-1):
            flags.append(f"CH{i+1}: boundary peak")
    if np.any(np.abs(corrected)>bounds+1/fs):
        flags.append("Physically impossible delay")
    pair_bounds=np.linalg.norm(h[:,None,:]-h[None,:,:],axis=2)/speed
    if np.any(np.abs(corrected[:,None]-corrected[None,:])>pair_bounds+1/fs):
        flags.append("Physically impossible pairwise delay")
    out=dict(tdoas_s=delays.tolist(),corrected_tdoas_s=corrected.tolist(),
             geometry_verified=cfg["geometry_verified"],calibration_verified=cfg["calibration_verified"],
             sound_speed_mps=speed,flags=flags,warnings=warnings,signal_quality=quality,
             arrival_times_s=[float(t[i]) for i in arrivals],analysis_sample_rate_hz=fs,position_m=None,status="rejected")
    if flags: return out
    result=localize_from_tdoa(h,corrected,sound_speed_mps=speed)
    if not result.success:
        out["flags"].append(result.failure_reason)
        return out
    center=h.mean(axis=0)
    az,el=direction_angles_deg(center,result.position_m)
    out.update(status="candidate",position_m=result.position_m.tolist(),
               distance_m=float(np.linalg.norm(result.position_m-center)),
               azimuth_deg=az,elevation_deg=el,residual_rms_s=result.residual_rms_s)
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("capture",type=Path)
    p.add_argument("--config",type=Path,default=Path("config/physical_array.json"))
    p.add_argument("--baseline-us",type=float,required=True)
    p.add_argument("--speed",type=float,default=1480)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    t,x,fs=load_capture(a.capture,4)
    if not np.isfinite(a.speed) or a.speed<=0 or not 0<a.baseline_us*1e-6<t[-1]-t[0]:
        p.error("Invalid speed or baseline")
    cfg=json.loads(a.config.read_text())
    try:
        out=analyze(t,x,fs,cfg,round(a.baseline_us*1e-6*fs),a.speed)
    except ValueError as exc:
        out={"status":"failed","reason":str(exc)}
    out.update(capture=str(a.capture),sample_rate_hz=fs,config=str(a.config))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open("x") as f: json.dump(out,f,indent=2,allow_nan=False)
    print(json.dumps(out,indent=2))
if __name__=="__main__":
    main()

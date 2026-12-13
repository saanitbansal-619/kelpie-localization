"""Fit latency from CSV columns distance_m,delay_s."""
import argparse
import json
from pathlib import Path
import numpy as np

def fit(distance,delay,speed):
    d,t=np.asarray(distance,float),np.asarray(delay,float)
    if d.ndim!=1 or d.shape!=t.shape or len(d)<3 or len(np.unique(d))<3 or not np.isfinite(d).all() or not np.isfinite(t).all() or np.any(d<0) or not np.isfinite(speed) or speed<=0:
        raise ValueError("Need at least three distinct finite nonnegative distances and positive sound speed")
    slope,intercept=np.polyfit(d,t,1)
    latency=float(np.mean(t-d/speed))
    residual=t-d/speed-latency
    return dict(latency_s=latency, fitted_slope_s_per_m=float(slope),
                fitted_intercept_s=float(intercept), expected_slope_s_per_m=1/speed,
                residual_rms_s=float(np.sqrt(np.mean(residual**2))),
                residuals_s=residual.tolist(), count=len(d), verified=False,
                warning="Review slope and residuals; calibration is not proof of acoustic propagation.")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv",type=Path)
    p.add_argument("--speed",type=float,default=343)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    data=np.genfromtxt(a.csv,delimiter=",",names=True)
    result=fit(data["distance_m"],data["delay_s"],a.speed)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open("x") as f: json.dump(result,f,indent=2,allow_nan=False)
    print(json.dumps(result,indent=2))
if __name__=="__main__":
    main()

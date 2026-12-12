"""Estimate relative channel offsets from known-source TDOA measurements."""
import argparse
import json
from pathlib import Path
import numpy as np

def fit(h, positions, delays, speed):
    h,p,d=map(lambda x:np.asarray(x,float),(h,positions,delays))
    if h.shape!=(4,3) or p.ndim!=2 or p.shape[1]!=3 or len(p)<3 or d.shape!=(len(p),4) or not all(np.isfinite(x).all() for x in (h,p,d)) or not np.isfinite(speed) or speed<=0:
        raise ValueError("Invalid calibration inputs")
    ranges=np.linalg.norm(p[:,None,:]-h[None,:,:],axis=2)
    expected=(ranges-ranges[:,:1])/speed
    errors=d-d[:,:1]-expected
    offsets=np.median(errors,axis=0)
    residual=errors-offsets
    return dict(relative_offsets_s=offsets.tolist(),residual_rms_s=np.sqrt(np.mean(residual**2,axis=0)).tolist(),residuals_s=residual.tolist(),calibration_verified=False,count=len(p))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path,help="JSON with positions_m and tdoas_s")
    p.add_argument("--config",type=Path,default=Path("config/physical_array.json"))
    p.add_argument("--speed",type=float,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    data=json.loads(a.input.read_text())
    cfg=json.loads(a.config.read_text())
    result=fit(cfg["coordinates_m"],data["positions_m"],data["tdoas_s"],a.speed)
    result["geometry_verified"]=cfg["geometry_verified"]
    with a.output.open("x") as f: json.dump(result,f,indent=2,allow_nan=False)
if __name__=="__main__": main()

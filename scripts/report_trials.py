"""Summarize explicitly labeled experimental trial JSON records."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np

def summarize(records):
    rows=[]
    for r in records:
        actual=r.get("actual_distance_m")
        estimate=r.get("distance_m")
        valid=r.get("status")=="candidate" and actual is not None and estimate is not None and np.isfinite([actual,estimate]).all()
        rows.append(dict(capture=r.get("capture"),status=r.get("status"),actual_distance_m=actual,estimated_distance_m=estimate,error_m=estimate-actual if valid else None))
    errors=np.array([r["error_m"] for r in rows if r["error_m"] is not None])
    stats=dict(total=len(rows),scored=len(errors),scored_fraction=len(errors)/len(rows) if rows else None)
    if len(errors):
        stats.update(mae_m=float(np.mean(abs(errors))),rmse_m=float(np.sqrt(np.mean(errors**2))),median_absolute_error_m=float(np.median(abs(errors))),std_signed_error_m=float(np.std(errors)),max_absolute_error_m=float(np.max(abs(errors))))
    return rows,stats

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path,help="JSON list of trial records including ground truth")
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--kind",choices=["physical","synthetic"],required=True)
    a=p.parse_args()
    rows,stats=summarize(json.loads(a.manifest.read_text()))
    a.output.mkdir(parents=True,exist_ok=False)
    with (a.output/"trials.csv").open("x") as f:
        w=csv.DictWriter(f,fieldnames=["capture","status","actual_distance_m","estimated_distance_m","error_m"]);w.writeheader();w.writerows(rows)
    (a.output/"summary.json").write_text(json.dumps(dict(kind=a.kind,**stats),indent=2,allow_nan=False))
    import matplotlib.pyplot as plt
    good=[r for r in rows if r["error_m"] is not None]
    if good:
        x=[r["actual_distance_m"] for r in good]; y=[r["estimated_distance_m"] for r in good]
        fig,ax=plt.subplots()
        ax.scatter(x,y,label="Scored trials")
        lo,hi=min(x+y),max(x+y)
        ax.plot([lo,hi],[lo,hi],"--",label="Ideal")
        ax.set(xlabel="Actual distance (m)",ylabel="Estimated distance (m)",title=f"{a.kind.title()} ranging: {len(good)}/{len(rows)} scored")
        ax.legend();fig.tight_layout()
        for ext in ("png","pdf"): fig.savefig(a.output/f"distance.{ext}",dpi=300)
        plt.close(fig)
if __name__=="__main__": main()

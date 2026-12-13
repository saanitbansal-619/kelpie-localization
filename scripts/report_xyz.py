"""Score XYZ localization candidates against independently measured positions."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np

def summarize(records):
    rows=[]
    for r in records:
        actual=np.asarray(r.get("actual_position_m"),float)
        estimate=np.asarray(r.get("position_m"),float)
        valid=r.get("status")=="candidate" and actual.shape==estimate.shape==(3,) and np.isfinite(actual).all() and np.isfinite(estimate).all()
        row={"capture":r.get("capture"),"status":r.get("status")}
        for i,axis in enumerate("xyz"):
            row["actual_"+axis+"_m"]=float(actual[i]) if actual.shape==(3,) and np.isfinite(actual[i]) else None
            row["estimated_"+axis+"_m"]=float(estimate[i]) if estimate.shape==(3,) and np.isfinite(estimate[i]) else None
            row["error_"+axis+"_m"]=float(estimate[i]-actual[i]) if valid else None
        row["position_error_m"]=float(np.linalg.norm(estimate-actual)) if valid else None
        rows.append(row)
    good=[r for r in rows if r["position_error_m"] is not None]
    stats={"total":len(rows),"scored":len(good),"scored_fraction":len(good)/len(rows) if rows else None}
    if good:
        e=np.array([r["position_error_m"] for r in good])
        stats.update(mean_position_error_m=float(e.mean()),rmse_position_m=float(np.sqrt(np.mean(e**2))),median_position_error_m=float(np.median(e)),max_position_error_m=float(e.max()))
        stats["axis_rmse_m"]={a:float(np.sqrt(np.mean([r["error_"+a+"_m"]**2 for r in good]))) for a in "xyz"}
    return rows,stats

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    p.add_argument("--kind",choices=["physical","synthetic"],required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    rows,stats=summarize(json.loads(a.manifest.read_text()))
    if not rows: p.error("Empty manifest")
    a.output.mkdir(parents=True,exist_ok=False)
    with (a.output/"xyz_trials.csv").open("x") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (a.output/"summary.json").write_text(json.dumps(dict(kind=a.kind,**stats),indent=2,allow_nan=False))
    good=[r for r in rows if r["position_error_m"] is not None]
    if good:
        import matplotlib.pyplot as plt
        fig,ax=plt.subplots()
        for axis in "xyz":
            ax.scatter([r["actual_"+axis+"_m"] for r in good],[r["estimated_"+axis+"_m"] for r in good],label=axis.upper())
        vals=[r[k] for r in good for k in r if k.startswith(("actual_","estimated_"))]
        lo,hi=min(vals),max(vals)
        ax.plot([lo,hi],[lo,hi],"--",label="Ideal")
        ax.set(xlabel="Measured coordinate (m)",ylabel="Estimated coordinate (m)",title=f"{a.kind.title()} XYZ: {len(good)}/{len(rows)} scored")
        ax.legend();fig.tight_layout()
        for ext in ("png","pdf"): fig.savefig(a.output/f"xyz_comparison.{ext}",dpi=300)
        plt.close(fig)
if __name__=="__main__": main()

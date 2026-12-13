"""Convert a manually exported waveform CSV without guessing units or channel order."""
import argparse
import csv
from pathlib import Path
import numpy as np

def convert(source, output, time_column, channels, time_scale=1., voltage_scale=1.):
    if len(channels) not in (2,4) or len(set([time_column,*channels])) != len(channels)+1:
        raise ValueError("Select distinct time and two or four voltage columns")
    if not np.isfinite([time_scale,voltage_scale]).all() or min(time_scale,voltage_scale)<=0:
        raise ValueError("Invalid unit scale")
    with Path(source).open(encoding="utf-8-sig",newline="") as f:
        reader=csv.reader(f)
        selected=[time_column,*channels]
        for row in reader:
            row=[v.strip() for v in row]
            if all(row.count(v)==1 for v in selected):
                indices=[row.index(v) for v in selected]
                width=len(row)
                break
        else:
            raise ValueError("Requested header not found; inspect original CSV")
        values=[]
        for row in reader:
            if not any(v.strip() for v in row): continue
            if len(row)!=width:
                raise ValueError("Unexpected waveform row width")
            values.append([float(row[i]) for i in indices])
    a=np.asarray(values,float)
    if a.ndim!=2 or len(a)<100 or not np.isfinite(a).all():
        raise ValueError("Need at least 100 finite samples")
    a[:,0]*=time_scale
    a[:,1:]*=voltage_scale
    dt=np.diff(a[:,0])
    if np.any(dt<=0) or not np.allclose(dt,np.median(dt),rtol=1e-3,atol=0):
        raise ValueError("Nonuniform or nonmonotonic time axis")
    output=Path(output)
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("x") as f:
        np.savetxt(f,a,delimiter=",",header="time_s,"+",".join(f"CH{i+1}_V" for i in range(len(channels))),comments="")
    return {"samples":len(a),"sample_rate_hz":float(1/np.median(dt))}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--time-column",required=True)
    p.add_argument("--channels",nargs="+",required=True)
    p.add_argument("--time-scale",type=float,default=1.)
    p.add_argument("--voltage-scale",type=float,default=1.)
    a=p.parse_args()
    print(convert(a.source,a.output,a.time_column,a.channels,a.time_scale,a.voltage_scale))
if __name__=="__main__": main()

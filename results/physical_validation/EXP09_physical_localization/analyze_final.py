"""Final retrospective channel assignment; unchanged solver and raw captures."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.signal import firwin,lfilter
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from src.localization import localize_from_tdoa, angular_error_between_points_deg
BASE=ROOT/'results/physical_validation'
OUT=Path(__file__).resolve().parent
r=.255/np.sqrt(3)
H=np.array([[r,0,0],[-r/2,.1275,0],[-r/2,-.1275,0],[0,0,.326]])
D={'P4':[.16,.33,.28,.38],'P5':[.28,.50,.40,.43],'P6':[.38,.61,.49,.53]}
groups=[]
for p,folder,prefix,on,off in [('P4','EXP06_averaging','250us_AVG128',[14,16,18],[20,22,24]),('P5','EXP07_propagation','P5',[28,30,32],[34,36,38]),('P6','EXP07_propagation','P6',[40,42,44],[46,48,50])]:
    for state,ids in [('ON',on),('OFF',off)]:
        for i in ids: groups.append((p,state,BASE/folder/'raw'/f'{prefix}_{state}'/f'scope_{i}.csv'))
for row in csv.DictReader((OUT/'source_measurements.csv').open()):
    D[row['position']]=[float(row[f'H{i}_tip_distance_cm'])/100 for i in range(1,5)]
for row in csv.DictReader((OUT/'file_manifest.csv').open()):
    groups.append((row['position'],row['condition'],OUT/row['renamed_csv']))
rows=[]
for p,state,path in groups:
    c=343 if p in ('P4','P5','P6') else 345.27
    d=np.array(D[p])
    ref=np.linalg.solve(2*(H[0]-H[1:]),d[1:]**2-d[0]**2+np.sum(H[0]**2)-np.sum(H[1:]**2,axis=1))
    a=np.loadtxt(path,delimiter=',',skiprows=2)
    assert a.shape==(2000,5) and np.isfinite(a).all()
    fs=1/np.median(np.diff(a[:,0]))
    assert np.allclose(np.diff(a[:,0]),1/fs,rtol=1e-6,atol=1e-12)
    for mode,order in [('alternative',[4,3,2,1])]:
        y=lfilter(firwin(81,[30000,50000],pass_zero=False,fs=fs),[1],a[:,order].T,axis=1)
        arrivals=[]
        for v in y:
            noise=np.sqrt(np.mean(v[100:960]**2))
            env=np.sqrt(np.convolve(v*v,np.ones(10)/10)[:len(v)])/noise
            hits=np.flatnonzero(np.convolve((env[1000:1800]>=6).astype(int),np.ones(10,dtype=int),'valid')==10)
            arrivals.append(a[1000+hits[0],0] if len(hits) else np.nan)
        rec=dict(position=p,condition=state,file=path.name,mapping=mode,detected=sum(np.isfinite(arrivals)),status='missing_arrival',reference_x=ref[0],reference_y=ref[1],reference_z=ref[2])
        if np.isfinite(arrivals).all():
            t=np.array(arrivals)-arrivals[0]
            rec['tdoa_mae_us']=np.mean(np.abs(t[1:]-(d[1:]-d[0])/c))*1e6
            if any(abs(t[i]-t[j])>np.linalg.norm(H[i]-H[j])/c+1/fs for i in range(4) for j in range(i)):
                rec['status']='pair_bound_violation'
            else:
                fit=localize_from_tdoa(H,t,c)
                rec['status']='candidate' if fit.success else fit.failure_reason
                if fit.success:
                    q=fit.position_m
                    rec.update(x=q[0],y=q[1],z=q[2],discrepancy_m=np.linalg.norm(q-ref),angular_error_deg=angular_error_between_points_deg(H.mean(axis=0),q,ref),range_error_m=abs(np.linalg.norm(q-H.mean(axis=0))-np.linalg.norm(ref-H.mean(axis=0))),residual_us=fit.residual_rms_s*1e6)
        rows.append(rec)
fields=list(dict.fromkeys(k for row in rows for k in row))
with (OUT/'final_comparison.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
for mode in ('alternative',):
    on=[r for r in rows if r['mapping']==mode and r['condition']=='ON']
    off=[r for r in rows if r['mapping']==mode and r['condition']=='OFF']
    ok=[r for r in on if r['status']=='candidate']
    print(mode,'ON candidates',len(ok),'/',len(on),'OFF detections',sum(r['detected'] for r in off),'/',4*len(off))
    for key in ('discrepancy_m','angular_error_deg','range_error_m'):
        print(key,np.mean([r[key] for r in ok]) if ok else 'N/A')

summary=[]
for position in ['P4','P5','P6','P7','P8','P9','Overall']:
    selected=[r for r in rows if r['condition']=='ON' and r['status']=='candidate' and (position=='Overall' or r['position']==position)]
    v=np.array([r['discrepancy_m'] for r in selected])*100
    summary.append(dict(position=position,mapping='alternative',n=len(v),mean_xyz_cm=np.mean(v),median_xyz_cm=np.median(v),p95_xyz_cm=np.percentile(v,95),max_xyz_cm=np.max(v),mean_tdoa_us=np.mean([r['tdoa_mae_us'] for r in selected]),mean_angle_deg=np.mean([r['angular_error_deg'] for r in selected]),mean_range_cm=100*np.mean([r['range_error_m'] for r in selected])))
with (OUT/'final_summary.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
assert len(rows)==37 and len(ok)==19 and sum(r['detected'] for r in off)==0

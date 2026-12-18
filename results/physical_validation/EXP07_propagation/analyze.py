from pathlib import Path
import csv, hashlib
import numpy as np
from scipy.signal import firwin,lfilter
root=Path(__file__).resolve().parent
rows=[]
for p in sorted((root/'raw').glob('*/*.csv')):
 a=np.loadtxt(p,delimiter=',',skiprows=2); t=a[:,0]; fs=1/np.median(np.diff(t)); assert a.shape==(2000,5) and np.allclose(np.diff(t),1/fs)
 for ch in range(1,5):
  x=a[:,ch]*1e6; y=lfilter(firwin(81,[30000,50000],pass_zero=False,fs=fs),[1],x); noise=np.sqrt(np.mean(y[100:960]**2)); env=np.sqrt(np.convolve(y*y,np.ones(10)/10,mode='full')[:len(y)]); hit=np.flatnonzero(np.convolve((env[1000:1800]>=6*noise).astype(int),np.ones(10,dtype=int),mode='valid')==10); onset=t[1000+hit[0]]*1e6 if len(hit) else ''
  rows.append([p.parent.name,p.name,ch,fs,hashlib.sha256(p.read_bytes()).hexdigest(),np.std(x),noise,max(env[1000:1800])/noise,onset,{1:"H4",2:"H3",3:"H2",4:"H1"}[ch]])
with (root/'analysis'/'screening.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['condition','file','channel','sample_rate_hz','sha256','ac_rms_uv','filtered_background_uv','peak_background_ratio','uncorrected_onset_us','hydrophone']);w.writerows(rows)
print(f'{len(rows)//4} captures; {len(set(r[4] for r in rows))} unique hashes')
# Compare positions using measured tip distances; no latency correction.
import matplotlib.pyplot as plt
D={'P4':[.16,.33,.28,.38],'P5':[.28,.50,.40,.43],'P6':[.38,.61,.49,.53]}
# P4 reference means from EXP06, corrected mapping, rounded as reported.
with (root.parent/'EXP06_averaging'/'analysis'/'screening.csv').open() as f:
 p4=list(csv.DictReader(f))
M={'P4':[np.mean([float(r['uncorrected_onset_us']) for r in p4 if r['condition']=='250us_AVG128_ON' and r['hydrophone']==h and r['uncorrected_onset_us']]) for h in ('H1','H2','H3','H4')]}
for pos in ('P5','P6'):
 M[pos]=[np.mean([float(r[8]) for r in rows if r[0]==pos+'_ON' and r[-1]==h and r[8]!='']) for h in ('H1','H2','H3','H4')]
with (root/'analysis'/'delay_comparison.csv').open('w',newline='') as f:
 w=csv.writer(f); w.writerow(['hydrophone','from','to','expected_shift_us','measured_shift_us','signed_error_us'])
 for a,b in [('P4','P5'),('P5','P6')]:
  for i in range(4):
   e=(D[b][i]-D[a][i])/343*1e6; m=M[b][i]-M[a][i]; w.writerow([f'H{i+1}',a,b,e,m,m-e])
for i in range(4): plt.plot([D[p][i]*100 for p in D],[M[p][i] for p in D],marker='o',label=f'H{i+1}')
plt.xlabel('Measured pinger-to-tip distance (cm)'); plt.ylabel('Uncorrected threshold onset (µs)'); plt.legend(); plt.grid(alpha=.25); plt.tight_layout(); plt.savefig(root/'analysis'/'propagation_trend.png',dpi=180)

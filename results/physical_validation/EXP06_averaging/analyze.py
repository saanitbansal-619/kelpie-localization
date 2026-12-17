from pathlib import Path
import csv, hashlib
import numpy as np
from scipy.signal import firwin,lfilter
root=Path(__file__).resolve().parent
rows=[]
# December 15 wiring: retrospectively reconciled scope CH1=H4, CH2=H3, CH3=H2, CH4=H1.
HYDROPHONE_BY_SCOPE = {1:'H4', 2:'H3', 3:'H2', 4:'H1'}
for p in sorted((root/'raw').glob('*/*.csv')):
 a=np.loadtxt(p,delimiter=',',skiprows=2); t=a[:,0]; fs=1/np.median(np.diff(t)); assert a.shape==(2000,5) and np.allclose(np.diff(t),1/fs)
 for ch in range(1,5):
  x=a[:,ch]*1e6; y=lfilter(firwin(81,[30000,50000],pass_zero=False,fs=fs),[1],x); noise=np.sqrt(np.mean(y[100:960]**2)); env=np.sqrt(np.convolve(y*y,np.ones(10)/10,mode='full')[:len(y)]); hit=np.flatnonzero(np.convolve((env[1000:1800]>=6*noise).astype(int),np.ones(10,dtype=int),mode='valid')==10); onset=t[1000+hit[0]]*1e6 if len(hit) else ''
  rows.append([p.parent.name,p.name,ch,fs,hashlib.sha256(p.read_bytes()).hexdigest(),np.std(x),noise,max(env[1000:1800])/noise,onset,HYDROPHONE_BY_SCOPE[ch]])
with (root/'analysis'/'screening.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['condition','file','channel','sample_rate_hz','sha256','ac_rms_uv','filtered_background_uv','peak_background_ratio','uncorrected_onset_us','hydrophone']);w.writerows(rows)
print(f'{len(rows)//4} captures; {len(set(r[4] for r in rows))} unique hashes')

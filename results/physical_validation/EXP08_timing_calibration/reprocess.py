"""Reproduce EXP08 raw onset and exploratory GCC-PHAT screening."""
from pathlib import Path
import csv
import numpy as np
from scipy.signal import firwin, lfilter
ROOT=Path(__file__).resolve().parent
GROUPS=[('P4','EXP06_averaging','250us_AVG128',[14,16,18],[20,22,24]),('P5','EXP07_propagation','P5',[28,30,32],[34,36,38]),('P6','EXP07_propagation','P6',[40,42,44],[46,48,50])]
D={'P4':[.16,.33,.28,.38],'P5':[.28,.50,.40,.43],'P6':[.38,.61,.49,.53]}
def process():
    on,off,gcc=[],[],[]
    for pos,folder,prefix,onids,offids in GROUPS:
        for state,ids in [('ON',onids),('OFF',offids)]:
            for id in ids:
                path=ROOT.parent/folder/'raw'/f'{prefix}_{state}'/f'scope_{id}.csv'
                a=np.loadtxt(path,delimiter=',',skiprows=2)
                assert a.shape==(2000,5) and np.isfinite(a).all()
                fs=1/np.median(np.diff(a[:,0]))
                assert np.allclose(np.diff(a[:,0]),1/fs,rtol=1e-6,atol=1e-12)
                x=a[:,[4,2,3,1]].T
                y=lfilter(firwin(81,[30000,50000],pass_zero=False,fs=fs),[1],x,axis=1)
                for i,v in enumerate(y):
                    noise=np.sqrt(np.mean(v[100:960]**2))
                    env=np.sqrt(np.convolve(v*v,np.ones(10)/10)[:len(v)])/noise
                    hits=np.flatnonzero(np.convolve((env[1000:1800]>=6).astype(int),np.ones(10,dtype=int),'valid')==10)
                    t=a[1000+hits[0],0]*1e6 if len(hits) else ''
                    if state=='ON': on.append([pos,f'scope_{id}.csv',f'H{i+1}',D[pos][i],t])
                    else: off.append([pos,id,f'H{i+1}',max(env[1000:1800]),t])
                if state=='ON':
                    F=np.fft.fft(x[:,1000:]*np.hanning(1000),4096,axis=1)
                    f=np.abs(np.fft.fftfreq(4096,1/fs))
                    for i in range(1,4):
                        cross=F[i]*F[0].conj()
                        phat=np.divide(cross,np.abs(cross),out=np.zeros_like(cross),where=(np.abs(cross)>0)&(f>=30000)&(f<=50000))
                        c=np.abs(np.fft.ifft(phat))
                        lim=500 if i==3 else 300
                        peaks=sorted([(k,c[k%4096]) for k in range(-lim+1,lim) if c[k%4096]>=max(c[(k-1)%4096],c[(k+1)%4096])],key=lambda p:p[1],reverse=True)
                        gcc.append([pos,id,f'H{i+1}',peaks[0][0]/fs*1e6,peaks[1][1]/peaks[0][1]])
    return on,off,gcc
if __name__=='__main__':
    on,off,gcc=process()
    assert len(on)==len(off)==36 and len(gcc)==27
    assert all(r[-1]!='' for r in on) and all(r[-1]=='' for r in off)
    for name,header,rows in [('raw_onsets',['position','file','hydrophone','distance_m','onset_us'],on),('off_controls',['position','scope_file','hydrophone','peak_background_ratio','onset_us'],off),('gcc_phat',['position','scope_file','hydrophone','delay_us','second_peak_ratio'],gcc)]:
        with (ROOT/f'{name}_reproduced.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(header);w.writerows(rows)
    print('36 ON detections, zero of 36 OFF detections; 27 GCC estimates')

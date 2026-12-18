import numpy as np, hashlib, pathlib, csv, shutil, zipfile
from scipy.signal import firwin,lfilter
import matplotlib.pyplot as plt
root=pathlib.Path(__file__).resolve().parent; p=root/'raw'
groups={'OFF':[90,92,94],'P1':[96,98,100],'P2':[102,104,106,108],'P3':[112,114,116,117]}; h=firwin(81,[30000,50000],fs=400000,pass_zero=False,scale=False)
rows=[]; avgrows=[]; seen={}; fig,axs=plt.subplots(4,1,figsize=(9,10),sharex=True)
for (g,ids),ax in zip(groups.items(),axs):
 xs=[]
 for i in ids:
  f=p/g/f'scope_{i}.csv'; a=np.loadtxt(f,delimiter=',',skiprows=2); assert a.shape==(2000,5) and np.allclose(np.diff(a[:,0]),2.5e-6,atol=1e-10); sha=hashlib.sha256(f.read_bytes()).hexdigest(); dup=seen.get(sha); seen[sha]=i; x=a[:,1:]*1e6; z=lfilter(h,[1],x,axis=0); env=np.sqrt(np.array([np.mean(z[max(0,j-9):j+1]**2,axis=0) for j in range(len(z))])); ratio=env[1000:1800].max(axis=0)/np.sqrt(np.mean(z[100:960]**2,axis=0)); rows.append([g,i,dup or '',*ratio]); print(g,i,dup,np.round(ratio,2));
  if dup is None: xs.append(x)

 z=lfilter(h,[1],np.mean(xs,axis=0),axis=0); env=np.sqrt(np.array([np.mean(z[max(0,j-9):j+1]**2,axis=0) for j in range(len(z))])); noise=np.sqrt(np.mean(z[100:960]**2,axis=0)); ratio=env[1000:1800].max(axis=0)/noise; hits=[next((j for j in range(1000,1800) if np.all(env[j:j+10,k]>=6*noise[k])),None) for k in range(4)]; avgrows.append([g,len(xs),*ratio,*[None if j is None else (j-1000)*2.5 for j in hits]]); print('AVG',g,len(xs),np.round(ratio,2),hits); ax.plot(a[:,0]*1e3,env); ax.axvline(0,ls='--',color='gray'); ax.set_ylabel(g+' (µV)'); ax.legend(['H1','H2','H3','H4'],loc='upper right',ncol=4)
axs[-1].set_xlabel('Time relative to external trigger (ms)'); fig.tight_layout(); fig.savefig(root/'averaged_envelopes.png',dpi=180); plt.close(fig)
for name,header,data in [('individual.csv',['condition','source_number','duplicate_of','H1_ratio','H2_ratio','H3_ratio','H4_ratio'],rows),('averages.csv',['condition','n','H1_ratio','H2_ratio','H3_ratio','H4_ratio','H1_cross_us','H2_cross_us','H3_cross_us','H4_cross_us'],avgrows)]:
 with open(root/name,'w') as f: w=csv.writer(f); w.writerow(header); w.writerows(data)

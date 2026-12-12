"""Windowed voltage metrics; clipping requires independently known ADC rails."""
import numpy as np

def metrics(x, fs, baseline, rails=None):
    x=np.asarray(x,float)
    if x.ndim!=1 or not np.isfinite(x).all() or not np.isfinite(fs) or fs<=0 or not 2<=baseline<len(x)-2:
        raise ValueError("Invalid waveform or baseline")
    noise=x[:baseline]-np.mean(x[:baseline])
    signal=x[baseline:]-np.mean(x[baseline:])
    nr=float(np.sqrt(np.mean(noise**2)))
    sr=float(np.sqrt(np.mean(signal**2)))
    power=max(0.,sr**2-nr**2)
    snr=float(10*np.log10(power/nr**2)) if nr>0 and power>0 else None
    spectrum=np.abs(np.fft.rfft(signal*np.hanning(len(signal))))
    spectrum[0]=0
    freq=float(np.argmax(spectrum)*fs/len(signal)) if np.max(spectrum)>0 else None
    clipping=None
    if rails is not None:
        lo,hi=rails
        if not np.isfinite([lo,hi]).all() or lo>=hi: raise ValueError("Invalid rails")
        clipping=bool(np.any((x<=lo)|(x>=hi)))
    return dict(vpp=float(np.ptp(x)),ac_rms_v=sr,noise_rms_v=nr,estimated_snr_db=snr,dominant_frequency_hz=freq,clipping=clipping,clipping_checked=rails is not None)

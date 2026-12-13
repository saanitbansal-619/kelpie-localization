import numpy as np
from scripts.calibrate_tof import fit as tof_fit
from scripts.calibrate_channels import fit as channel_fit
from scripts.bench_tof import measure
from src.signal_quality import metrics
from scripts.report_trials import summarize

def test_tof_calibration():
    d=np.array([.04,.08,.16,.32])
    assert abs(tof_fit(d,d/343+30e-6,343)["latency_s"]-30e-6)<1e-12

def test_channel_calibration():
    h=np.array([[0,0,0],[.25,0,0],[0,.25,0],[0,0,-.4]])
    p=np.array([[1,2,3],[2,1,3],[3,2,1]])
    r=np.linalg.norm(p[:,None]-h[None],axis=2)
    offsets=np.array([0,1e-6,-2e-6,3e-6])
    assert np.allclose(channel_fit(h,p,(r-r[:,:1])/1480+offsets,1480)["relative_offsets_s"],offsets)

def test_burst_tof():
    fs=1e6
    t=np.arange(6000)/fs
    ref=5*((t>=.001)&(t<.002)&(np.sin(2*np.pi*40000*t)>0))
    rx=.002*np.sin(2*np.pi*40000*t)*((t>=.0013)&(t<.0023))
    out=measure(t,np.array([ref,rx]),fs,500,343)
    assert abs(out["delay_s"]-.0003)<.0001
    assert out["distance_m"] is None

def test_quality_rails():
    assert metrics(np.array([0,0,0,1,0,-1,0]),1e6,3,(-1,1))["clipping"]
    assert metrics(np.arange(10),1e6,3)["clipping"] is None

def test_failed_trials_retained():
    rows,stats=summarize([{"status":"candidate","actual_distance_m":1,"distance_m":1.1},{"status":"failed"}])
    assert len(rows)==2 and stats["scored_fraction"]==.5

def test_manual_csv_conversion(tmp_path):
    from scripts.convert_scope_csv import convert
    from scripts.bench_tof import load_capture
    source=tmp_path/"raw.csv"
    source.write_text("Instrument metadata\nTime,Channel 1,Channel 2\n"+"\n".join(f"{i},5,2" for i in range(200)))
    output=tmp_path/"converted.csv"
    convert(source,output,"Time",["Channel 1","Channel 2"],1e-6,1e-3)
    t,x,fs=load_capture(output,2)
    assert np.isclose(fs,1e6) and np.allclose(x[1],.002)

def test_manual_csv_rejects_wrong_header(tmp_path):
    import pytest
    from scripts.convert_scope_csv import convert
    source=tmp_path/"raw.csv"
    source.write_text("Time,A,B\n0,1,2\n")
    with pytest.raises(ValueError):
        convert(source,tmp_path/"out.csv","Time",["A","C"])

def test_arrival_rejects_silence():
    import pytest
    from scripts.bench_tof import arrival
    with pytest.raises(ValueError):
        arrival(np.zeros(2000),1e6,500)

def test_xyz_reporting():
    from scripts.report_xyz import summarize
    rows,stats=summarize([{"status":"candidate","actual_position_m":[0,0,0],"position_m":[.3,.4,0]},{"status":"rejected"}])
    assert np.isclose(stats["rmse_position_m"],.5)
    assert stats["scored_fraction"]==.5
    assert rows[1]["position_error_m"] is None

def test_four_channel_burst_pipeline():
    from scripts.localize_capture import analyze
    h=np.array([[.144337567,0,0],[-.072168784,.125,0],[-.072168784,-.125,0],[0,0,-.4]])
    cfg=dict(coordinates_m=h.tolist(),channel_mapping=["H1","H2","H3","H4"],relative_offsets_s=[0]*4,geometry_verified=False,calibration_verified=False)
    fs=1e6
    t=np.arange(6000)/fs
    p=np.array([.1,.2,.3])
    delays=np.linalg.norm(h-p,axis=1)/343
    u=t[None,:]-.001-delays[:,None]
    x=.002*np.sin(2*np.pi*40000*u)*np.exp(-((u-.00035)/.00012)**2)*((u>=0)&(u<.0007))
    out=analyze(t,x,fs,cfg,500,343)
    assert len(out["signal_quality"])==4
    assert np.allclose(out["tdoas_s"],delays-delays[0],atol=5e-6)
    assert out["status"] in ("candidate","rejected")
    if out["status"]=="candidate":
        assert np.linalg.norm(np.array(out["position_m"])-p)<.05
    else:
        assert out["flags"]

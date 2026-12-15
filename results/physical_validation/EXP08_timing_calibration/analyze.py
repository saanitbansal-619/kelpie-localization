"""Exploratory calibration from archived screening outputs, not raw waveforms."""
import csv
from pathlib import Path
from statistics import mean
root = Path(__file__).resolve().parent.parent
D = {'P4':[.16,.33,.28,.38], 'P5':[.28,.50,.40,.43], 'P6':[.38,.61,.49,.53]}
sources = {'P4':('EXP06_averaging','250us_AVG128_ON'), 'P5':('EXP07_propagation','P5_ON'), 'P6':('EXP07_propagation','P6_ON')}
M = {}
for p,(folder,condition) in sources.items():
    with (root/folder/'analysis'/'screening.csv').open() as f:
        rows = [r for r in csv.DictReader(f) if r['condition']==condition]
    assert len(rows)==12
    assert all(r['hydrophone']=={'1':'H4','2':'H2','3':'H3','4':'H1'}[r['channel']] for r in rows)
    M[p] = [mean(float(r['uncorrected_onset_us']) for r in rows if r['hydrophone']==f'H{i}') for i in range(1,5)]
B = {p:[t-d/343*1e6 for t,d in zip(M[p],D[p])] for p in D}
fit = [mean([B['P4'][i],B['P5'][i]]) for i in range(4)]
raw_errors, corrected_errors = [], []
for i in range(1,4):
    expected = (D['P6'][i]-D['P6'][0])/343*1e6
    raw = M['P6'][i]-M['P6'][0]
    corrected = raw-(fit[i]-fit[0])
    raw_errors.append(abs(raw-expected))
    corrected_errors.append(abs(corrected-expected))
    print(f'H{i+1}-H1 expected={expected:.3f} raw={raw:.3f} corrected={corrected:.3f}')
print('Residuals:', B)
print('Empirical offsets:', fit)
print('MAE raw/corrected:', mean(raw_errors),mean(corrected_errors))

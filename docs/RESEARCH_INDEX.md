# Research evidence index

Simulation research is complete. These directories are the recorded outputs. Runners write only inside their own directory.

| Study | Code | Recorded outputs |
| --- | --- | --- |
| Geometry | [code](../simulations/geometry_study/) | [results](../results/simulation/geometry_study/) |
| Hydrophone count | [code](../simulations/hydrophone_count_study/) | [results](../results/simulation/hydrophone_count_study/) |
| Noise | [code](../simulations/noise_study/) | [results](../results/simulation/noise_study/) |
| Waveform | [code](../simulations/waveform_study/) | [results](../results/simulation/waveform_study/) |
| Geometry pair | [code](../simulations/geometry_pair/) | [results](../results/simulation/geometry_pair/) |
| H4 height | [code](../simulations/h4_height_study/) | [results](../results/simulation/h4_height_study/) |
| Joint geometry | [code](../simulations/joint_geometry_study/) | [results](../results/simulation/joint_geometry_study/) |
| Early TDOA demo | [scripts](../scripts/) | [results](../results/simulation/tdoa_demo/) |
| Virtual acquisition | [code](../simulations/scope_validation/) | [results](../results/virtual_validation/) |

Virtual acquisition used synthetic waveforms. It is not a scope capture.

## Canonical H4 tables

Duplicate final-summary CSV exports were removed in the earlier cleanup. The remaining copies are:

| Table | Canonical file |
| --- | --- |
| Change #1 height summary | [h4_height_change1_summary.csv](../results/simulation/h4_height_study/change_1_noise/summaries/h4_height_change1_summary.csv) |
| Change #2 height summary | [h4_height_change2_summary.csv](../results/simulation/h4_height_study/change_2_waveform/summaries/h4_height_change2_summary.csv) |
| Best height by direction | [best_height_by_direction.csv](../results/simulation/h4_height_study/directional_comparison/tables/best_height_by_direction.csv) |
| Directional performance | [directional_performance_by_height.csv](../results/simulation/h4_height_study/directional_comparison/tables/directional_performance_by_height.csv) |
| Overall height ranking | [overall_height_ranking.csv](../results/simulation/h4_height_study/height_comparison/tables/overall_height_ranking.csv) |
| Positive versus negative height | [positive_vs_negative_height.csv](../results/simulation/h4_height_study/height_comparison/tables/positive_vs_negative_height.csv) |

Pooled height plots that were byte-identical to the Change #1 and Change #2 plot folders were removed from `height_comparison/plots/`. The SNR-by-height plots in that folder are unique and were kept. The Change #2 `run_manifest.json` matched the study-level manifest and was removed; the study-level file remains at `results/simulation/h4_height_study/run_manifest.json`. The Change #1 manifest is a subset and was kept.

## Identical files kept on purpose

SHA-256 comparison found files that match across studies. They stay in each study directory so that directory remains a complete record. Summary tables are not identical, so the studies are not duplicate runs.

| SHA-256 prefix | Copies retained |
| --- | --- |
| `b97a869d868c` | Change #1 source positions in the noise study and in both geometry-pair arrays |
| `661604798920` | Change #1 trial table: noise study and geometry-pair tetrahedral |
| `b2cce029965f` | Change #2 trial table: waveform study and geometry-pair tetrahedral |
| `b8a2068a5b90` | Change #2 source positions in both geometry-pair arrays |

The matching plots for those tetrahedral reruns were also identical to the original noise-study and waveform-study figures. Geometry-pair summary CSVs differ from the original summaries, so both copies remain.

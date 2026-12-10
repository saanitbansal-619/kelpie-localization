# Project status — 2026-12-10

| Subsystem | Status |
|---|---|
| Localization and simulation | Implemented; see recorded studies and software audit |
| Geometry | 3+1 selected; nominal 250 mm triangle, 400 mm vertical separation |
| Mechanical frame | Assembly and acceptance checks reported complete by team; no independent verification in repository |
| Pinger firmware | R4 upload and serial commands reported successful; tracked AVR code is legacy |
| Pinger hardware | Bench waveform and acoustic validation pending |
| Receiving electronics | Physical integration pending |
| Acquisition | Software and virtual validation present; physical capture pending |
| Underwater localization | Not validated |

## Next actions

Commit actual V6 CAD and R4 source, measured sensor coordinates and assembly photos. Record oscilloscope frequency, amplitude, burst length and repetition interval; validate driver and receiving chain; capture synchronized channels and test localization. Keep simulated, bench and underwater evidence separate.

Historical simulation status: [snapshot](docs/history/PROJECT_STATUS_simulation_phase.md).

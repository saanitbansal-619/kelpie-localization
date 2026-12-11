# Historical Uno R3 pinger firmware

This directory keeps the ATmega328P sketch that was the tracked firmware before the Uno R4 Minima sketch became the active implementation. It targets Arduino Uno R3 or a classic Nano at 16 MHz, with Timer1 on D9 and the enable on D8.

`robosub_pinger/robosub_pinger.ino` and `pinger_logic.h` are the versions from that commit. The notes in `documentation/` describe that AVR design, including the 2026-11-01 host-verification report. That report's compile result is an `arduino:avr:uno` build. It is not an oscilloscope or acoustic measurement, and it is not the active R4 firmware.

Do not upload this sketch to an Uno R4 Minima. The active sketch is `hardware/pinger/firmware/robosub_pinger/`.

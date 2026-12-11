# Uno R4 Minima pinger firmware

Active bench controller for the RoboSub acoustic pinger. The sketch is `hardware/pinger/firmware/robosub_pinger/robosub_pinger.ino`. It is the Uno R4 source that was present in the working tree. The earlier Uno R3 Timer1 sketch is archived in `archive/firmware_uno_r3/`.

This page does not record an oscilloscope trace or an acoustic measurement.

## What has been reported

The project team reports that this sketch has been uploaded to an Arduino Uno R4 Minima and that the serial commands respond. This repository does not contain the serial log, a scope capture, or a hydrophone recording of that session.

## Pins

| Pin | Function | Idle and `STOP` |
| --- | --- | --- |
| D9 | Logic carrier, `tone()` | Driven low |
| D8 | Active-high driver enable | Driven low |
| GND | Logic reference | — |

D9 is a logic output. It does not power a transducer. From reset until `setup()` finishes, D8 and D9 are high-impedance. Firmware cannot hold them low during that window. Fit a hardware pull-down on D8 before connecting a driver, so a floating enable cannot turn an amplifier on. Resistor value, amplifier, supply, and transducer are not selected here.

`TEST_MODE` only changes boot text. `START` still drives D8 and D9. It does not mute the pins and it does not disable an amplifier.

The serial text prints the requested frequency and says to verify it on a scope. `tone()` on the R4 is not the 16 MHz Timer1 divider used by the archived R3 sketch. A requested frequency is not a measured frequency.

## Serial

115200 baud, newline or carriage return.

| Command | Effect |
| --- | --- |
| `HELP` | Command list |
| `STATUS` | Requested frequency, period, pulse, and whether a burst is running |
| `FREQ <Hz>` | 25000 to 40000, steps of 500. Applies on the next burst if one is already running |
| `PERIOD <ms>` | 500 to 2000 |
| `PULSE <ms>` | 1 to 100, and strictly shorter than the period |
| `START` | Begin the burst cycle. Pins stay low until this command |
| `STOP` | Drive D8 and D9 low, then print `OK` |
| `TEST` | Bench notes only. Does not start, stop, or mute D8 or D9 |

Boot defaults in `pinger_logic.h` are 30000 Hz, 1000 ms period, and 10 ms burst. The pinger does not transmit until `START`.

## Bench configuration

The configuration to command for the R4 bench check is:

| Setting | Command | Value |
| --- | --- | --- |
| Carrier | `FREQ 40000` | 40 kHz requested |
| Period | `PERIOD 1000` | 1000 ms |
| Burst | `PULSE 10` | 10 ms |

That is the documented bench command set. It is not a stored oscilloscope measurement of the pin waveform, and it is not an acoustic validation.

## Compile and upload

Board package: Arduino Renesas Uno core. FQBN: `arduino:renesas_uno:minima`. In the Arduino IDE, choose **Arduino UNO R4 Minima**. The sketch refuses any other board.

```powershell
arduino-cli core update-index
arduino-cli core install arduino:renesas_uno
arduino-cli compile --warnings all --fqbn arduino:renesas_uno:minima hardware/pinger/firmware/robosub_pinger
arduino-cli upload -p COM5 --fqbn arduino:renesas_uno:minima hardware/pinger/firmware/robosub_pinger
```

Replace `COM5` with the port from `arduino-cli board list`. Upload only when the bench plan is in front of the operator and the driver supply is off.

Host checks, which do not open a serial port and do not upload:

```powershell
powershell -ExecutionPolicy Bypass -File hardware\pinger\tests\run_host_verification.ps1
```

Those checks cover command parsing, limits, the burst scheduler, and the historical 16 MHz Timer1 arithmetic still stored in `pinger_logic.h`. The Timer1 table is not the R4 output. The script compiles the sketch when Arduino CLI can see the Renesas core. A passing host test is not a scope result.

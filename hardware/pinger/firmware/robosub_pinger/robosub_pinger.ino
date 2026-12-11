/* RoboSub UNO R4 Minima bench controller.
 * D9 carrier, D8 enable. External driver requires hardware pull-down.
 * Requested frequency is not a measured frequency.
 */
#if !defined(ARDUINO_UNOR4_MINIMA)
#error Select Arduino UNO R4 Minima.
#endif
#include <Arduino.h>
#include <string.h>

#include "pinger_logic.h"

#define TEST_MODE 0

static const uint32_t SERIAL_BAUD = 115200UL;
static const uint8_t LINE_MAX = 48;

static const uint8_t PIN_ENABLE = 8;   // D8 driver enable, idle LOW
static const uint8_t PIN_CARRIER = 9;  // D9 logic carrier, tone()

static PingerSettings g_settings;
static bool g_in_burst = false;
static uint16_t g_burst_freq_hz = PINGER_FREQ_DEFAULT_HZ;
static uint32_t g_cycle_start_us = 0;
static uint32_t g_burst_start_us = 0;

static char g_rx[LINE_MAX];
static uint8_t g_rx_len = 0;
static bool g_rx_overflow = false;
static char g_pending[LINE_MAX];
static bool g_pending_ready = false;
static bool g_pending_overflow = false;
static char g_stashed[LINE_MAX];
static bool g_stashed_ready = false;
static bool g_stashed_overflow = false;
static bool g_in_handler = false;

static uint32_t periodUs() {
  return (uint32_t)g_settings.period_ms * 1000UL;
}

static uint32_t pulseUs() {
  return (uint32_t)g_settings.pulse_ms * 1000UL;
}

static void printHz(uint16_t freq_hz) {
  Serial.print(freq_hz);
  Serial.print(F(" Hz (requested; verify on scope)"));
}

static void outputIdle() {
  digitalWrite(PIN_ENABLE, LOW);
  noTone(PIN_CARRIER);
  pinMode(PIN_CARRIER, OUTPUT);
  digitalWrite(PIN_CARRIER, LOW);
  g_in_burst = false;
}

static void burstBegin() {
  g_burst_freq_hz = g_settings.freq_hz;
  tone(PIN_CARRIER, g_burst_freq_hz, g_settings.pulse_ms);
  g_burst_start_us = micros();
  digitalWrite(PIN_ENABLE, HIGH);
  g_in_burst = true;
}

static void servicePinger() {
  if (!g_settings.running) {
    return;
  }

  PingerScheduleAction action = pingerSchedule(true, g_in_burst, micros(), g_burst_start_us,
                                               g_cycle_start_us, pulseUs(), periodUs());
  if (action == PINGER_SCHED_END_BURST) {
    outputIdle();
  } else if (action == PINGER_SCHED_BEGIN_BURST) {
    burstBegin();
    g_cycle_start_us = g_burst_start_us;
  }
}

// Called between serial lines so a burst can end during a multi-line reply.
// One Serial.println can still stretch the burst by that line's TX time
// (a few milliseconds at 115200). STOP itself is applied in outputIdle()
// before its own "OK" text is printed, but only after the line is parsed.
static void absorbSerial();

static void replyLine(const __FlashStringHelper *message) {
  servicePinger();
  Serial.println(message);
  servicePinger();
  // Pick up a STOP that arrived while this line was shifting out.
  absorbSerial();
}

static void printHelp() {
  replyLine(F("Commands:"));
  replyLine(F("  HELP"));
  replyLine(F("  STATUS"));
  replyLine(F("  FREQ <Hz>     25000 to 40000, steps of 500"));
  replyLine(F("  PERIOD <ms>   500 to 2000"));
  replyLine(F("  PULSE <ms>    1 to 100, must be < PERIOD"));
  replyLine(F("  START"));
  replyLine(F("  STOP"));
  replyLine(F("  TEST          bench notes only; does not mute D8 or D9"));
  replyLine(F("D9 is a logic square wave; use current limiting for passive piezo bench tests."));
}

static void printTestNotes() {
  replyLine(F("TEST does not start, stop, or mute the carrier."));
  replyLine(F("START drives D9 and D8 whether TEST_MODE is 0 or 1."));
  replyLine(F("TEST_MODE does not disable an external amplifier."));
  replyLine(F("From reset until setup(), D8 and D9 are high-Z."));
  replyLine(F("Fit a pull-down on D8 so a driver stays disabled in that window."));
  servicePinger();
  Serial.print(F("Requested "));
  Serial.print(g_settings.freq_hz);
  Serial.print(F(" Hz, timer requested "));
  printHz(g_settings.freq_hz);
  Serial.println();
  servicePinger();
  absorbSerial();
  replyLine(F("A 50% logic square wave has odd harmonics. Acoustic output is TBD."));
#if TEST_MODE
  replyLine(F("TEST_MODE compile flag is 1 (warning only)."));
#else
  replyLine(F("TEST_MODE compile flag is 0 (warning only when set to 1)."));
#endif
}

static void printStatus() {
  servicePinger();
  Serial.print(F("STATE "));
  Serial.println(g_settings.running ? F("running") : F("stopped"));
  servicePinger();
  absorbSerial();
  Serial.print(F("BURST "));
  Serial.println(g_in_burst ? F("on") : F("off"));
  servicePinger();
  absorbSerial();
  Serial.print(F("FREQ requested "));
  Serial.print(g_settings.freq_hz);
  Serial.print(F(" Hz, target "));
  printHz(g_settings.freq_hz);
  Serial.println();
  servicePinger();
  absorbSerial();
  if (g_in_burst) {
    Serial.print(F("FREQ generating "));
    Serial.print(g_burst_freq_hz);
    Serial.print(F(" Hz, target "));
    printHz(g_burst_freq_hz);
    Serial.println();
    servicePinger();
    absorbSerial();
  }
  Serial.print(F("PERIOD "));
  Serial.print(g_settings.period_ms);
  Serial.println(F(" ms"));
  servicePinger();
  absorbSerial();
  Serial.print(F("PULSE "));
  Serial.print(g_settings.pulse_ms);
  Serial.println(F(" ms"));
  servicePinger();
  absorbSerial();
  replyLine(F("PINS D9 carrier tone(), D8 enable, idle level LOW"));
  replyLine(F("NOTE D9 is logic output; current-limited passive piezo bench test only."));
  replyLine(F("NOTE STOP latency is the time until this command is parsed, then pins go LOW before OK is printed."));
}

static void reportNumberError(PingerNumberStatus status, const __FlashStringHelper *example) {
  if (status == PINGER_NUM_SIGN) {
    replyLine(F("ERR sign is not allowed"));
    return;
  }
  if (status == PINGER_NUM_OVERFLOW) {
    replyLine(F("ERR number does not fit in 0..65535"));
    return;
  }
  if (status == PINGER_NUM_EMPTY || status == PINGER_NUM_MALFORMED) {
    replyLine(example);
  }
}

static void executeStop() {
  pingerStop(&g_settings);
  outputIdle();
  // Pins are already LOW. The following print does not gate the pin update.
  Serial.println(F("OK STOP pins LOW"));
  servicePinger();
}

static bool pendingIsStop(const char *line) {
  char copy[LINE_MAX];
  strncpy(copy, line, LINE_MAX - 1);
  copy[LINE_MAX - 1] = '\0';
  PingerLine parsed = pingerParseLine(copy);
  return parsed.command == PINGER_CMD_STOP && !parsed.extra;
}

static void handleLine(char *line) {
  servicePinger();
  PingerLine parsed = pingerParseLine(line);
  if (parsed.command == PINGER_CMD_EMPTY) {
    return;
  }
  if (parsed.command == PINGER_CMD_UNKNOWN) {
    replyLine(F("ERR unknown command; send HELP"));
    return;
  }
  if (parsed.extra) {
    replyLine(F("ERR unexpected argument"));
    return;
  }

  if (parsed.command == PINGER_CMD_HELP) {
    printHelp();
    return;
  }
  if (parsed.command == PINGER_CMD_STATUS) {
    printStatus();
    return;
  }
  if (parsed.command == PINGER_CMD_TEST) {
    printTestNotes();
    return;
  }
  if (parsed.command == PINGER_CMD_START) {
    if (pingerStart(&g_settings) == PINGER_APPLY_ALREADY_RUNNING) {
      replyLine(F("ERR already running; send STOP first"));
      return;
    }
    burstBegin();
    g_cycle_start_us = g_burst_start_us;
    servicePinger();
    Serial.print(F("OK START target "));
    printHz(g_burst_freq_hz);
    Serial.println();
    servicePinger();
    absorbSerial();
    return;
  }
  if (parsed.command == PINGER_CMD_STOP) {
    executeStop();
    return;
  }

  if (parsed.number != PINGER_NUM_OK) {
    if (parsed.command == PINGER_CMD_FREQ) {
      reportNumberError(parsed.number, F("ERR FREQ <Hz>, example FREQ 30000"));
    } else if (parsed.command == PINGER_CMD_PERIOD) {
      reportNumberError(parsed.number, F("ERR PERIOD <ms>, example PERIOD 1000"));
    } else {
      reportNumberError(parsed.number, F("ERR PULSE <ms>, example PULSE 10"));
    }
    return;
  }

  if (parsed.command == PINGER_CMD_FREQ) {
    if (pingerSetFreq(&g_settings, parsed.value) != PINGER_APPLY_OK) {
      replyLine(F("ERR frequency must be 25000 to 40000 Hz in 500 Hz steps"));
      return;
    }
    servicePinger();
    Serial.print(F("OK FREQ target "));
    printHz(g_settings.freq_hz);
    if (g_in_burst && g_burst_freq_hz != g_settings.freq_hz) {
      Serial.print(F("; applies on next burst"));
    }
    Serial.println();
    servicePinger();
    absorbSerial();
    return;
  }
  if (parsed.command == PINGER_CMD_PERIOD) {
    PingerApplyStatus status = pingerSetPeriod(&g_settings, parsed.value);
    if (status == PINGER_APPLY_NOT_SHORTER) {
      replyLine(F("ERR period must be greater than the current pulse width"));
      return;
    }
    if (status != PINGER_APPLY_OK) {
      replyLine(F("ERR period must be 500 to 2000 ms"));
      return;
    }
    servicePinger();
    Serial.print(F("OK PERIOD "));
    Serial.print(g_settings.period_ms);
    Serial.println(F(" ms"));
    servicePinger();
    absorbSerial();
    return;
  }
  if (parsed.command == PINGER_CMD_PULSE) {
    PingerApplyStatus status = pingerSetPulse(&g_settings, parsed.value);
    if (status == PINGER_APPLY_NOT_SHORTER) {
      replyLine(F("ERR pulse must be shorter than the repetition period"));
      return;
    }
    if (status != PINGER_APPLY_OK) {
      replyLine(F("ERR pulse must be 1 to 100 ms"));
      return;
    }
    servicePinger();
    Serial.print(F("OK PULSE "));
    Serial.print(g_settings.pulse_ms);
    Serial.println(F(" ms"));
    servicePinger();
    absorbSerial();
  }
}

static bool enqueueRx(bool overflow) {
  char *dest = nullptr;
  bool *ready = nullptr;
  bool *overflow_flag = nullptr;
  if (!g_pending_ready) {
    dest = g_pending;
    ready = &g_pending_ready;
    overflow_flag = &g_pending_overflow;
  } else if (!g_stashed_ready) {
    dest = g_stashed;
    ready = &g_stashed_ready;
    overflow_flag = &g_stashed_overflow;
  } else {
    return false;
  }
  *overflow_flag = overflow;
  if (!overflow) {
    memcpy(dest, g_rx, g_rx_len);
    dest[g_rx_len] = '\0';
  }
  *ready = true;
  return true;
}

static void promoteStash() {
  if (g_pending_ready || !g_stashed_ready) {
    return;
  }
  memcpy(g_pending, g_stashed, LINE_MAX);
  g_pending_overflow = g_stashed_overflow;
  g_pending_ready = true;
  g_stashed_ready = false;
}

static void absorbSerial() {
  // Keep reading while a reply is printing. STOP is applied immediately.
  // One other command can sit in g_pending and one in g_stashed; further
  // bytes stay in the UART until a slot frees.
  while (Serial.available() > 0 && !(g_pending_ready && g_stashed_ready)) {
    int raw = Serial.read();
    if (raw < 0) {
      return;
    }
    char ch = (char)raw;
    if (ch == '\r' || ch == '\n') {
      servicePinger();
      if (g_rx_overflow) {
        enqueueRx(true);
      } else if (g_rx_len > 0) {
        g_rx[g_rx_len] = '\0';
        if (g_in_handler && pendingIsStop(g_rx)) {
          executeStop();
        } else {
          enqueueRx(false);
        }
      }
      g_rx_len = 0;
      g_rx_overflow = false;
      continue;
    }
    if (g_rx_overflow) {
      continue;
    }
    if (g_rx_len + 1 >= LINE_MAX) {
      g_rx_overflow = true;
      g_rx_len = 0;
      continue;
    }
    g_rx[g_rx_len++] = ch;
  }
}

void setup() {
  pingerSettingsDefault(&g_settings);
  // Direction and idle level before Serial.begin, which can block on some hosts.
  // This does not cover the reset/bootloader window. D8 needs a hardware pull-down.
  pinMode(PIN_ENABLE, OUTPUT);
  pinMode(PIN_CARRIER, OUTPUT);
  outputIdle();

  Serial.begin(SERIAL_BAUD);
#if TEST_MODE
  Serial.println(F("TEST_MODE 1 is a warning only. START still drives D8 and D9. It does not disable an amplifier."));
#endif
  Serial.println(F("RoboSub pinger idle. Pins LOW until START. Send HELP."));
  Serial.print(F("Defaults: "));
  Serial.print(g_settings.freq_hz);
  Serial.print(F(" Hz requested, target "));
  printHz(g_settings.freq_hz);
  Serial.print(F(", period "));
  Serial.print(g_settings.period_ms);
  Serial.print(F(" ms, pulse "));
  Serial.print(g_settings.pulse_ms);
  Serial.println(F(" ms"));
}

void loop() {
  servicePinger();
  promoteStash();
  absorbSerial();
  if (!g_pending_ready) {
    return;
  }
  char active_line[LINE_MAX];
  memcpy(active_line, g_pending, LINE_MAX);
  g_pending_ready = false;
  if (g_pending_overflow) {
    g_pending_overflow = false;
    replyLine(F("ERR line too long"));
    return;
  }
  g_in_handler = true;
  handleLine(active_line);
  g_in_handler = false;
}

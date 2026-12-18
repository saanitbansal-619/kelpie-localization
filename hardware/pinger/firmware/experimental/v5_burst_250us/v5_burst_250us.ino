#include <pwm.h>

PwmOut pinger(D9);

const unsigned long BURST_US = 250;
const unsigned long PERIOD_US = 100000;
void setup() {
  pinger.begin(40000.0f, 0.0f);
  delay(2000);
}

void loop() {
  pinger.pulse_perc(50.0f);
  delayMicroseconds(BURST_US);

  pinger.pulse_perc(0.0f);
  delay((PERIOD_US - BURST_US) / 1000);
}
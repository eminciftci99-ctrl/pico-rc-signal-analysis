import time
from machine import ADC, Pin

# Pins
input_pin = Pin(16, Pin.OUT)  # u(t)
adc = ADC(26)  # y(t) - voltage across capacitor

# Discharge capacitor first
input_pin.value(0)
print("Discharging...")
time.sleep(2)

# Step input: 0 -> 3.3V
print("t_s, u_V, y_V")
t_start = time.ticks_ms()
input_pin.value(1)

samples = 100
dt_ms = 10

for _ in range(samples):
  t_s = time.ticks_diff(time.ticks_ms(), t_start) / 1000.0
  v_out = adc.read_u16() * (3.3 / 65535)

  print(f"{t_s:.3f}, 3.30, {v_out:.3f}")
  time.sleep_ms(dt_ms)

input_pin.value(0)
print("Done.")
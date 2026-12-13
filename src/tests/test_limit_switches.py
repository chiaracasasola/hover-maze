# =====================================================
# HOVER MAZE – Test: limit switches (on the main ESP32)
#
# Limit switches (NC) with C to the pin and NC to GND.
# Expected: not pressed = 0, pressed = 1
# =====================================================

from machine import Pin
from time import sleep_ms

finish = Pin("D8", Pin.IN, Pin.PULL_UP)    # finish, at the top of the box
start = Pin("A1", Pin.IN, Pin.PULL_UP)   # start, at the bottom on the base (Grove port, yellow = A1)

while True:
    print("Finish:", finish.value(), " Start:", start.value())
    sleep_ms(200)

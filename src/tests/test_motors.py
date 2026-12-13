# =====================================================
# HOVER MAZE – Test: motors (on the main ESP32)
#
# Turns first the left (0x30), then the right
# motor (0x31) one revolution each.
# The motor power supply must be plugged in!
# =====================================================

from modulino import ModulinoMotors
from time import sleep

for address in (0x30, 0x31):
    m = ModulinoMotors(address=address, steps_per_revolution=200)
    m.stepper_mode_enabled = True
    print("Motor", hex(address), "turning")
    m.move_stepper_rpm(200, 20)   # 200 steps = 1 revolution
    sleep(4)
    m.release()

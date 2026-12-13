# =====================================================
# HOVER MAZE – Give a Modulino Motors a new I2C address
#
# Connect only ONE Modulino Motors to the ESP32!
# So that both Modulinos can share the same ESP32,
# each one needs its own address:
#   left motor:  0x1 -> 0x30
#   right motor: 0x2 -> 0x31
# You can find the old address with a scan over all
# addresses (1 to 127), e.g. with test_i2c_scan.py.
# =====================================================

from modulino import ModulinoMotors
from time import sleep

OLD_ADDRESS = 0x1    # old address
NEW_ADDRESS = 0x30   # new address, not 0x64 (reserved)

m = ModulinoMotors(address=OLD_ADDRESS, steps_per_revolution=200)
m.change_address(NEW_ADDRESS)
sleep(1)
print("New:", [hex(a) for a in m.i2c_bus.scan()])

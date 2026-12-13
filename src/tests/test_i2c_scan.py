# =====================================================
# HOVER MAZE – Test: I2C scan (on the main ESP32)
#
# Lists all devices on the Qwiic bus.
# Expected with both motor Modulinos: ['0x30', '0x31']
# =====================================================

from machine import SoftI2C, Pin

bus = SoftI2C(scl=Pin("A5"), sda=Pin("A4"))
print([hex(a) for a in bus.scan()])

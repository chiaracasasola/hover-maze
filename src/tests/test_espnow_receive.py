# =====================================================
# HOVER MAZE – Test: ESP-NOW reception (on the main ESP32)
#
# Shows all messages from the handboxes with their
# MAC address. This shows whether both handboxes
# are sending and which address is left / right.
# =====================================================

from micropython_utilities import ESPNowManager

esp = ESPNowManager()
print("My MAC:", esp.start())

while True:
    host, msg = esp.get_message()
    if msg:
        print(msg, "from", host)

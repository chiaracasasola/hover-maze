# =====================================================
# HOVER MAZE – Handbox (same code for left and right)
# Physical Computing / OST
#
# Task:
#   Measures with the distance sensor how high the hand is
#   above the handbox and sends a command via ESP-NOW
#   to the main ESP32 in the E-box:
#     "up", "down", "hold" or "stop".
#   The main ESP32 uses the MAC address of this box to tell
#   whether it controls the left or the right side of the beam.
#
# Hardware:
#   - Arduino Nano ESP32
#   - Modulino Distance (via Qwiic)
#   - Powered by a power bank (USB-C)
#
# Logic (hand distance in cm):
#   below 5 or above 35  -> stop  (no hand detected)
#   18 to 22             -> hold  (beam stays where it is)
#   above 22             -> up
#   below 18             -> down
# =====================================================

from micropython_utilities import ESPNowManager
from modulino import ModulinoDistance
from time import sleep_ms


# -----------------------------------------------------
# Settings
# -----------------------------------------------------

PEER = "ec da 3b 60 09 74"   # MAC address of the main ESP32

MIN_THRESHOLD = 5      # cm, below: stop
MAX_THRESHOLD = 35     # cm, above: stop
CENTER = 20            # cm, centre
DEAD_ZONE = 2          # cm, +/- around the centre: no movement

INTERVAL = 100        # ms between two readings / messages


# -----------------------------------------------------
# Start: prepare wireless and sensor
# -----------------------------------------------------

esp_manager = ESPNowManager()
my_mac = esp_manager.start()
print(f"My MAC address: {my_mac}")

distance_sensor = ModulinoDistance()


# -----------------------------------------------------
# Turn the distance into a command
# -----------------------------------------------------

def command_from_distance(distance):
    if distance is None or distance < MIN_THRESHOLD or distance > MAX_THRESHOLD:
        return "stop"
    if abs(distance - CENTER) <= DEAD_ZONE:
        return "hold"
    if distance > CENTER:
        return "up"
    return "down"


# -----------------------------------------------------
# Main loop
# -----------------------------------------------------
# The box sends continuously (every 100 ms). If the main ESP32
# receives nothing for more than 500 ms, it stops this side, so
# the beam stays put if, for example, the power bank runs out.

while True:
    distance = distance_sensor.distance
    state = command_from_distance(distance)

    esp_manager.send_message(PEER, state)

    print(f"Distance: {distance} cm -> {state}")
    sleep_ms(INTERVAL)

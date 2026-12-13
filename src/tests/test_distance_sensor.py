# =====================================================
# HOVER MAZE – Test: distance sensor (on a handbox)
#
# Measures the hand and only shows the command,
# without sending it.
# =====================================================

from modulino import ModulinoDistance
from time import sleep_ms

distance_sensor = ModulinoDistance()

# Thresholds in cm
MIN_THRESHOLD = 5      # below: stop
MAX_THRESHOLD = 35     # above: stop
CENTER = 20            # centre
DEAD_ZONE = 2          # +/- 2 cm around the centre: no movement

while True:
    distance = distance_sensor.distance  # distance in cm

    if distance is None or distance < MIN_THRESHOLD or distance > MAX_THRESHOLD:
        state = "stop"
    elif abs(distance - CENTER) <= DEAD_ZONE:
        state = "hold"
    elif distance > CENTER:
        state = "up"
    else:
        state = "down"

    print(f"Distance: {distance} cm -> {state}")
    sleep_ms(100)

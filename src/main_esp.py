# =====================================================
# HOVER MAZE – Main ESP32 (E-box)
# Physical Computing / OST
#
# Task:
#   Receives the commands of the two handboxes via ESP-NOW
#   ("up", "down", "hold", "stop") and uses them to drive
#   the left and right motor of the beam.
#   It also reads the two limit switches (start / finish) and
#   controls the 10 LED rings behind the holes.
#
# Hardware:
#   - Arduino Nano ESP32 on the Connector Carrier
#   - 2 x Modulino Motors (Qwiic chain, addresses 0x30 / 0x31)
#   - 2 x NEMA 14 stepper motor with spool
#   - Limit switch finish (top) on D8, start (bottom) on A1
#   - 10 LED rings with 16 LEDs each on D5
#
# Game states:
#   returning -> both motors move down until the start switch
#                is pressed (at most 20 seconds)
#   playing   -> the handboxes control left and right
#   won       -> finish pressed: motors stop, LEDs flash green
#   after 3 seconds the game goes back to "returning"
# =====================================================

from micropython_utilities import ESPNowManager
from modulino import ModulinoMotors
from machine import Pin
from time import ticks_ms, ticks_diff, sleep_ms
import neopixel
import random


# -----------------------------------------------------
# Wireless: start ESP-NOW
# -----------------------------------------------------

esp_manager = ESPNowManager()
my_mac = esp_manager.start()
print(f"My MAC address: {my_mac}")

# The MAC address tells us which handbox is sending
MAC_LEFT = "3c 84 27 c5 9d 6c"    # left handbox
MAC_RIGHT = "ec da 3b 60 a5 7c"   # right handbox


# -----------------------------------------------------
# Motors
# -----------------------------------------------------

# Both Modulinos are connected to the same ESP32,
# so each one needs its own I2C address
motor_left = ModulinoMotors(address=0x30, steps_per_revolution=200)
motor_right = ModulinoMotors(address=0x31, steps_per_revolution=200)
motor_left.stepper_mode_enabled = True
motor_right.stepper_mode_enabled = True

STEPS = 30000    # so many that the motor practically never stops on its own
SPEED_RPM = 20          # revolutions per minute
TIMEOUT = 500     # ms without a message, then we stop
WIN_PAUSE = 3000        # ms of green flashing after the finish
RETURN_MAX = 20000 # ms: the game starts after this time at the latest, even without the start switch

# 1 or -1, in case a motor turns the wrong way
# The left motor is mounted mirrored, therefore -1:
# this way "up" moves the beam up on both sides
DIRECTION_LEFT = -1
DIRECTION_RIGHT = 1


# -----------------------------------------------------
# Limit switches
# -----------------------------------------------------

# Limit switches (NC): 0 = free, 1 = pressed or cable disconnected
# -> if a cable comes loose, the switch counts as pressed
#    and the motor stops safely
switch_finish = Pin("D8", Pin.IN, Pin.PULL_UP)    # at the top of the box
switch_start = Pin("A1", Pin.IN, Pin.PULL_UP)   # at the bottom, on the base


# -----------------------------------------------------
# LED rings
# -----------------------------------------------------

led_pin = Pin("D5", Pin.OUT)

LED_PER_RING = 16
RING_COUNT = 10
LED_COUNT = RING_COUNT * LED_PER_RING  # 160 LEDs

pixels = neopixel.NeoPixel(led_pin, LED_COUNT)

MAX_BRIGHTNESS = 0.25  # 25 % maximum brightness

# Soft colours for the random animation during the game
# (mixed with some white, but still clearly visible)
COLORS = [
    (16, 4, 8),    # pink
    (16, 7, 3),    # peach
    (16, 13, 3),   # vanilla
    (7, 16, 3),    # light green
    (3, 16, 10),   # mint
    (3, 14, 16),   # turquoise
    (3, 9, 16),    # light blue
    (8, 5, 16),    # lavender
    (12, 4, 16),   # lilac
]

# Colours for the game states
GREEN = (10, 64, 20)   # won (soft green)
WHITE = (8, 8, 8)      # back to the start


class Animation:
    # A ring fills up LED by LED with a random colour
    # and then takes a short random break

    def __init__(self, ring_number):
        # Position of the first LED of the ring
        self.offset = ring_number * LED_PER_RING
        self.new_animation()

    def new_animation(self):
        # Random colour, starting LED and speed
        self.color = random.choice(COLORS)
        self.start = random.randint(0, 15)
        self.brightness = 1
        self.progress = 0
        self.speed = random.randint(10, 50)
        self.last_update = ticks_ms()
        self.wait_until = 0
        self.running = True

    def update(self, now):
        # Is the ring currently taking a break?
        if not self.running:
            if ticks_diff(now, self.wait_until) >= 0:
                self.new_animation()
            else:
                return

        # Is it time for the next LED?
        if ticks_diff(now, self.last_update) < self.speed:
            return
        self.last_update = now

        # Set the next LED of the ring, each one a bit brighter
        led_index = self.offset + (self.start + self.progress) % LED_PER_RING
        pixels[led_index] = (
            int(self.color[0] * self.brightness * MAX_BRIGHTNESS),
            int(self.color[1] * self.brightness * MAX_BRIGHTNESS),
            int(self.color[2] * self.brightness * MAX_BRIGHTNESS)
        )

        self.brightness += 1
        self.progress += 1

        # Are all 16 LEDs filled? Then take a short break
        if self.progress >= LED_PER_RING:
            self.running = False
            self.wait_until = ticks_ms() + random.randint(50, 1000)


# One animation for each of the 10 rings
animations = []
for ring in range(RING_COUNT):
    animations.append(Animation(ring))


def flash(color):
    # All rings flash: 250 ms on, 250 ms off
    if (ticks_ms() // 250) % 2 == 0:
        pixels.fill(color)
    else:
        pixels.fill((0, 0, 0))


# -----------------------------------------------------
# Motor control
# -----------------------------------------------------

def drive(side, motor, direction, state, last_state):
    # Limit switches have priority:
    # reached the top    -> no further up
    # reached the bottom -> no further down
    if state == "up" and switch_finish.value() == 1:
        state = "stop"
    if state == "down" and switch_start.value() == 1:
        state = "stop"

    # Only react when something has changed
    if state != last_state:
        if state == "up":
            motor.move_stepper_rpm(-STEPS * direction, SPEED_RPM)
        elif state == "down":
            motor.move_stepper_rpm(STEPS * direction, SPEED_RPM)
        else:
            motor.release()   # "stop" or "hold"
        print(side, state)

    # Return the new state so that we remember it
    return state


# -----------------------------------------------------
# Initial values
# -----------------------------------------------------

game_state = "returning"          # after power-on, first move down
state_since = ticks_ms()    # since when the current game state applies

requested_left = "stop"    # what the left handbox wants
requested_right = "stop"   # what the right handbox wants
state_left = "stop"       # what the left motor is doing
state_right = "stop"      # what the right motor is doing

last_msg_left = ticks_ms()   # when the last message arrived
last_msg_right = ticks_ms()


# -----------------------------------------------------
# Main loop
# -----------------------------------------------------

while True:
    now = ticks_ms()

    # 1. Read the handbox messages (at most 4 per loop)
    for _ in range(4):
        host, message = esp_manager.get_message()
        if not message:
            break
        # Always compare address and command as clean text
        sender = str(host).lower().strip()
        command = str(message).strip()

        if sender == MAC_LEFT:
            requested_left = command
            last_msg_left = now
        elif sender == MAC_RIGHT:
            requested_right = command
            last_msg_right = now
        else:
            print("Unknown sender:", sender)

    # Connection lost (e.g. power bank off) -> stop
    if ticks_diff(now, last_msg_left) > TIMEOUT:
        requested_left = "stop"
    if ticks_diff(now, last_msg_right) > TIMEOUT:
        requested_right = "stop"

    # 2. Game states
    if game_state == "returning":
        # Both motors down until the start switch is pressed
        state_left = drive("left", motor_left, DIRECTION_LEFT, "down", state_left)
        state_right = drive("right", motor_right, DIRECTION_RIGHT, "down", state_right)
        pixels.fill(WHITE)

        # Start pressed or moved for too long -> game starts
        if switch_start.value() == 1 or ticks_diff(now, state_since) > RETURN_MAX:
            game_state = "playing"
            print("Game starts")

    elif game_state == "playing":
        # The handboxes control the motors
        state_left = drive("left", motor_left, DIRECTION_LEFT, requested_left, state_left)
        state_right = drive("right", motor_right, DIRECTION_RIGHT, requested_right, state_right)

        # Colourful animation in all rings
        for animation in animations:
            animation.update(now)

        # Reached the top -> won
        if switch_finish.value() == 1:
            game_state = "won"
            state_since = now
            print("Won!")

    else:
        # won: stand still and flash green
        state_left = drive("left", motor_left, DIRECTION_LEFT, "stop", state_left)
        state_right = drive("right", motor_right, DIRECTION_RIGHT, "stop", state_right)
        flash(GREEN)

        # After the break, return to the start
        if ticks_diff(now, state_since) > WIN_PAUSE:
            game_state = "returning"
            state_since = now
            print("Back to the start")

    # 3. Show the LEDs
    pixels.write()
    sleep_ms(10)
![Hover Maze banner](docs/images/banner.png)

# Hover Maze

Hover Maze is a physical game of skill for two players that challenges concentration, dexterity and teamwork. Players guide a marble up a vertical maze by moving their hands above two distance sensors, without touching the controls or the moving beam. It can also be played alone. Check the live demo [here](https://github.com/user-attachments/assets/683c74cb-4d15-4322-aa29-38f8fc70c574).

The game was developed as part of the Physical Computing module at OST.

**Course:** Physical Computing, OST – HS 2026

**Team:** [Chiara Casasola](https://github.com/chiaracasasola), [Emanuele Blasi](https://github.com/BLEM-Git) and [Jeannine Zürcher](https://github.com/jeannine-zuercher)

---

## Table of Contents

1. [Concept](#concept)
2. [How to Play](#how-to-play)
3. [Key Interactions](#key-interactions)
4. [Requirements](#requirements)
5. [How to Build](#how-to-build)
6. [Code Overview](#code-overview)
7. [Credits & License](#credits--license)
8. [Feedback and Questions](#feedback-and-questions)

---

## Concept

**Brief:** Hover Maze challenges one or two players to guide a marble from the bottom of a vertical maze to the finish at the top. Each player controls one end of a movable beam by hovering a hand above a distance sensor. Together, they must raise and tilt the beam so that the marble rolls past the holes.

**Idea:** We wanted to create an interactive physical game that combines dexterity, concentration and cooperation. Instead of controlling a character on a screen, players influence a real object through their hand movements. Two independently controlled stepper motors wind and unwind the strings attached to the beam, changing its height and angle. Gravity moves the marble along the beam, so every movement becomes a physical challenge.

**Inspiration:** The project was inspired by the Swiss television show *Game of Switzerland*, which features physical challenges and interactive games.

**Target audience & context:** Hover Maze is designed for teenagers and adults looking for a fun and challenging activity at parties and social gatherings. Although it is designed for two players, one player can also operate both handboxes.

**Motivation:** We wanted to explore how physical gestures can be translated into digital commands and mechanical movement. Our goal was a game that is easy to understand but difficult to master, while experimenting with sensors, wireless communication, motors and light animations.

**Goal of the player:** Guide the marble to the finish without letting it fall through one of the ten holes. Players need to coordinate the height of both sides of the beam and anticipate how its inclination affects the marble.

![Storyboard](docs/images/storyboard.jpg)

---

## How to Play

1. **Power on:** Plug in the 5 V power supply of the main box and switch on the power banks in the two handboxes. The beam first moves down to its starting position. The LED rings light up white during this reset.
2. **Get ready:** As soon as the beam presses the lower limit switch, the colourful LED animations start. Take a marble from the collection tray and place it on the beam.
3. **Control the beam:** Each player holds a hand above one handbox. Raise your hand above the neutral zone to lift your side of the beam, or lower it below the neutral zone to lower that side. Hold your hand about 20 cm above the sensor to stop that side.
4. **Navigate the maze:** Coordinate your movements to tilt and raise the beam and guide the marble past the holes towards the top. Do not touch the moving beam.
5. **Win:** When the beam reaches the upper limit switch, both motors stop and all rings flash green for three seconds. The beam then automatically returns to the starting position.
6. **Lose:** If the marble falls into a hole, it rolls out of the maze into the collection tray. Lower the beam back to the start with your hands, take the marble and try again.

> A single player can control both handboxes. There is no separate mode.

---

## Key Interactions

| # | User action | Component | System response |
|---|---|---|---|
| 1 | Power on the game | Power supply, motors and LED rings | Beam moves down to the start, LEDs light up white |
| 2 | Beam reaches the lower limit switch (or 20 s have passed) | Limit switch | Motors stop, colourful LED animations start |
| 3 | Place the marble from the collection tray onto the beam | Manually | – |
| 4 | Hover more than 22 cm and up to 35 cm above a handbox | Modulino Distance | The corresponding side moves up |
| 5 | Hover between 5 cm and 18 cm | Modulino Distance | The corresponding side moves down |
| 6 | Hover between 18 and 22 cm | Modulino Distance | The corresponding motor stops |
| 7 | Move the hand outside 5–35 cm or no reading | Modulino Distance | The corresponding motor stops |
| 8 | Handbox connection is lost for more than 500 ms | ESP-NOW | The corresponding motor stops |
| 9 | Beam reaches the upper limit switch | Limit switch | Motors stop, LEDs flash green, beam returns after 3 s |
| 10 | Marble falls into a hole | Ramp and collection tray | Marble rolls out into the tray, players lower the beam manually |

**Design decisions:** We chose contactless distance sensors instead of direct mechanical controls to make the game more challenging. Without the tactile feedback of a string or joystick, players must rely on visual feedback and fine motor control. The neutral zone makes it easier to stop each side, while the two independent controls encourage communication. The lights both distract during the game and give clear feedback when the round is won.

| Hovering | Beam movement | LED animation |
|---------|----------|----------|
| ![hovering](docs/media/hovering.gif) | ![beam movement](docs/media/beam-movement.gif) | ![LED animation](docs/media/led-animation.gif) |

---

## Requirements

### Hardware

| Qty | Component | Notes / Link |
|---|---|---|
| 3 | Arduino Nano ESP32 | One in the main box, one per handbox; [Arduino](https://docs.arduino.cc/hardware/nano-esp32/) |
| 1 | Arduino Nano Connector Carrier | For the main ESP32 (Qwiic, Grove and pin headers) |
| 2 | Modulino Distance | One per handbox |
| 2 | Modulino Motors | Qwiic chain; I²C addresses `0x30` and `0x31` |
| 2 | Joy-it NEMA 14-02 stepper motor | [Galaxus](https://www.galaxus.ch/de/s1/product/joy-it-nema-14-02-diverse-motor-robotik-modul-13178311) |
| 2 | Purecrea 6-pin PH2.0 to 4-pin Dupont stepper cable, 1 m | [Galaxus](https://www.galaxus.ch/de/s1/product/purecrea-6p-ph20-auf-4p-dupont254-schrittmotor-kabel-1m-nema17-3d-zubehoer-32958409) |
| 2 | Limit switch (normally closed) | Top (finish) and bottom (start); [ordered model](https://de.aliexpress.com/item/1005007364506965.html) |
| 10 | LED pixel rings, 16 LEDs each | [Ordered rings](https://de.aliexpress.com/item/1005003779540014.html) |
| 1 | 5 V power supply | Powers the motors and LEDs |
| 1 | DC barrel coupling, 5.5 × 2.1 mm | [BerryBase](https://www.berrybase.ch/en/dc-coupling-for-barrel-connector-5.5x2.1mm-screw-mounting-terminal-block-2-pin) |
| 2 | USB-C power bank, at least 1 A | One per handbox |
| 2 | Plywood sheets, 1220 × 610 × 4 mm | See [Laser-cut parts](#laser-cut-parts) |
| 2 | 3D-printed motor spools | See [3D-Printed Parts](#2-3d-printed-parts) |
| 1 set | Glass marbles | [Ordered marbles](https://de.aliexpress.com/item/1005012439350703.html) |
| 1 roll | Nylon string, 1 mm | [Ordered string](https://de.aliexpress.com/item/4001335736050.html) |
| 1 | Black acrylic spray paint | [Edding](https://www.galaxus.ch/de/s4/product/edding-acrylspray-200-ml-kuenstlerfarbe-bastelfarbe-5904346) |
| 1 | Black fabric | Covers the LED rings; [ordered fabric](https://a.aliexpress.com/_EGYMtPu) |
| 1 | Wood glue | – |
| As needed | Qwiic, USB and jumper wires | – |

### Software

- [MicroPython firmware for Arduino Nano ESP32](https://micropython.org/download/)
- [Arduino MicroPython Installer](https://labs.arduino.cc/en/labs/micropython-installer)
- [Visual Studio Code](https://code.visualstudio.com/) with the [MicroPython for Arduino extension](https://github.com/ost-micropython-extension/micropython-for-arduino)

### Libraries

| Module | Purpose | Source |
|---|---|---|
| `micropython_utilities` | `ESPNowManager` for wireless messages | Course utility |
| `modulino` | `ModulinoDistance`, `ModulinoMotors` | [Arduino Modulino MicroPython library](https://github.com/arduino/arduino-modulino-mpy) |
| `machine` | Digital input pins with internal pull-ups, I²C scan | MicroPython |
| `time` | Loop delays and elapsed-time calculations | MicroPython |
| `neopixel` | Addressable RGB LEDs | [MicroPython NeoPixel](https://docs.micropython.org/en/latest/library/neopixel.html) |
| `random` | LED animations: random colours, starting LEDs and timing | MicroPython |

---

## How to Build

The project consists of a laser-cut plywood maze inclined at 15°, a movable beam hanging on two strings, a main electronics box (E-box) on top, two wireless handboxes and a base with a marble collection tray.

### 1. Wiring

The following diagram shows the logical connections.

![Wiring](docs/images/wiring.png)

| Main ESP32 pin | Connected to |
|---|---|
| Qwiic (I²C) | Modulino Motors left (`0x30`) → Modulino Motors right (`0x31`) |
| D8 | Upper limit switch (finish), C to the pin, NC to GND |
| A1 (Grove) | Lower limit switch (start), C to the pin, NC to GND |
| D5 | Data input of the first LED ring; the ten rings are chained (160 LEDs) |
| 5 V / GND | 5 V power supply for motors and LEDs; all GNDs connected |

The two limit switches are normally closed and use the internal pull-ups: `0` = free, `1` = pressed. A disconnected switch therefore also reads as pressed, so the motor stops safely. Check both switches with [`test_limit_switches.py`](src/tests/test_limit_switches.py) before enabling the motors.

**Motor addressing:** Connect only one Modulino Motors at a time. Use [`test_i2c_scan.py`](src/tests/test_i2c_scan.py) to find its address and [`change_motor_address.py`](src/tests/change_motor_address.py) to assign `0x30` to the left driver and `0x31` to the right driver. Set `OLD_ADDRESS` to the detected address and `NEW_ADDRESS` to the desired one. Then connect both drivers and check that the scan shows `['0x30', '0x31']`.

### 2. 3D-Printed Parts

| Part | File | Qty | Material | Layer height | Infill | Supports | Print time |
|---|---|---:|---|---|---|---|---|
| Motor spool (Ø 32 × 11.2 mm) | [`motor-spool.stl`](hardware/3d-print/motor-spool.stl) | 2 | PLA (Bambu Lab PLA) | 0.2 mm | 15 % | No | approx. 20 min per spool |

**Printer used:** Bambu Lab printer in the OST 3D-Lab, sliced with OrcaSlicer (Bambu Studio works as well).

The spools sit on the motor shafts in front of the front panel; the nylon strings are wound onto them.

![3D model of Hover Maze](docs/images/3d-model.png)

### 3. Assembly

#### Laser-cut parts

| Part set | Files | Dimensions |
|---|---|---|
| Sheet 1 | [SVG](hardware/laser-cut/sheet-1.svg) / [DXF](hardware/laser-cut/sheet-1.dxf) | 1220 × 610 × 4 mm |
| Sheet 2 | [SVG](hardware/laser-cut/sheet-2.svg) / [DXF](hardware/laser-cut/sheet-2.dxf) | 1220 × 610 × 4 mm |

Refer to the [annotated cutting layout](hardware/laser-cut/assembly-guide.pdf) for part names and assembly notes. **Do not laser-cut the annotated PDF.** The SVG and DXF files already contain the final corrections: the mounting holes of the upper limit switch, the additional string holes in all three beam layers and the four glue strips.

#### Suggested assembly sequence

1. Prepare the two plywood sheets. Before cutting, spray the marked rectangles black (the parts with engravings).
2. Laser-cut the two sheets. Red paths are cut, black areas are engraved. For DXF, use the `CUT` layer for cutting and fill the `ENGRAVE` layer.
3. Assemble the inclined maze, the supporting wedges and the base according to the annotated layout and the 3D model. Keep everything removable, do not glue anything yet!
4. Assemble the beam from its three layers, the front strip and the two end caps. You can already glue these parts together.
5. Print the two motor spools, fit them onto the NEMA 14 motors and mount the motors on top of the box. Thread the nylon string through the string holes of the beam and wind it onto the spools. Check that each side moves in the right direction.
6. Assemble the two handboxes, mount a distance sensor under each lid and make sure the sensor opening sits directly above the sensor. Connect the ESP32 to the power bank and place everything inside the box.
7. Place the ten LED rings on the back panel (the one with the smaller holes) and pull the black fabric over them. Route the cables through the back into the cable box.
8. Mount the upper limit switch on the front panel and the lower limit switch on the base so that the beam presses them at its highest and lowest position. Route the lower switch cable through the cable box (together with the LED cables) to the main ESP32.
9. Wire all components according to the wiring diagram.
10. Test the sensors, motor directions, limit switches and LEDs one by one.
11. Play a complete round with a marble.
12. If everything works, glue the parts together.

### 4. Uploading the Code

| Board | File |
|---|---|
| Left and right handbox (both run the same code) | [`src/handbox.py`](src/handbox.py) |
| Main ESP32 in the E-box | [`src/main_esp.py`](src/main_esp.py) |

1. Flash MicroPython onto each board using the [Arduino MicroPython Installer](https://docs.arduino.cc/micropython/first-steps/install-guide/).
2. Open the repository in VS Code and connect one board at a time via USB.
3. Install `modulino` and the course-provided `micropython_utilities` on each board. Check that the imports work.
4. Find each board's MAC address in the serial output of `ESPNowManager.start()`. The [ESP-NOW reception test](src/tests/test_espnow_receive.py) also prints the sender address of every incoming message.
5. Set `PEER` in `handbox.py` to the MAC address of the main board. Set `MAC_LEFT` and `MAC_RIGHT` in `main_esp.py` to the addresses of the left and right handbox. Keep the lower-case, space-separated format (`"3c 84 27 c5 9d 6c"`).
6. Set the motor addresses and check the motor directions with [`test_motors.py`](src/tests/test_motors.py) before attaching the beam. If a side moves the wrong way, change `DIRECTION_LEFT` or `DIRECTION_RIGHT` to `1` or `-1`.
7. Upload each program to its board as `main.py` in the root directory, together with the required libraries.
8. Reset the boards and watch the serial output. Check that both handboxes send commands and that the main board receives them.
9. Test the reset and win sequence while supervising the mechanism.

---

## Code Overview

### Repository structure

```text
hover-maze/
├── README.md
├── LICENSE
├── src/
│   ├── handbox.py                     # runs on both handboxes
│   ├── main_esp.py                    # runs on the main ESP32 in the E-box
│   └── tests/
│       ├── change_motor_address.py    # give a Modulino Motors a new I²C address
│       ├── test_distance_sensor.py    # distance reading and command, without sending
│       ├── test_espnow_receive.py     # show incoming ESP-NOW messages and senders
│       ├── test_i2c_scan.py           # list all devices on the Qwiic bus
│       ├── test_limit_switches.py     # read both limit switches
│       └── test_motors.py             # turn each motor one revolution
├── hardware/
│   ├── 3d-print/
│   │   └── motor-spool.stl            # print twice
│   └── laser-cut/
│       ├── sheet-1.svg / sheet-1.dxf  # first plywood sheet
│       ├── sheet-2.svg / sheet-2.dxf  # second plywood sheet
│       └── assembly-guide.pdf         # annotated layout, do not laser
└── docs/
    ├── images/                        # photo, storyboard, wiring, 3D model
    └── media/                         # hovering, beam movement, LED animation (GIF and MP4)
```

### Program flow

The system uses three ESP32 boards. Each handbox measures the hand distance every 100 ms and sends one of four commands (`up`, `down`, `hold`, `stop`) via ESP-NOW to the main board. The main board recognises the sender by its MAC address, stops a side if no message has arrived for 500 ms, reads the two limit switches, moves the motors, updates the LED rings and repeats this loop every 10 ms.

```mermaid
stateDiagram-v2
    [*] --> returning
    state "returning: both motors down / LEDs white" as returning
    state "playing: handboxes control the beam / colourful animation" as playing
    state "won: motors stop / LEDs flash green" as won
    returning --> playing: Lower switch pressed or 20 s passed
    playing --> won: Upper switch pressed
    won --> returning: After 3 seconds
```

### How it works

**Distance sensing:** The function `command_from_distance()` in [`handbox.py`](src/handbox.py) turns each reading into a movement command. The neutral zone lies at 20 cm ± 2 cm. The motor speed does not depend on the distance; the hand only chooses the direction.

```python
def command_from_distance(distance):
    if distance is None or distance < MIN_THRESHOLD or distance > MAX_THRESHOLD:
        return "stop"
    if abs(distance - CENTER) <= DEAD_ZONE:
        return "hold"
    if distance > CENTER:
        return "up"
    return "down"
```

**Wireless communication:** `ESPNowManager` sends the commands directly from the handboxes to the main board, without a router. The main board reads up to four messages per loop, stores the requested command and the time of the last message for each side. If one side is silent for more than 500 ms (for example because a power bank switched off), its command becomes `stop`.

**Motor control:** The function `drive()` in [`main_esp.py`](src/main_esp.py) turns `up` and `down` into a long stepper movement at 20 rpm. It only sends a new motor command when the state of that side changes, so the motor is not restarted in every loop. The limit switches have priority: at the top the beam cannot move further up, at the bottom it cannot move further down. For `hold` and `stop` the motor is released. Because the left motor is mounted mirrored, `DIRECTION_LEFT = -1` makes "up" lift both sides.

```python
if state == "up" and switch_finish.value() == 1:
    state = "stop"
if state == "down" and switch_start.value() == 1:
    state = "stop"
```

**Game states:** After power-on the game is in `returning`: both motors move down until the lower switch is pressed (at most 20 s), then `playing` starts. In `playing` the handboxes control the beam. When the upper switch is pressed, the state changes to `won`, the motors stop and the rings flash green. After 3 s the beam returns to the start.

**LED feedback:** The ten rings form one chain of 160 NeoPixels on pin D5. Each ring has its own `Animation` object. It chooses a random soft colour, a random starting LED and a speed of 10–50 ms per LED, fills the ring step by step with increasing brightness and then pauses for 50–1000 ms. The brightness is limited to 25 %. The animations only compare timestamps instead of waiting with `sleep`, so the main loop keeps reading the inputs while the lights change. White shows the return to the start, green flashing (250 ms on, 250 ms off) shows a win.

**Interesting parts:** Two independent wireless controls, a simple state machine and ten non-blocking LED animations all run in one main loop on a single ESP32. The 500 ms timeout and the limit switches as normally closed contacts make the mechanism safe: if a handbox or a switch cable fails, the motor stops instead of driving on.

### Testing and troubleshooting

| Symptom | Check |
|---|---|
| No reaction to hand movements | Check the power bank, the sensor readings with the [distance test](src/tests/test_distance_sensor.py) and the MAC addresses with the [ESP-NOW test](src/tests/test_espnow_receive.py). |
| "Unknown sender" in the serial output | A MAC address in `MAC_LEFT` / `MAC_RIGHT` is wrong or not in lower case. |
| Only one motor moves | Check both driver addresses with the [I²C scan](src/tests/test_i2c_scan.py). |
| A side moves in the wrong direction | Change `DIRECTION_LEFT` / `DIRECTION_RIGHT` and test with the [motor test](src/tests/test_motors.py) without the beam attached. |
| Beam does not move at all | A limit switch reads `1` (pressed or cable off). Check with the [limit switch test](src/tests/test_limit_switches.py). |
| Beam stops unexpectedly | Hand outside 5–35 cm, handbox connection lost for 500 ms or a loose switch cable. |
| LEDs stay dark | Check the 5 V supply, the common GND, the data line on D5 and the direction of the ring chain (DI → DO). |

---

## Credits & License

Developed by [Chiara Casasola](https://github.com/chiaracasasola), [Emanuele Blasi](https://github.com/BLEM-Git) and [Jeannine Zürcher](https://github.com/jeannine-zuercher) as part of the Physical Computing module at OST, HS 2026.

The project uses the Arduino Nano ESP32, MicroPython, the Arduino Modulino libraries and the course-provided ESP-NOW utilities. See the corresponding projects for their own licenses.

This project is licensed under the [MIT License](LICENSE).

---

## Feedback and Questions

Interested in this project or want to build your own? Open an [issue](../../issues) or contact the team: [Chiara Casasola](https://github.com/chiaracasasola), [Emanuele Blasi](https://github.com/BLEM-Git) and [Jeannine Zürcher](https://github.com/jeannine-zuercher).

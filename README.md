# Helix Inspire Bronze — Basketball Robotics

Teacher and mentor setup guide | LEGO EV3 + PS4 controller + Pybricks

## 1. Before the session

Prepare a charged EV3, a charged compatible PS4 controller, two drive motors, motor cables, any required attachment motors, and a computer with access to [Pybricks Code](https://code.pybricks.com/). Use the Python editor; a Blocks licence is not needed for these Python programs.

Use a genuine DualShock 4 or a controller that has passed the input and driving tests below. Bluetooth pairing alone does not establish compatibility.

## 2. Repository resources

Download the files from the [repository](https://github.com/Helix-Robotics/basket_ball_bronze) using **Code → Download ZIP**, or download individual files.

| File | Purpose |
| --- | --- |
| [controller_test.py](controller_test.py) | Check joystick input before driving |
| [bb_no_attach.py](bb_no_attach.py) | Drive base only; no powered attachments |
| [bb_attach_1.py](bb_attach_1.py) | Drive base and one powered attachment |
| [bb_attach_2.py](bb_attach_2.py) | Drive base and two powered attachments |
| [Day1_Option1_Wall.pdf](Day1_Option1_Wall.pdf) | Wall design reference |
| [Day1_Option2_C_Shape.pdf](Day1_Option2_C_Shape.pdf) | C-shape design reference |
| [Day1_Design_Option1_Wall.io](Day1_Design_Option1_Wall.io) | Editable Studio wall model |
| [Day1_Design_Option2_C_Shape.io](Day1_Design_Option2_C_Shape.io) | Editable Studio C-shape model |

## 3. Prepare the EV3 (first-time setup)

1. Open [Pybricks Code](https://code.pybricks.com/).
2. Follow the EV3 firmware installation instructions in the editor. Use a version that supports `PlayStationController` on EV3. Do not use the legacy EV3 MicroPython 2.0 image for these scripts.
3. Follow the installation prompts for the required media and connection method. Back up existing files before replacing firmware.
4. Start the EV3 and connect it to the Python editor using the connection method offered by the editor.

See the [Pybricks controller documentation](https://docs.pybricks.com/en/stable/iodevices/playstationcontroller.html). Firmware installation is a one-time task unless an update or recovery is required.

## 4. Pair and test the controller

1. On the PS4 controller, hold SHARE and PS together until the light bar flashes rapidly.
2. On the EV3, open Settings and select Add new gamepad (on supported firmware).
3. Select the controller and wait for pairing to complete.
4. In Pybricks Code, create a Python project and paste the contents of `controller_test.py` into it (or import the file if supported).
5. Run the program. Move both joysticks and check that both sets of values change in the console and return near zero when released.
6. Stop the test program before loading a driving program.

If pairing succeeds but the test fails, do not proceed to driving. Try a known working controller. For subsequent sessions, press PS to reconnect and repeat the input test if needed.

## 5. Connect the motors and select a program

| EV3 output port | Function |
| --- | --- |
| B | Left drive motor |
| C | Right drive motor |
| A | Attachment 1 (if fitted) |
| D | Attachment 2 (if fitted) |

Choose `bb_no_attach.py` for two drive motors, `bb_attach_1.py` for one attachment on A, or `bb_attach_2.py` for attachments on A and D. Do not select a program that expects a motor which is not connected.

## 6. Load and configure the program

Create a Python project in Pybricks Code, copy the selected script into it, connect the EV3 and run it. Keep the original repository file unchanged when experimenting with an individual robot.

The current scripts use these configuration values:

| Parameter | Default | Meaning |
| --- | --- | --- |
| `DRIVE_SPEED` | 450 | Forward speed scale (mm/s) |
| `TURN_SPEED` | 270 | Turning rate scale (degrees/s) |
| `ATTACHMENT_SPEED` | 500 | Attachment motor speed (degrees/s) |
| `WHEEL_DIAMETER` | 56 | Wheel diameter (mm) |
| `AXLE_TRACK` | 120 | Distance between drive wheel centres (mm) |
| `DEAD_ZONE` | 10 | Joystick dead zone (%) |

Measure the actual robot dimensions. Both drive motors are configured as `Direction.CLOCKWISE` in the repository; check that this matches the physical build. For initial testing, mentors may temporarily reduce drive speed to 250 and turn speed to 150. These are suggested test settings, not repository defaults.

## 7. Controller reference

| Input | Function |
| --- | --- |
| Left stick up/down | Forward/reverse |
| Right stick left/right | Steering |
| L1 | Port A attachment positive direction |
| L2 | Port A attachment negative direction |
| R1 | Port D attachment positive direction (two-attachment program only) |
| R2 | Port D attachment negative direction (two-attachment program only) |

Attachment motors brake when their controls are released. The trigger must exceed 10 to activate reverse; the shoulder button takes priority if both are pressed. Actual physical direction depends on the build. The no-attachment program does not operate attachments.

## 8. Mandatory pre-class acceptance check

- [ ] EV3 and controller are charged and labelled as a pair.
- [ ] Correct program and motor ports are selected.
- [ ] Joystick test passes.
- [ ] With wheels lifted, forward, reverse and steering work correctly.
- [ ] Releasing joysticks stops driving; releasing attachment controls stops attachments.
- [ ] Attachments move freely without jamming or creating pinch hazards.
- [ ] With wheels lifted and a mentor ready to stop the EV3, switch off the controller during movement and verify that all motors stop promptly.
- [ ] Verify the EV3 program stop control stops the motors.
- [ ] Reconnect and restart safely with joysticks centred.
- [ ] Test on the court at low speed and verify each controller operates only its assigned robot.

**Do not release a robot to students if any safety check fails.** The driving scripts include exception handling and motor braking on loop exit, but that does not prove that every Bluetooth disconnection is detected. Mentors must verify this on the actual hardware.

## 9. Troubleshooting

| Symptom | Action |
| --- | --- |
| Controller not discovered | Charge it, disconnect it from other devices and repeat pairing. |
| Paired but joystick test fails / Invalid argument | Record the error and line number; check firmware and try a known compatible controller. |
| Import error | Confirm EV3 firmware supports the controller API. |
| Motor initialisation fails | Check cable, port and selected attachment variant. |
| Robot spins instead of driving straight | Check motor orientation and direction settings with wheels lifted. |
| Forward or steering is reversed | Check the physical build and adjust the corresponding speed or turn sign if needed. |
| Robot drifts at rest | Check joystick centring and dead zone. |
| Attachment does not move | Check port, program variant and correct shoulder/trigger controls. |
| Robot continues moving after disconnect | Stop the EV3 immediately; remove from service and escalate to the technical lead. |

## 10. After the session

Stop the program, switch off the controller and EV3, recharge equipment, and return each labelled controller to its assigned robot. Record any faults or configuration changes for the next mentor. Report reproducible software issues to the technical lead with the script name, firmware version, controller model and error message.

---

Maintained by Helix Robotics. Source programs and design files remain in this repository; this guide does not duplicate them.

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor, GyroSensor, InfraredSensor, TouchSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from pybricks.iodevices import PlayStationController

hub = EV3Brick()

# ==============================
# Robot Configuration
# ==============================

DRIVE_SPEED = 450       # mm/s
TURN_SPEED = 270        # degrees/s
ATTACHMENT_SPEED = 500  # degrees/s

WHEEL_DIAMETER = 56     # mm
AXLE_TRACK = 120        # mm
DEAD_ZONE = 10          # percentage

# ==============================
# Initialise Robot
# ==============================

ev3 = EV3Brick()

#make sure your drive base motor connected to port B, C
left_motor = Motor(Port.B, Direction.CLOCKWISE)
right_motor = Motor(Port.C, Direction.CLOCKWISE)

#make sure your attachment connected to A and D
#A is attachment 1
#D is attachment 2
attachment_1 = Motor(Port.A)
attachment_2 = Motor(Port.D)

robot = DriveBase(
    left_motor,
    right_motor,
    wheel_diameter=WHEEL_DIAMETER,
    axle_track=AXLE_TRACK
)

# ==============================
# Connect PS4 Controller
# ==============================

controller = PlayStationController(
    joystick_deadzone=DEAD_ZONE
)

print("Controller connected!")

# ==============================
# Main Control Loop
# ==============================

try:
    while True:

        # Read joysticks
        left_x, left_y = controller.joystick_left()
        right_x, right_y = controller.joystick_right()

        # Read buttons and triggers
        buttons = controller.buttons.pressed()
        l2, r2 = controller.triggers()

        # Calculate drivetrain speed
        speed = left_y / 100 * DRIVE_SPEED
        turn = right_x / 100 * TURN_SPEED

        # Drive robot
        robot.drive(speed, turn)

        # Attachment motor 1
        if Button.LB in buttons:
            attachment_1.run(ATTACHMENT_SPEED)
        elif l2 > 10:
            attachment_1.run(-ATTACHMENT_SPEED)
        else:
            attachment_1.brake()

        # Attachment motor 2
        if Button.RB in buttons:
            attachment_2.run(ATTACHMENT_SPEED)
        elif r2 > 10:
            attachment_2.run(-ATTACHMENT_SPEED)
        else:
            attachment_2.brake()

        wait(20)

except OSError:
    print("Controller or device connection lost!")

finally:
    robot.stop()
    left_motor.brake()
    right_motor.brake()
    attachment_1.brake()
    attachment_2.brake()



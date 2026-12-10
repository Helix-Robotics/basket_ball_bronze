from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor, GyroSensor, InfraredSensor, TouchSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from pybricks.iodevices import PlayStationController
from pybricks.tools import wait

hub = EV3Brick()

controller = PlayStationController()

while True:
    print(controller.joystick_left())
    print(controller.joystick_right())
    wait(200)
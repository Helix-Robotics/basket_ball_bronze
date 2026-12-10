# Helix Inspire Bronze & Helix Hello

**Build · Code · Create with Joy & Purpose**

Developed by Helix Robotics in collaboration with AI Cubed Academy.

## About the programs

These resources support hands-on robotics learning through building, problem-solving, testing and design iteration.

**The provided designs are starting points, not model answers.**

Unlike conventional LEGO® building workshops, where students simply follow instructions to complete a robot, Helix encourages students to develop their own engineering solutions. Building a working robot is an achievement; developing the ability to solve problems independently is our ultimate learning objective.

## Repository resources

| File type | Purpose | Software |
|---|---|---|
| `.py` | Python programs for PS4 controller operation | [Pybricks](https://code.pybricks.com/) |
| `.pdf` | Building instructions | PDF reader or web browser |
| `.io` | Editable LEGO digital design files | [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page) |

The repository also includes a [Day 1 Engineering Design Worksheet](Bronze-Day1-Worksheet.pdf).

## Robot control programs

Download the relevant Python file, open it in [Pybricks Code](https://code.pybricks.com/) and follow your mentor's instructions to connect the controller and run the program. Confirm that the program, hub firmware and controller are compatible before use. EV3 and SPIKE Prime may require different software or connection methods.

### Step 1 — Test the controller

[controller_test.py](controller_test.py) checks whether the controller is connected and reads data from the left joystick. If an error occurs, contact your mentor before proceeding.

### Step 2 — Choose the robot configuration

| Program | Robot configuration | Motor ports |
|---|---|---|
| [bb_no_attach.py](bb_no_attach.py) | Drivetrain without powered attachments | B, C |
| [bb_attach_1.py](bb_attach_1.py) | Drivetrain with one medium attachment motor | A, B, C |
| [bb_attach_2.py](bb_attach_2.py) | Drivetrain with two medium attachment motors | A, B, C, D |

### Motor connections

| Port | Function |
|---|---|
| A | Attachment motor 1 (if fitted) |
| B | Drive motor |
| C | Drive motor |
| D | Attachment motor 2 (if fitted) |

### PS4 controller mapping

| Input | Function |
|---|---|
| Left joystick | Forward and backward driving speed |
| Right joystick | Turning speed |
| Left bumper (L1) | Rotate attachment motor 1 |
| Left trigger (L2) | Rotate attachment motor 1 in the opposite direction |
| Right bumper (R1) | Rotate attachment motor 2 |
| Right trigger (R2) | Rotate attachment motor 2 in the opposite direction |

Attachment controls apply only when the corresponding motor and program are used.

## Day 1 — Building and Design Challenge

**Learning focus: Building & Iteration**

### Starting design options

| Option | Building instructions | Editable design |
|---|---|---|
| Option 1 — Wall | [PDF](Day1_Option1_Wall.pdf) | [Studio file](Day1_Design_Option1_Wall.io) |
| Option 2 — C Shape | [PDF](Day1_Option2_C_Shape.pdf) | [Studio file](Day1_Design_Option2_C_Shape.io) |

Compare both options before choosing one as your starting point. You are encouraged to modify, extend or redesign it to solve the challenge more effectively.

### Engineering Design Worksheet

Complete the [Day 1 worksheet](Bronze-Day1-Worksheet.pdf) throughout the activity, not just at the end.

1. Understand the rules and identify the problem.
2. Compare the two options and explain your choice.
3. Build and test your initial design.
4. Identify challenges, consider possible solutions and improve your design within the allocated time.
5. Record your testing results and what you would improve next.

**Think before building. Build → Test → Evaluate → Improve → Repeat.**

## For mentors and teachers

Refer to the [Mentor Delivery Guide](MENTOR_GUIDE.md) for teaching expectations, engineering design facilitation, timeboxed iterations and learning outcome assessment.

**We measure success through the quality of students' thinking, not simply the quality of their robots.**

---

Helix Robotics × AI Cubed Academy

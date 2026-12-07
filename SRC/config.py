
# RC Car Configuration

# ==============================
# Controller Axes
# ==============================

STEERING_AXIS = 0
LEFT_STICK_Y = 1

REVERSE_AXIS = 2

RIGHT_STICK_X = 3
RIGHT_STICK_Y = 4

THROTTLE_AXIS = 5


# ==============================
# Controller Buttons
# ==============================

HORN_BUTTON = 0         # X
STOP_BUTTON = 1         # Circle
SPEED_MODE_BUTTON = 2   # Triangle
CAMERA_BUTTON = 3       # Square

L1_BUTTON = 4
R1_BUTTON = 5
L2_BUTTON = 6
R2_BUTTON = 7

DISARM_BUTTON = 8       # Share
ARM_BUTTON = 9          # Options


# ==============================
# Joystick Calibration
# ==============================

DEADZONE = 0.20

STEERING_MIN = -1.00
STEERING_MAX = 1.00


# ==============================
# Trigger Calibration
# ==============================

# R2 - Forward
R2_MIN = -1.00
R2_MAX = 0.80

# L2 - Reverse
L2_MIN = -1.00
L2_MAX = 1.00

TRIGGER_DEADZONE = 0.05


# ==============================
# Speed Settings
# ==============================

SLOW_SPEED = 0.30
NORMAL_SPEED = 0.60
SPORT_SPEED = 1.00

MAX_SPEED = SLOW_SPEED
MAX_REVERSE_SPEED = 0.30


# ==============================
# Safety Settings
# ==============================

START_ARMED = False
STOP_ON_DISCONNECT = True
REQUIRE_NEUTRAL_TO_ARM = True


# ==============================
# System Settings
# ==============================

UPDATE_RATE = 50  # Updates per second


ESC_CHANNEL = 1
ESC_FREQUENCY = 50

ESC_NEUTRAL = 1600

ESC_FORWARD_MIN = 1525
ESC_FORWARD_MAX = 1400

ESC_REVERSE_MIN = 1750
ESC_REVERSE_MAX = 1800
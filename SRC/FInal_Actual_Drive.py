import time
import pygame
import board
from adafruit_pca9685 import PCA9685
from speaker import (
    toggle_music,
    play_reverse,
    stop_reverse,
    stop_all_audio
)

from config import MUSIC_BUTTONS


# Sends real PWM signals to the ESC
ENABLE_MOTOR = True

STEERING_CHANNEL = 0
ESC_CHANNEL = 1

# PWM frequency
FREQUENCY = 50

# STEERING

STEERING_MIN = 1250
STEERING_CENTER = 1800
STEERING_MAX = 3500

DEADZONE = 0.20

# ESC CALIBRATION

ESC_ACTIVATE = 1675
ESC_NEUTRAL = 1600

ESC_FORWARD_MIN = 1525
ESC_FORWARD_MAX = 900

ESC_REVERSE_MIN = 1750
ESC_REVERSE_MAX = 2400

ACTIVATION_TIME = .5

# CONTROLLER MAPPING

STEERING_AXIS = 0

R2_AXIS = 5
L2_AXIS = 2

R2_MIN = -1.0
R2_MAX = 0.8

L2_MIN = -1.0
L2_MAX = 1.0

CIRCLE = 1
TRIANGLE = 2
SHARE = 8
OPTIONS = 9

# SPEED LIMIT

SPEED_LIMIT = 0.30

armed = False
activation_until = None
armed = False
activation_until = None

music_pressed = False
reverse_sound_active = False

# INITIALIZE CONTROLLER

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("No PS4 controller connected")
    pygame.quit()
    raise SystemExit

controller = pygame.joystick.Joystick(0)
controller.init()

controller_id = controller.get_instance_id()

print("Connected:", controller.get_name())

# INITIALIZE PCA9685

i2c = board.I2C()

pca = PCA9685(i2c, address=0x40)

pca.frequency = FREQUENCY

# PWM OUTPUT

def set_pwm(channel, pulse):

    period = 1000000 / FREQUENCY

    duty = round(
        pulse * 65535 / period
    )

    pca.channels[channel].duty_cycle = duty


def set_esc(pulse):

    if ENABLE_MOTOR:
        set_pwm(ESC_CHANNEL, pulse)


# STEERING CONTROL

def set_steering(value):

    if abs(value) < DEADZONE:
        value = 0

    value = max(-1.0, min(1.0, value))

    if value < 0:

        pulse = STEERING_CENTER + value * (
            STEERING_CENTER - STEERING_MIN
        )

    else:

        pulse = STEERING_CENTER + value * (
            STEERING_MAX - STEERING_CENTER
        )

    pulse = round(pulse)

    set_pwm(STEERING_CHANNEL, pulse)

    return pulse


# TRIGGER CONTROL

def normalize_trigger(value, minimum, maximum):

    value = (value - minimum) / (
        maximum - minimum
    )

    value = max(0.0, min(1.0, value))

    if value < 0.05:
        return 0.0

    return value


# MOTOR CONTROL

def motor_pulse(speed):

    if speed > 0:

        pulse = ESC_FORWARD_MIN + speed * (
            ESC_FORWARD_MAX - ESC_FORWARD_MIN
        )

    elif speed < 0:

        pulse = ESC_REVERSE_MIN + abs(speed) * (
            ESC_REVERSE_MAX - ESC_REVERSE_MIN
        )

    else:

        pulse = ESC_NEUTRAL

    return round(pulse)


# ARM ESC

def arm_motor():

    global armed
    global activation_until

    armed = False

    print("ACTIVATING ESC AT 1675 us")

    set_esc(ESC_ACTIVATE)

    activation_until = (
        time.monotonic() + ACTIVATION_TIME
    )


# DISARM ESC

def disarm_motor():

    global armed
    global activation_until

    armed = False
    activation_until = None

    set_esc(ESC_NEUTRAL)


# MAIN PROGRAM

try:

    disarm_motor()
    set_steering(0)

    print("RC CAR DRIVING TEST")
    print("Left Stick : Steering")
    print("R2         : Forward")
    print("L2         : Reverse")
    print("Options    : Activate ESC")
    print("Share      : Disarm")
    print("Both L2/R2 : Stop")
    print("CTRL+C     : Exit")

    clock = pygame.time.Clock()

    running = True
    last_print = 0

    last_direction = 0
    neutral_since = time.monotonic()

    while running:

        events = pygame.event.get()

        now = time.monotonic()

        # CHECK CONTROLLER CONNECTION

        for event in events:

            if event.type == pygame.JOYDEVICEREMOVED:

                if event.instance_id == controller_id:

                    disarm_motor()

                    print("CONTROLLER DISCONNECTED")

                    running = False

        if not running:
            break

        if pygame.joystick.get_count() == 0:

            disarm_motor()
            break

        # READ CONTROLLER

        steering = controller.get_axis(
            STEERING_AXIS
        )

        forward = normalize_trigger(
            controller.get_axis(R2_AXIS),
            R2_MIN,
            R2_MAX
        )

        reverse = normalize_trigger(
            controller.get_axis(L2_AXIS),
            L2_MIN,
            L2_MAX
        )

        stop_pressed = (
            controller.get_button(CIRCLE)
            or controller.get_button(SHARE)
            or (forward > 0 and reverse > 0)
        )

        # BUTTON CONTROLS

        for event in events:

            if event.type == pygame.JOYBUTTONDOWN:

                if event.instance_id != controller_id:
                    continue

                if event.button == OPTIONS:

                    if (
                        forward == 0
                        and reverse == 0
                        and not stop_pressed
                        and not armed
                        and activation_until is None
                    ):

                        arm_motor()

                    else:

                        print("Cannot activate ESC")

                elif event.button == SHARE:

                    disarm_motor()
                    print("MOTOR DISARMED")

                elif event.button == CIRCLE:

                    disarm_motor()
                    print("EMERGENCY STOP")

        # EMERGENCY STOP

        if stop_pressed:

            disarm_motor()

        # Cancel activation if a trigger is pressed
        if activation_until is not None:

            if forward > 0 or reverse > 0:

                disarm_motor()

        # ESC ACTIVATION SEQUENCE

        if activation_until is not None:

            if now >= activation_until:

                set_esc(ESC_NEUTRAL)

                activation_until = None
                armed = True

                neutral_since = now

                print("ESC ACTIVATION COMPLETE")
                print("MOTOR ARMED")

        # STEERING

        steering_pwm = set_steering(steering)

        # MOTOR SPEED

        speed = 0.0

        if armed:

            if forward > 0 and reverse == 0:

                speed = forward * SPEED_LIMIT

            elif reverse > 0 and forward == 0:

                speed = -reverse * SPEED_LIMIT

        # DIRECTION CHANGE SAFETY

        direction = (
            1 if speed > 0
            else -1 if speed < 0
            else 0
        )

        if direction == 0:

            if neutral_since is None:
                neutral_since = now

        else:

            if (
                last_direction != 0
                and direction != last_direction
            ):

                if (
                    neutral_since is None
                    or now - neutral_since < 0.5
                ):

                    disarm_motor()
                    speed = 0

                    print("Direction change: rearm")

            if speed != 0:

                last_direction = direction
                neutral_since = None

        # SEND ESC PWM

        if activation_until is not None:

            esc_pwm = ESC_ACTIVATE

        else:

            esc_pwm = motor_pulse(speed)

        set_esc(esc_pwm)

        # MUSIC - L1 + R1

        music_combo = all(
            controller.get_button(button)
            for button in MUSIC_BUTTONS
        )

        if music_combo and not music_pressed:
            toggle_music()

        music_pressed = music_combo

        # REVERSE BEEPING

        reversing = armed and speed < 0

        if reversing and not reverse_sound_active:
            play_reverse()

        elif not reversing and reverse_sound_active:
            stop_reverse()

        reverse_sound_active = reversing

        # DISPLAY STATUS

        if now - last_print >= 0.2:

            if activation_until is not None:

                status = "ACTIVATING"

            elif armed:

                status = "ARMED"

            else:

                status = "DISARMED"

            print(
                f"{status} | "
                f"Steering: {steering_pwm} us | "
                f"R2: {forward:.2f} | "
                f"L2: {reverse:.2f} | "
                f"Speed: {speed * 100:.1f}% | "
                f"ESC: {esc_pwm} us"
            )

            last_print = now

        clock.tick(50)

except KeyboardInterrupt:

    print("\nStopping RC car")

finally:

    try:

        disarm_motor()

        set_steering(0)

        time.sleep(0.5)

        pca.channels[STEERING_CHANNEL].duty_cycle = 0

    finally:
        stop_all_audio()
        pca.deinit()
        pygame.quit()
        

    print("Driving test ended")

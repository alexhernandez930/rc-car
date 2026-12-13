import pygame
import board
from adafruit_pca9685 import PCA9685
from config import STEERING_AXIS, DEADZONE

# Initialize controller
pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("No controller connected")
    pygame.quit()
    raise SystemExit

controller = pygame.joystick.Joystick(0)
controller.init()

# Initialize PCA9685
i2c = board.I2C()
pca = PCA9685(i2c, address=0x40)
pca.frequency = 50

STEERING_CHANNEL = 0

# Conservative initial steering limits
MIN_PULSE = 1250
CENTER_PULSE = 1500
MAX_PULSE = 3000

def set_steering(pulse):
    duty = int(pulse * 65535 / 20000)
    pca.channels[STEERING_CHANNEL].duty_cycle = duty

print("Controller connected")
print("Move left joystick to steer")
print("Press CTRL+C to exit")

try:
    set_steering(CENTER_PULSE)

    while True:
        pygame.event.pump()

        if not controller.get_init():
            break

        steering = controller.get_axis(STEERING_AXIS)

        if abs(steering) < DEADZONE:
            steering = 0

        steering = max(-1.0, min(1.0, steering))

        if steering < 0:
            pulse = round(CENTER_PULSE + steering * (CENTER_PULSE - MIN_PULSE))
        else:
            pulse = round(CENTER_PULSE + steering * (MAX_PULSE - CENTER_PULSE))
        pulse = max(MIN_PULSE, min(MAX_PULSE, pulse))

        set_steering(pulse)

        print(f"Joystick: {steering:.2f} | PWM: {pulse} us")

        pygame.time.wait(20)

except KeyboardInterrupt:
    print("Stopping steering test")

finally:
    set_steering(CENTER_PULSE)
    pygame.time.wait(300)
    pca.channels[STEERING_CHANNEL].duty_cycle = 0
    pca.deinit()
    pygame.quit()

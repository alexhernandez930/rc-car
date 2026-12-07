
import time
import board
from adafruit_pca9685 import PCA9685

i2c = board.I2C()
pca = PCA9685(i2c, address=0x40)

pca.frequency = 50

# Channel 0 controls steering
STEERING_CHANNEL = 0

def set_steering(pulse_us):
    # Convert microseconds to 16-bit duty cycle
    duty_cycle = int(pulse_us * 65535 / 20000)
    pca.channels[STEERING_CHANNEL].duty_cycle = duty_cycle

try:
    print("Testing steering channel 0")

    # Neutral / center position
    set_steering(1500)
    print("Steering signal set to center")
    time.sleep(2)

finally:
    pca.channels[STEERING_CHANNEL].duty_cycle = 0
    pca.deinit()
    print("Test finished")

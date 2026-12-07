import time
import board
from adafruit_pca9685 import PCA9685

i2c = board.I2C()
pca = PCA9685(i2c, address=0x40)
pca.frequency = 50

def set_pwm(pulse):
    duty = round(pulse * 65535 / 20000)
    pca.channels[1].duty_cycle = duty

try:
    for pulse in [1500, 1400, 1500, 1600, 1500]:
        set_pwm(pulse)
        print(f"Channel 1: {pulse} us")
        time.sleep(3)

finally:
    pca.channels[1].duty_cycle = 0
    pca.deinit()
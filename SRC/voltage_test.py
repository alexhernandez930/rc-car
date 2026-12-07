import board
import busio
import time
from adafruit_pca9685 import PCA9685

i2c = busio.I2C(board.SCL, board.SDA)
pca = PCA9685(i2c)
pca.frequency = 50

ESC_CHANNEL = 0

def set_pulse(us):
    duty = int(us / 20000 * 65535)
    pca.channels[ESC_CHANNEL].duty_cycle = duty

try:
    set_pulse(1500)
    print("Starting at 1500 us")
    time.sleep(5)

    while True:
        value = input("Enter pulse width (1000-2000): ")

        if value == "q":
            break

        us = int(value)

        if 1000 <= us <= 2000:
            set_pulse(us)
            print(f"PWM: {us} us")
        else:
            print("Outside allowed range")

except KeyboardInterrupt:
    pass

finally:
    set_pulse(1500)
    time.sleep(2)
    pca.channels[ESC_CHANNEL].duty_cycle = 0
    pca.deinit()
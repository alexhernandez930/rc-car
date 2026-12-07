import time
import board
import busio
from adafruit_pca9685 import PCA9685

i2c = busio.I2C(board.SCL, board.SDA)
pca = PCA9685(i2c)
pca.frequency = 50

CHANNEL = 1

def throttle(us):
    duty = int(us * pca.frequency * 65535 / 1000000)
    pca.channels[CHANNEL].duty_cycle = duty
    print(f"PWM: {us} us")

try:
    throttle(1500)

    input("Turn ON ESC and press Enter: ")
    time.sleep(5)

    while True:
        value = input("Enter PWM (1000-2000), or q: ")

        if value == "q":
            break

        try:
            us = int(value)

            if 1000 <= us <= 2000:
                throttle(us)
            else:
                print("Outside range")

        except ValueError:
            print("Invalid input")

finally:
    throttle(1500)
    input("Turn OFF ESC and press Enter: ")
    pca.deinit()
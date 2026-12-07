import time
import board
import busio
from adafruit_pca9685 import PCA9685

i2c = busio.I2C(board.SCL, board.SDA)
pca = PCA9685(i2c)
pca.frequency = 50

CHANNEL = 1

ARM = 1650
NEUTRAL = 1600
FORWARD = 1500
REVERSE = 1750

def throttle(us):
    duty = int(us * pca.frequency * 65535 / 1000000)
    pca.channels[CHANNEL].duty_cycle = duty
    print(f"PWM: {us} us")

try:
    throttle(ARM)

    input("Turn ON ESC and press Enter: ")
    time.sleep(3)

    throttle(NEUTRAL)
    time.sleep(3)

    while True:
        print("\n1 - Forward")
        print("2 - Reverse")
        print("3 - Test arming signal")
        print("0 - Neutral")
        print("q - Quit")

        choice = input("Select: ")

        if choice == "q":
            break

        elif choice == "1":
            throttle(FORWARD)

        elif choice == "2":
            throttle(REVERSE)

        elif choice == "3":
            throttle(ARM)

        elif choice == "0":
            throttle(NEUTRAL)

        else:
            continue

        time.sleep(2)
        throttle(NEUTRAL)

finally:
    throttle(NEUTRAL)
    input("Turn OFF ESC and press Enter: ")
    pca.deinit()

import time
import board
import busio
from adafruit_pca9685 import PCA9685

i2c = busio.I2C(board.SCL, board.SDA)
pca = PCA9685(i2c)

CHANNEL = 1
NEUTRAL = 1500

def pulse(us):
    duty = int(us * pca.frequency * 65535 / 1000000)
    pca.channels[CHANNEL].duty_cycle = duty

try:
    while True:
        input("\nTurn OFF ESC, then press Enter: ")

        freq = input("Frequency (50, 60, 75, 100) or q: ")

        if freq == "q":
            break

        if freq not in ["50", "60", "75", "100"]:
            print("Invalid frequency")
            continue

        pca.frequency = int(freq)
        pulse(NEUTRAL)

        print(f"Frequency: {pca.frequency:.2f} Hz")
        print("Neutral: 1500 us")

        input("Turn ON ESC, then press Enter: ")
        time.sleep(5)

        while True:
            value = input(
                "Pulse (1300-1700), or n for next frequency: "
            )

            if value == "n":
                pulse(NEUTRAL)
                break

            try:
                us = int(value)
            except ValueError:
                continue

            if not 1300 <= us <= 1700:
                print("Outside test range")
                continue

            print(f"Testing {us} us")
            pulse(us)
            time.sleep(1)

            pulse(NEUTRAL)
            print("Returned to neutral")

finally:
    pulse(NEUTRAL)
    input("Turn OFF ESC before pressing Enter: ")
    pca.deinit()

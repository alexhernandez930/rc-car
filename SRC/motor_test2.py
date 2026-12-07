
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
        print("\n1 - Forward 10%")
        print("2 - Forward 20%")
        print("3 - Forward 30%")
        print("4 - Reverse 20%")
        print("0 - Neutral")
        print("q - Quit")

        choice = input("Select: ")

        if choice == "q":
            break

        values = {
            
                "1": 1610,
                "2": 1620,
                "3": 1630,
                "4": 1640,
                "5": 1650,
                "6": 1400,
                "7": 1350,
                "0": 1500

        }

        if choice in values:
            throttle(values[choice])
            time.sleep(2)
            throttle(1500)
        else:
            print("Invalid option")

finally:
    throttle(1500)
    input("Turn OFF ESC and press Enter: ")
    pca.deinit()

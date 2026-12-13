import board
from adafruit_pca9685 import PCA9685

pca = PCA9685(board.I2C(), address=0x40)
pca.frequency = 50

CHANNEL = 3

try:
    while True:
        command = input("1 = ON, 0 = OFF, q = quit: ")

        if command == "1":
            pca.channels[CHANNEL].duty_cycle = 0xFFFF
            print("Headlight ON - 100%")

        elif command == "0":
            pca.channels[CHANNEL].duty_cycle = 0
            print("Headlight OFF")

        elif command == "q":
            break

finally:
    pca.channels[CHANNEL].duty_cycle = 0
    pca.deinit()
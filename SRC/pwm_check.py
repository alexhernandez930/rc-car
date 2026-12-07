import time
import board
import busio
from adafruit_pca9685 import PCA9685

i2c = busio.I2C(board.SCL, board.SDA)
pca = PCA9685(i2c)
pca.frequency = 50

while True:
    us = int(input("Enter PWM pulse width: "))

    if 1000 <= us <= 2000:
        duty = int(us * pca.frequency * 65535 / 1000000)
        pca.channels[1].duty_cycle = duty

        print("Frequency:", pca.frequency)
        print("Pulse:", us)
        print("Duty cycle:", duty)
    else:
        print("Invalid pulse width")
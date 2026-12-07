
import time
import board
from adafruit_pca9685 import PCA9685

i2c = board.I2C()
pca = PCA9685(i2c, address=0x40)
pca.frequency = 50

ESC_CHANNEL = 1

def set_esc(pulse):
    duty = round(pulse * 65535 / 20000)
    pca.channels[ESC_CHANNEL].duty_cycle = duty
    print(f"ESC PWM: {pulse} us")

try:
    set_esc(1500)

    input("Turn on ESC, then press Enter: ")
    time.sleep(5)

    while True:
        print("\n1 - Neutral (1500)")
        print("2 - Test forward (1600)")
        print("3 - Test reverse (1400)")
        print("q - Quit")

        command = input("Select: ")

        if command == "1":
            set_esc(1500)

        elif command == "2":
            set_esc(1600)
            time.sleep(3)
            set_esc(1500)

        elif command == "3":
            set_esc(1400)
            time.sleep(3)
            set_esc(1500)

        elif command == "q":
            break

except KeyboardInterrupt:
    print("Stopping test")

finally:
    set_esc(1500)
    print("Switch off the ESC")
    pca.deinit()

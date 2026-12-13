import time
import board
from adafruit_pca9685 import PCA9685

# Initialize PCA9685
i2c = board.I2C()
pca = PCA9685(i2c, address=0x40)
pca.frequency = 50

ESC_CHANNEL = 1

NEUTRAL = 1600
ACTIVATE = 1650
FORWARD = 1400
REVERSE = 1800


def set_esc(pulse):

    duty = round(pulse * 65535 / 20000)

    pca.channels[ESC_CHANNEL].duty_cycle = duty

    print(f"PWM: {pulse} us")


def test_motor(pulse):

    set_esc(NEUTRAL)
    time.sleep(1)

    set_esc(pulse)
    time.sleep(2)

    set_esc(NEUTRAL)


try:

    set_esc(NEUTRAL)
    time.sleep(2)

    while True:

        print("\n===== ESC TEST =====")
        print("1 - Activate ESC")
        print("2 - Forward")
        print("3 - Reverse")
        print("4 - Neutral / Stop")
        print("5 - Custom PWM")
        print("q - Quit")

        choice = input("Select: ")

        if choice == "1":

            print("Activating ESC")

            set_esc(ACTIVATE)
            time.sleep(1)

            set_esc(NEUTRAL)
            time.sleep(1)

            print("Activation sequence completed")

        elif choice == "2":

            print("Testing forward")
            test_motor(FORWARD)

        elif choice == "3":

            print("Testing reverse")
            test_motor(REVERSE)

        elif choice == "4":

            set_esc(NEUTRAL)

        elif choice == "5":

            try:
                pulse = int(input("Enter PWM: "))

                if 1400 <= pulse <= 1800:
                    test_motor(pulse)
                else:
                    print("Use 1400-1800 us only")

            except ValueError:
                print("Enter a valid number")

        elif choice == "q":

            break

except KeyboardInterrupt:

    print("\nStopping motor")

finally:

    set_esc(NEUTRAL)
    time.sleep(1)

    pca.deinit()

    print("ESC test ended")

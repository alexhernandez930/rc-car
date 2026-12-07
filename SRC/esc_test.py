
import time
import board
from adafruit_pca9685 import PCA9685

# Initialize PCA9685
i2c = board.I2C()
pca = PCA9685(i2c, address=0x40)
pca.frequency = 50

ESC_CHANNEL = 1
NEUTRAL = 1500

def set_esc(pulse_us):
    duty = round(pulse_us * 65535 / 20000)
    pca.channels[ESC_CHANNEL].duty_cycle = duty

try:
    set_esc(NEUTRAL)

    print("===== ESC NEUTRAL TEST =====")
    print("Channel: 1")
    print("Frequency: 50 Hz")
    print("PWM: 1500 us")
    print("Turn on the ESC now.")
    print("Check the ESC indicator light.")
    print("Press CTRL+C to finish.")

    seconds = 0

    while True:
        set_esc(NEUTRAL)
        print(f"Neutral signal active | {seconds}s")
        time.sleep(1)
        seconds += 1

except KeyboardInterrupt:
    print("\nTest stopped")

finally:
    set_esc(NEUTRAL)
    pca.deinit()

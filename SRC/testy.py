
import board
from adafruit_pca9685 import PCA9685

# Connect to the PCA9685 through I2C
i2c = board.I2C()
pca = PCA9685(i2c, address=0x40)

# Set frequency for RC servo and ESC signals
pca.frequency = 50

print("PCA9685 connected successfully!")
print("I2C address: 0x40")
print("PWM frequency: 50 Hz")

pca.deinit()


import pygame
from config import *

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("No controller connected")
    pygame.quit()
    raise SystemExit

controller = pygame.joystick.Joystick(0)
controller.init()

def normalize_trigger(value, minimum, maximum):
    result = (value - minimum) / (maximum - minimum)
    result = max(0.0, min(1.0, result))

    if result < TRIGGER_DEADZONE:
        return 0.0

    return result

print("Throttle test started")
print("R2 = Forward")
print("L2 = Reverse")

try:
    while True:
        pygame.event.pump()

        r2 = controller.get_axis(THROTTLE_AXIS)
        l2 = controller.get_axis(REVERSE_AXIS)

        forward = normalize_trigger(r2, R2_MIN, R2_MAX)
        reverse = normalize_trigger(l2, L2_MIN, L2_MAX)

        if forward > 0 and reverse > 0:
            speed = 0
        elif forward > 0:
            speed = forward * MAX_SPEED
        elif reverse > 0:
            speed = -reverse * MAX_REVERSE_SPEED
        else:
            speed = 0

        print(
            f"R2: {r2:.2f} | "
            f"L2: {l2:.2f} | "
            f"Speed: {speed * 100:.1f}%"
        )

        pygame.time.wait(100)

except KeyboardInterrupt:
    print("Test finished")

finally:
    pygame.quit()

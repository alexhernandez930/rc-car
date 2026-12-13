import pygame
import time

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("No controller connected")
    pygame.quit()
    raise SystemExit

controller = pygame.joystick.Joystick(0)
controller.init()

DEADZONE = 0.10

print("Connected:", controller.get_name())
print("Axes:", controller.get_numaxes())
print("Buttons:", controller.get_numbuttons())
print("Press CTRL+C to stop\n")

try:
    while True:
        pygame.event.pump()

        steering = controller.get_axis(0)
        vertical = controller.get_axis(1)

        r2 = controller.get_axis(5)
        l2 = controller.get_axis(2)

        corrected = steering

        if abs(steering) < DEADZONE:
            corrected = 0.0

        buttons = []

        for i in range(controller.get_numbuttons()):
            if controller.get_button(i):
                buttons.append(i)

        print(
            f"Steering: {steering:+.3f} | "
            f"Corrected: {corrected:+.3f} | "
            f"Vertical: {vertical:+.3f} | "
            f"R2: {r2:+.3f} | "
            f"L2: {l2:+.3f} | "
            f"Buttons: {buttons}"
        )

        time.sleep(0.25)

except KeyboardInterrupt:
    print("\nController test finished")

finally:
    pygame.quit()


import pygame
import speaker
from config import L1_BUTTON, R1_BUTTON

pygame.joystick.init()
pygame.display.init()

if pygame.joystick.get_count() == 0:
    pygame.quit()
    raise SystemExit("No controller connected")

controller = pygame.joystick.Joystick(0)
controller.init()

combo_pressed = False

print("Controller connected")
print("Press L1 + R1 to toggle music")

try:
    while True:
        for event in pygame.event.get():
            if event.type == pygame.JOYDEVICEREMOVED:
                if event.instance_id == controller.get_instance_id():
                    raise SystemExit("Controller disconnected")

        l1 = controller.get_button(L1_BUTTON)
        r1 = controller.get_button(R1_BUTTON)

        if l1 and r1:
            if not combo_pressed:
                speaker.toggle_music()
                combo_pressed = True
        else:
            combo_pressed = False

        pygame.time.wait(20)

except KeyboardInterrupt:
    print("Exiting program")

finally:
    speaker.stop_music()
    pygame.quit()

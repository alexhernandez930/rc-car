from speaker import (
    toggle_music,
    play_horn,
    play_reverse,
    stop_reverse,
    play_emergency,
    stop_all_audio
)

try:

    print("RC CAR AUDIO TEST")
    print("1 - Toggle music")
    print("2 - Horn")
    print("3 - Start reverse sound")
    print("4 - Stop reverse sound")
    print("5 - Emergency sound")
    print("6 - Stop all sounds")
    print("q - Quit")

    while True:

        command = input("Select: ")

        if command == "1":
            toggle_music()

        elif command == "2":
            play_horn()

        elif command == "3":
            play_reverse()

        elif command == "4":
            stop_reverse()

        elif command == "5":
            play_emergency()

        elif command == "6":
            stop_all_audio()

        elif command == "q":
            break

except KeyboardInterrupt:
    pass

finally:
    stop_all_audio()

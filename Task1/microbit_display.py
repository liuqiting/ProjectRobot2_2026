"""
Project Robot 2 | Task 1 | Interactive LED display
Target: BBC micro:bit running MicroPython. Flash this file by itself.
A advances, B goes back and A+B resets to 1. Hold both until reset.
The camera is not required. This program replaces the UART receiver.
"""

DIGITS = "123"
CHORD_MS = 120


def next_index(index, keys):
    # Bit 0 represents A and bit 1 represents B.
    if keys == 3:
        return 0
    if keys == 1:
        return (index + 1) % len(DIGITS)
    if keys == 2:
        return (index - 1) % len(DIGITS)
    return index


def main():
    from microbit import button_a, button_b, display, sleep

    index = 0
    display.show(DIGITS[index])
    while True:
        keys = int(button_a.is_pressed()) + 2 * int(button_b.is_pressed())
        if not keys:
            sleep(10)
            continue

        # Allow the second button to arrive slightly later.
        for _ in range(CHORD_MS // 10):
            sleep(10)
            if button_a.is_pressed() and button_b.is_pressed():
                keys = 3
                break
            if not button_a.is_pressed() and not button_b.is_pressed():
                break

        index = next_index(index, keys)
        display.show(DIGITS[index])
        # A held button must produce only one action.
        while button_a.is_pressed() or button_b.is_pressed():
            sleep(10)
        sleep(30)


if __name__ == "__main__":
    main()

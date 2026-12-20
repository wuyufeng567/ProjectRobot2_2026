# robot_face_numbers.py
# Project Robot2 - micro:bit face-ID to LED number controller.
# MicroPython for the BBC micro:bit.
#
# The AI vision sensor is configured to send one ASCII face ID per line
# over UART at 115200 baud, for example:
#
#     ID1
#     ID2
#     NO_MATCH
#
# The controller maps ID1 -> "1", ID2 -> "2" and any other value -> "0".
# The mapping is deliberately fail-safe: an unknown face is never shown as
# one of the enrolled users.

from microbit import display, uart, sleep

FACE_TO_DIGIT = {"ID1": "1", "ID2": "2"}


def show_face(face_id):
    """Show the digit linked to a face ID; unknown IDs show zero."""
    display.show(FACE_TO_DIGIT.get(face_id, "0"))


def main():
    display.show("?")
    uart.init(baudrate=115200)
    while True:
        if uart.any():
            line = uart.readline()
            if line:
                face_id = line.decode("utf-8").strip().upper()
                if face_id:
                    show_face(face_id)
        sleep(50)


if __name__ == "__main__":
    main()

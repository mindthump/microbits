from microbit import *

spiral = [
    0,
    1,
    2,
    3,
    4,
    9,
    14,
    19,
    24,
    23,
    22,
    21,
    20,
    15,
    10,
    5,
    6,
    7,
    8,
    13,
    18,
    17,
    16,
    11,
    12,
]

pause = 50


def run_sequence(sequence, brightness):
    for n in sequence:
        display.set_pixel(n % 5, n // 5, brightness)
        sleep(pause)
    sleep(pause)


while True:
    display.clear()
    run_sequence(spiral, 5)
    run_sequence(spiral, 0)
    run_sequence(reversed(spiral), 5)
    run_sequence(reversed(spiral), 0)

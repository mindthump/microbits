from microbit import *

IMAGES = [
    Image.HEART,
    Image.HEART_SMALL,
    Image.HAPPY,
    Image.SMILE,
    Image.SAD,
    Image.CONFUSED,
    Image.ANGRY,
    Image.ASLEEP,
    Image.SURPRISED,
    Image.SILLY,
    Image.FABULOUS,
    Image.MEH,
    Image.YES,
    Image.NO,
    Image.CLOCK1,
    Image.CLOCK2,
    Image.CLOCK3,
    Image.CLOCK4,
    Image.CLOCK5,
    Image.CLOCK6,
    Image.CLOCK7,
    Image.CLOCK8,
    Image.CLOCK9,
    Image.CLOCK10,
    Image.CLOCK11,
    Image.CLOCK12,
    Image.ARROW_N,
    Image.ARROW_NE,
    Image.ARROW_E,
    Image.ARROW_SE,
    Image.ARROW_S,
    Image.ARROW_SW,
    Image.ARROW_W,
    Image.ARROW_NW,
    Image.TRIANGLE,
    Image.TRIANGLE_LEFT,
    Image.CHESSBOARD,
    Image.DIAMOND,
    Image.DIAMOND_SMALL,
    Image.SQUARE,
    Image.SQUARE_SMALL,
    Image.RABBIT,
    Image.COW,
    Image.MUSIC_CROTCHET,
    Image.MUSIC_QUAVER,
    Image.MUSIC_QUAVERS,
    Image.PITCHFORK,
    Image.XMAS,
    Image.PACMAN,
    Image.TARGET,
    Image.TSHIRT,
    Image.ROLLERSKATE,
    Image.DUCK,
    Image.HOUSE,
    Image.TORTOISE,
    Image.BUTTERFLY,
    Image.STICKFIGURE,
    Image.GHOST,
    Image.SWORD,
    Image.GIRAFFE,
    Image.SKULL,
    Image.UMBRELLA,
    Image.SNAKE,
]

current = -1
last = len(IMAGES) - 1
display.show(Image("00000:05050:50005:05050:00000"))
while True:
    if button_b.was_pressed():
        if current >= last:
            current = 0
        else:
            current += 1
        display.show(IMAGES[current])
    if button_a.was_pressed():
        if current <= 0:
            current = last
        else:
            current -= 1
        display.show(IMAGES[current])
    sleep(200)




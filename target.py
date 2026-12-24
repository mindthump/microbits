from microbit import *

ring1 = Image("88888:" "80008:" "80008:" "80008:" "88888:")

ring2 = Image("00000:" "06660:" "06060:" "06660:" "00000:")

ring3 = Image("00000:" "00000:" "00400:" "00000:" "00000:")

while True:
    display.show([ring3, ring2, ring1], loop=True, delay=400)
    display.clear()

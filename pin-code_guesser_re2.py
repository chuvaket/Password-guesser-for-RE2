import keyboard as kb
import time as t
import mouse as ms
from random import randint

a = True

def stop():
    global a
    a = False

while a:

    cnt = randint(0,5)

    kb.press("d")
    t.sleep(0.15)
    kb.release("d")

    t.sleep(0.2)

    for x in range(cnt):
        kb.press("w")
        t.sleep(0.15)
        kb.release("w")
        t.sleep(0.2)
      
    kb.press("space")
    t.sleep(0.15)
    kb.release("space")

    t.sleep(0.2)              

    kb.add_hotkey("g", lambda: stop())
stacks = lambda x: 64*x

import pyautogui, time, keyboard
print("starting in 5...")
time.sleep(5)
print("started")
i = 0
failSafe = 10_000_000
start = False
# pyautogui.keyDown('`')
while i < failSafe:
    # if keyboard.is_pressed('b'): start = True
    pyautogui.click(button="right")
    # if start:
    #     pyautogui.click(button="right")
    #     # if i%5 == 0: pyautogui.keyDown("shift")
    #     # if i%5 == 4: pyautogui.keyUp("shift")
    #     # i += 1
    if keyboard.is_pressed('v'): break

# pyautogui.click(button="right", clicks=10_000)

# pyautogui.keyUp('`')
print("done")
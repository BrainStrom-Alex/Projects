import pyautogui
import time
from PIL import Image, ImageGrab

# time.sleep(5)

# screenshot = pyautogui.screenshot()
# screenshot.save('game.png')

# img = Image.open("game.png")

# dianasour_position = "(x=313, y=388)"
# cactus_position = "(x=402, y=393)"
x=482
y=392

cactus_RGB = (83, 83, 83)

time.sleep(2)
while True:
    imag = ImageGrab.grab()

    for i in range(450, 510):
        pixel_ = imag.getpixel((i,y))[:3]

        if pixel_ == cactus_RGB:
            pyautogui.press("space")
            time.sleep(0.2)
            break

    time.sleep(0.01)

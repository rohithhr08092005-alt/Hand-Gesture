import pyautogui
import time

print("Testing PyAutoGUI mouse control...")
print("Screen size:", pyautogui.size())

print("\nDisabling fail-safe...")
pyautogui.FAILSAFE = False

print("\nTesting mouse movement in 3 seconds...")
print("Watch your mouse cursor!")
time.sleep(3)

print("Moving mouse to center of screen...")
screen_width, screen_height = pyautogui.size()
pyautogui.moveTo(screen_width // 2, screen_height // 2)
time.sleep(1)

print("Moving mouse in a square pattern...")
for _ in range(2):
    pyautogui.moveRel(100, 0, duration=0.5)
    pyautogui.moveRel(0, 100, duration=0.5)
    pyautogui.moveRel(-100, 0, duration=0.5)
    pyautogui.moveRel(0, -100, duration=0.5)

print("\nMouse control test completed!")
print("If you saw the mouse move in a square, PyAutoGUI is working correctly.")

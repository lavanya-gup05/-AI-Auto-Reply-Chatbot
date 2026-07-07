import pyautogui
import time
import pyperclip

time.sleep(3)  # Switch to window

# Step 1: Click the icon
pyautogui.click(1329, 1006)
time.sleep(1)

# Step 2: Slow drag selection (GUARANTEED)
start_x, start_y = 696, 190
end_x, end_y = 1512, 798

pyautogui.moveTo(start_x, start_y)
pyautogui.mouseDown()                    # Hold mouse
pyautogui.moveTo(start_x+5, start_y+5, duration=0.3)  # Small nudge to activate select
pyautogui.moveTo(end_x, end_y, duration=3)             # VERY slow drag
pyautogui.mouseUp()                      # Release
time.sleep(0.5)

# Step 3: Copy
pyautogui.hotkey('ctrl', 'c')
time.sleep(0.5)

# Step 4: Read clipboard
copied_text = pyperclip.paste()

print("Copied Text:", repr(copied_text))
print("Length:", len(copied_text))

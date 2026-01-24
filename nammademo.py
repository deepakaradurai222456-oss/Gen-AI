import pyautogui
import time

# SAFETY FIRST
pyautogui.FAILSAFE = True

# Give yourself time
time.sleep(3)

#minimize all windows
pyautogui.hotkey("win","d")
time.sleep(2)

# STEP 1: Open browser (adjust coordinates if needed)
# Example: Chrome icon on taskbar
pyautogui.doubleClick(47, 178)   # <-- CHANGE THIS
time.sleep(3)

# STEP 2: Click on address bar
pyautogui.click(257, 96)     # <-- CHANGE THIS
time.sleep(1)

# STEP 3: Type Google URL
pyautogui.write("https://www.google.com")
pyautogui.press("enter")
time.sleep(5)

# STEP 4: Click on search box
pyautogui.click(492, 480)    # <-- CHANGE THIS
time.sleep(1)

# STEP 5: Type search query
pyautogui.write("Today weather delhi with aqi")
pyautogui.press("enter")
time.sleep(5)

# STEP 6: Click first result
pyautogui.click(376, 988)    # <-- CHANGE THIS
time.sleep(5)

# STEP 8: Take screenshot
screenshot = pyautogui.screenshot()
screenshot.save("weather.png")

#minimize all windows
pyautogui.hotkey("win","d")
time.sleep(2)

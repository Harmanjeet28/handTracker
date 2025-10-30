import pyautogui

# Click
def click():
    pyautogui.click()

# Move cursor
def move_cursor(x, y, screen_width, screen_height):
    screen_x = x / 640 * screen_width
    screen_y = y / 480 * screen_height
    pyautogui.moveTo(screen_x, screen_y)

# Scroll up/down using hand movement
last_hand_y = None

def scroll_hand(y):
    global last_hand_y
    if last_hand_y is None:
        last_hand_y = y
        return

    diff = y - last_hand_y
    if abs(diff) < 5:
        return

    if diff > 0:
        pyautogui.scroll(-50)  # Hand moved down → scroll up
    else:
        pyautogui.scroll(50)   # Hand moved up → scroll down

    last_hand_y = y

import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui
import time

# -----------------------------
# Setup
# -----------------------------
cap = cv2.VideoCapture(0)
cv2.namedWindow("Gesture Control", cv2.WINDOW_NORMAL)

detector = HandDetector(detectionCon=0.7, maxHands=1)
screen_width, screen_height = pyautogui.size()

# -----------------------------
# Smoothing / state
# -----------------------------
last_click = 0
click_delay = 0.5

last_scroll = 0        # for throttled scrolling
scroll_delay = 0.1     # seconds between scrolls

prev_cursor_x, prev_cursor_y = None, None

# -----------------------------
# Main Loop
# -----------------------------
while True:
    ret, img = cap.read()
    if not ret:
        break

    hands, img = detector.findHands(img)
    gesture_text = ""

    if hands:
        hand = hands[0]
        lm = hand["lmList"]

        # -----------------------------
        # 1️⃣ Thumbs Up (Click)
        # -----------------------------
        thumb_up = (
            lm[4][1] < lm[0][1] - 10 and  # thumb tip above wrist
            lm[8][1] > lm[6][1] + 10 and
            lm[12][1] > lm[10][1] + 10 and
            lm[16][1] > lm[14][1] + 10 and
            lm[20][1] > lm[18][1] + 10
        )

        if thumb_up:
            gesture_text = "Thumbs Up (Click)"
            now = time.time()
            if now - last_click > click_delay:
                pyautogui.click()
                last_click = now

        else:
            # -----------------------------
            # Finger Up Checks
            # -----------------------------
            index_up = lm[8][1] < lm[6][1]
            middle_up = lm[12][1] < lm[10][1]
            ring_up = lm[16][1] < lm[14][1]

            now = time.time()

            # -----------------------------
            # Scroll Up: Index + Middle
            # -----------------------------
            if index_up and middle_up and not ring_up:
                if now - last_scroll > scroll_delay:
                    pyautogui.scroll(3)  # scroll up slower
                    last_scroll = now
                gesture_text = "Scrolling Up ↑"

            # -----------------------------
            # Scroll Down: Index + Ring
            # -----------------------------
            elif index_up and ring_up and not middle_up:
                if now - last_scroll > scroll_delay:
                    pyautogui.scroll(-3)  # scroll down slower
                    last_scroll = now
                gesture_text = "Scrolling Down ↓"

            # -----------------------------
            # Cursor: Index Finger Only
            # -----------------------------
            elif index_up:
                x, y = lm[8][0], lm[8][1]
                screen_x = x / 640 * screen_width
                screen_y = y / 480 * screen_height

                # Smooth cursor movement
                if prev_cursor_x is None:
                    prev_cursor_x, prev_cursor_y = screen_x, screen_y
                else:
                    screen_x = prev_cursor_x + (screen_x - prev_cursor_x) * 0.3
                    screen_y = prev_cursor_y + (screen_y - prev_cursor_y) * 0.3
                    prev_cursor_x, prev_cursor_y = screen_x, screen_y

                pyautogui.moveTo(screen_x, screen_y)
                gesture_text = "Index Finger (Cursor)"

    # -----------------------------
    # Display gesture text
    # -----------------------------
    cv2.putText(img, gesture_text, (30, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)

    cv2.imshow("Gesture Control", img)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
Q
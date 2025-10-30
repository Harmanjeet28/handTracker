import cv2
from cvzone.HandTrackingModule import HandDetector
from gestures.thumbs_up import is_thumbs_up
from gestures.index_point import is_index_pointing
from gestures.scroll import is_scroll_gesture
import web_control
import pyautogui
import time

cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8, maxHands=1)
screen_width, screen_height = pyautogui.size()

# Throttling
last_click = 0
click_delay = 0.5

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hands, frame = detector.findHands(frame)

    if hands:
        lm = hands[0]['lmList']

        # Click
        if is_thumbs_up(lm):
            now = time.time()
            if now - last_click > click_delay:
                web_control.click()
                last_click = now

        # Scroll gesture
        elif is_scroll_gesture(lm):
            y = lm[8][1]  # Index finger tip
            web_control.scroll_hand(y)

        # Cursor movement (index finger pointing)
        elif is_index_pointing(lm):
            x, y = lm[8][0], lm[8][1]
            web_control.move_cursor(x, y, screen_width, screen_height)

    cv2.imshow("Gesture Web Control", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

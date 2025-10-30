from cvzone.HandTrackingModule import HandDetector

class HandTracker:
    def __init__(self, maxHands=2, detectionCon=0.7):
        self.detector = HandDetector(maxHands=maxHands, detectionCon=detectionCon)

    def get_hands(self, img):
        hands, img = self.detector.findHands(img)
        return hands, img

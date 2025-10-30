from gestures.index_point import is_index_pointing

def is_scroll_gesture(lm):
    """
    Detects two-finger scroll gesture (index + middle extended)
    """
    # Index extended
    index_extended = lm[8][1] < lm[6][1]
    # Middle extended
    middle_extended = lm[12][1] < lm[10][1]
    # Ring and pinky folded
    ring_folded = lm[16][1] > lm[14][1] + 10
    pinky_folded = lm[20][1] > lm[18][1] + 10
    # Thumb relaxed or folded
    thumb_ok = lm[4][1] > lm[3][1] - 5

    return index_extended and middle_extended and ring_folded and pinky_folded and thumb_ok

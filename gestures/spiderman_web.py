def is_spiderman_web(lm):
    """
    Detects Spiderman Web gesture.
    lm: list of 21 landmarks
    """
    # Index and pinky extended
    index_extended = lm[8][1] < lm[6][1]
    pinky_extended = lm[20][1] < lm[18][1]

    # Middle and ring fingers folded
    middle_folded = lm[12][1] > lm[10][1]
    ring_folded = lm[16][1] > lm[14][1]

    # Thumb extended to the side/up
    thumb_extended = lm[4][0] > lm[3][0]  # for right hand, tip right of IP joint

    if index_extended and pinky_extended and middle_folded and ring_folded and thumb_extended:
        return True
    return False

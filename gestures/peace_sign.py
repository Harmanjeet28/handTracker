def is_peace_sign(lm):
    """
    lm: list of 21 landmark points from cvzone
    Returns True if the hand shows a Peace Sign.
    """
    # Index finger extended
    index_extended = lm[8][1] < lm[6][1]
    # Middle finger extended
    middle_extended = lm[12][1] < lm[10][1]
    # Ring finger folded
    ring_folded = lm[16][1] > lm[14][1]
    # Pinky folded
    pinky_folded = lm[20][1] > lm[18][1]

    # Thumb should be to the side (x-coordinate check)
    # Assuming right hand, thumb tip should be left of index tip
    thumb_left_of_index = lm[4][0] < lm[8][0]

    if index_extended and middle_extended and ring_folded and pinky_folded and thumb_left_of_index:
        return True
    return False

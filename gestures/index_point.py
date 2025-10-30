def is_index_pointing(lm):
    """
    Detects index finger pointing:
    - Index extended
    - All other fingers folded
    """
    index_extended = lm[8][1] < lm[6][1]
    other_fingers_folded = (
        lm[12][1] > lm[10][1] + 10 and
        lm[16][1] > lm[14][1] + 10 and
        lm[20][1] > lm[18][1] + 10 and
        lm[4][1] > lm[3][1] + 5  # Thumb folded or neutral
    )
    return index_extended and other_fingers_folded

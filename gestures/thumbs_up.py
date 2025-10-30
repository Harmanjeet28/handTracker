def is_thumbs_up(lm):
    """
    Thumb up gesture:
    - Thumb extended
    - Other fingers folded
    """
    thumb_extended = lm[4][1] < lm[3][1] and lm[4][1] < lm[0][1] - 10
    fingers_folded = (
        lm[8][1] > lm[6][1] + 10 and
        lm[12][1] > lm[10][1] + 10 and
        lm[16][1] > lm[14][1] + 10 and
        lm[20][1] > lm[18][1] + 10
    )
    return thumb_extended and fingers_folded

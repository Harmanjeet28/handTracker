def is_thumbs_down(lm):
    """
    Detects thumbs-down gesture.
    lm: list of 21 landmarks
    """

    # Thumb pointing downward
    thumb_extended_down = lm[4][1] > lm[3][1] and lm[4][1] > lm[0][1] + 10
    # The +10 ensures tip is well below wrist

    # All other fingers folded (tips below PIP joints by some margin)
    fingers_folded = (
        lm[8][1] > lm[6][1] + 5 and
        lm[12][1] > lm[10][1] + 5 and
        lm[16][1] > lm[14][1] + 5 and
        lm[20][1] > lm[18][1] + 5
    )

    return thumb_extended_down and fingers_folded

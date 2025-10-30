from gestures.index_point import is_index_pointing

def is_scroll_up(lm):
    """
    Scroll up gesture: Index finger pointing above wrist
    """
    return is_index_pointing(lm) and lm[8][1] < lm[0][1]

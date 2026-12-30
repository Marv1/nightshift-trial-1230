def clamp(x, low, high):
    return max(low, min(x, high))


def sign(x):
    return (x > 0) - (x < 0)

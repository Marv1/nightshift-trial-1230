def clamp(x, low, high):
    return max(low, min(x, high))


def sign(x):
    return (x > 0) - (x < 0)


def is_positive(x):
    return x > 0


def is_even(n):
    return n % 2 == 0


def is_odd(n):
    return n % 2 == 1

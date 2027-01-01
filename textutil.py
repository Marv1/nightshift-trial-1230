import string


def slugify(s):
    return s.lower().replace(" ", "-")


def capitalize_words(s):
    return string.capwords(s, " ")

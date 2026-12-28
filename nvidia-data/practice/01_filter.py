"""Keep only numbers from 0 to 100, ignoring missing values."""
def clean(readings):
    valid = []
    for x in readings:
        if x is not None and 0 <= x <= 100:
            valid.append(x)
    return valid

if __name__ == "__main__":
    cases = [(([42, None, 80, -1, 68, 90, 101],), [42, 80, 68, 90]), (([0, 100],), [0, 100]), (([None, -1],), [])]
    for args, expected in cases:
        actual = clean(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("1. Filter readings |", clean(*cases[0][0]), "| 3/3 passed")

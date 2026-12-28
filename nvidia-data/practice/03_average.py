"""Find the mean without counting missing or invalid data."""
def average(values):
    total = count = 0
    for x in values:
        if x is not None and 0 <= x <= 100:
            total += x
            count += 1
    if count == 0:
        return None
    return total / count

if __name__ == "__main__":
    cases = [(([42, None, 80, -1, 68, 90, 101],), 70), (([0, 100],), 50), (([None],), None)]
    for args, expected in cases:
        actual = average(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("3. Average valid readings |", average(*cases[0][0]), "| 3/3 passed")

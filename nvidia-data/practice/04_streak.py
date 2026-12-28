"""Count the longest consecutive run of values at or above the limit."""
def streak(values, limit):
    current = best = 0
    for x in values:
        if x >= limit:
            current += 1
            best = max(best, current)
        else:
            current = 0
    return best

if __name__ == "__main__":
    cases = [(([80, 79, 81, 90, 88, 74], 80), 3), (([80, 80], 80), 2), (([], 80), 0)]
    for args, expected in cases:
        actual = streak(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("4. Longest high streak |", streak(*cases[0][0]), "| 3/3 passed")

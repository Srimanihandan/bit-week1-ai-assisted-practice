"""Count values below 50, from 50 to 79, and at least 80."""
def bands(values):
    low = medium = high = 0
    for x in values:
        if x < 50:
            low += 1
        elif x < 80:
            medium += 1
        else:
            high += 1
    return low, medium, high

if __name__ == "__main__":
    cases = [(([42, 80, 68, 90],), (1, 1, 2)), (([49, 50, 79, 80],), (1, 2, 1)), (([],), (0, 0, 0))]
    for args, expected in cases:
        actual = bands(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("2. Count readings by band |", bands(*cases[0][0]), "| 3/3 passed")

"""Find the fewest packs of sizes 10, 5 and 1 needed for a given quantity."""
def packs(n):
    if n < 0:
        raise ValueError("Negative quantity")
    count = 0
    for size in (10, 5, 1):
        full, n = divmod(n, size)
        count += full
    return count

if __name__ == "__main__":
    cases = [((28,), 6), ((0,), 0), ((15,), 2)]
    for args, expected in cases:
        actual = packs(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("4. Split supply packs |", packs(*cases[0][0]), "| 3/3 passed")

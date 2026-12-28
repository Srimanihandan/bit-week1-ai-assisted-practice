"""Find two different donation positions that meet a target exactly."""
def pair(amounts, target):
    seen = {}
    for i, amount in enumerate(amounts):
        needed = target - amount
        if needed in seen:
            return seen[needed], i
        seen[amount] = i
    return None

if __name__ == "__main__":
    cases = [(([4, 6, 8, 9], 15), (1, 3)), (([5, 5], 10), (0, 1)), (([5], 10), None)]
    for args, expected in cases:
        actual = pair(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("2. Pair donations |", pair(*cases[0][0]), "| 3/3 passed")

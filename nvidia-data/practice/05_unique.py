"""Keep the first appearance of each sensor ID in order."""
def unique(ids):
    seen = set()
    output = []
    for name in ids:
        if name not in seen:
            seen.add(name)
            output.append(name)
    return output

if __name__ == "__main__":
    cases = [((['A1', 'B2', 'A1', 'C3'],), ['A1', 'B2', 'C3']), (([],), []), ((['A', 'A'],), ['A'])]
    for args, expected in cases:
        actual = unique(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("5. Remove duplicate IDs |", unique(*cases[0][0]), "| 3/3 passed")

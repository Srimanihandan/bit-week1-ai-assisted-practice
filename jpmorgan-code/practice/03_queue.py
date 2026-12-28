"""Find the first ticket number that appears only once."""
def first_unique(tickets):
    counts = {}
    for t in tickets:
        counts[t] = counts.get(t, 0) + 1
    for t in tickets:
        if counts[t] == 1:
            return t
    return None

if __name__ == "__main__":
    cases = [(([12, 8, 12, 5],), 8), (([2, 2],), None), (([],), None)]
    for args, expected in cases:
        actual = first_unique(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("3. First unique ticket |", first_unique(*cases[0][0]), "| 3/3 passed")

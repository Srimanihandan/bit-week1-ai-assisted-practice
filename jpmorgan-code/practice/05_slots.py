"""Combine overlapping or touching volunteer shifts into time intervals."""
def merge(shifts):
    result = []
    for start, end in sorted(shifts):
        if start > end:
            raise ValueError("Invalid shift")
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result

if __name__ == "__main__":
    cases = [(([(10, 13), (9, 11), (14, 16)],), [[9, 13], [14, 16]]), (([(2, 4), (4, 6)],), [[2, 6]]), (([],), [])]
    for args, expected in cases:
        actual = merge(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("5. Merge overlapping shifts |", merge(*cases[0][0]), "| 3/3 passed")

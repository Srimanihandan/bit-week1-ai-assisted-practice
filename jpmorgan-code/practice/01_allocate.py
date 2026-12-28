"""Fill requests in order and return the number of kits still needed."""
def unmet(requests, stock):
    if stock < 0:
        raise ValueError("Invalid stock")
    missing = 0
    for n in requests:
        if n < 0:
            raise ValueError("Invalid request")
        supplied = min(stock, n)
        stock -= supplied
        missing += n - supplied
    return missing

if __name__ == "__main__":
    cases = [(([3, 4, 5], 9), 3), (([4, 5], 10), 0), (([3], 0), 3)]
    for args, expected in cases:
        actual = unmet(*args)
        if actual != expected:
            raise AssertionError((args, expected, actual))
    print("1. Allocate school kits |", unmet(*cases[0][0]), "| 3/3 passed")

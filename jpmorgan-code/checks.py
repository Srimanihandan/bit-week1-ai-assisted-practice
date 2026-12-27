from baseline import allocate

cases = [
    ("shortage", [3, 4, 5], 9, ([3, 4, 2], 0, 3)),
    ("exact stock", [2, 3], 5, ([2, 3], 0, 0)),
    ("surplus", [1, 2], 7, ([1, 2], 4, 0)),
    ("no requests", [], 5, ([], 5, 0)),
    ("zero stock", [4, 6], 0, ([0, 0], 0, 10)),
]
for label, requests, stock, expected in cases:
    result = allocate(requests, stock)
    if result != expected:
        raise ValueError((label, result, expected))
    print(f"PASS   {label:16} {result}")
try:
    allocate([-1], 2)
except ValueError as error:
    print("PASS   negative input   " + str(error))
else:
    raise ValueError("Negative input was accepted")
print(f"{len(cases)+1} of {len(cases)+1} cases passed.")

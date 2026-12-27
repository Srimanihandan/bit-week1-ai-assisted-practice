from baseline import analyse

cases = [
    ("sample", [42, None, 80, -1, 68, 90, 101], [4, 3, 70, 90, 2]),
    ("empty input", [], [0, 0, None, None, 0]),
    ("limits", [0, 100], [2, 0, 50, 100, 1]),
    ("all invalid", [None, -1, 101], [0, 3, None, None, 0]),
    ("threshold", [79, 80, 81], [3, 0, 80, 81, 2]),
]
for label, data, expected in cases:
    result = list(analyse(data).values())
    if result != expected:
        raise ValueError((label, result, expected))
    print(f"PASS   {label:16} {result}")
print(f"{len(cases)} of {len(cases)} cases passed.")

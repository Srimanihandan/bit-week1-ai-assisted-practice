"""Restrict sample log filenames to the project directory."""
from pathlib import Path

def inside(folder, name):
    root = folder.resolve()
    path = (root / name).resolve()
    return path != root and root in path.parents

if __name__ == "__main__":
    root = Path("edge_lab")
    cases = [("reading.txt", True), ("logs/day1.txt", True),
             ("../outside.txt", False), ("logs/../../other", False)]
    for name, expected in cases:
        decision = inside(root, name)
        if decision != expected:
            raise ValueError(name)
        print(f"PASS   {name:23} {'inside' if decision else 'outside'}")
    print("4 of 4 sample paths classified correctly.")

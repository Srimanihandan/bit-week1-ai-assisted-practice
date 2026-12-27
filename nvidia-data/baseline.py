"""Five introductory Python exercises using sample sensor readings."""
from statistics import mean

def analyse(readings):
    valid = []
    for value in readings:
        if value is not None and 0 <= value <= 100:
            valid.append(value)
    return {
        "valid count": len(valid),
        "rejected count": len(readings) - len(valid),
        "mean": mean(valid) if valid else None,
        "peak": max(valid, default=None),
        "values at or above 80": sum(x >= 80 for x in valid),
    }

if __name__ == "__main__":
    sample = [42, None, 80, -1, 68, 90, 101]
    print("Sample readings:", sample)
    for name, value in analyse(sample).items():
        print(f"{name:24} {value}")

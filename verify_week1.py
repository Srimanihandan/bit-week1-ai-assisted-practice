"""Test the Week 1 examples with this Python installation."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def execute(file):
    print("\n--", file.relative_to(ROOT), "--", flush=True)
    subprocess.run([sys.executable, "-B", file.name], cwd=file.parent, check=True)

if __name__ == "__main__":
    for name in ("nvidia-data", "jpmorgan-code"):
        folder = ROOT / name
        execute(folder / "baseline.py")
        execute(folder / "checks.py")
        examples = sorted((folder / "practice").glob("[0-9][0-9]_*.py"))
        if len(examples) != 5:
            raise RuntimeError(f"Expected five exercises in {name}")
        for example in examples:
            execute(example)
    for name in ("project_log.py", "paths.py"):
        execute(ROOT / "intel-edge" / name)
    print("\nAll baseline scripts and 10 exercises ran successfully.")

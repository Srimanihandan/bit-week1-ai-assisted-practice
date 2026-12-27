"""Use a temporary lab folder to practise basic file operations."""
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import date
import platform

def run():
    print("Run date:", date.today())
    print("OS:", platform.system(), "| CPU:", platform.machine())
    print("Python:", platform.python_version())
    with TemporaryDirectory() as directory:
        folder = Path(directory) / "edge_lab"
        folder.mkdir()
        print("Created:", folder.name)
        source = folder / "reading.txt"
        source.write_text("sensor=A1\nvalue=27\n", encoding="utf-8")
        print("Files:", [p.name for p in folder.iterdir()])
        fields = source.read_text(encoding="utf-8").splitlines()
        print("Read back:", fields)
        archived = source.rename(folder / "checked.txt")
        print("Renamed to:", archived.name)
        return [folder.is_dir(), fields == ["sensor=A1", "value=27"],
                archived.is_file() and not source.exists()]

if __name__ == "__main__":
    checks = run()
    print("File checks:", sum(checks), "of", len(checks), "passed")
    if not all(checks):
        raise RuntimeError("Check the folder, contents and rename.")

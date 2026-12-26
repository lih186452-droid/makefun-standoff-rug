"""Check that the entry runner copies the artwork to its output path."""

import os
from pathlib import Path
import subprocess
import tempfile


ENTRY_DIR = Path(__file__).resolve().parent
ARTWORK = ENTRY_DIR / "artwork.jpg"


def main():
    with tempfile.TemporaryDirectory() as temporary_directory:
        output_dir = Path(temporary_directory)
        environment = os.environ.copy()
        environment["MAKEFUN_OUTPUT_DIR"] = str(output_dir)
        subprocess.run(
            ["python3", str(ENTRY_DIR / "main.py")],
            check=True,
            cwd=ENTRY_DIR,
            env=environment,
        )

        output_file = output_dir / "entry.png"
        assert output_file.exists(), "entry.png was not created"
        assert output_file.read_bytes() == ARTWORK.read_bytes(), "output differs from artwork.jpg"
        assert output_file.stat().st_size < 1024 * 1024, "output is not under 1 MiB"

    print("OK")


if __name__ == "__main__":
    main()

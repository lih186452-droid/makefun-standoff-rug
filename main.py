"""Copy the make.fun entry artwork to its submission path."""

import os
from pathlib import Path
import shutil


def main():
    entry_dir = Path(__file__).resolve().parent
    artwork = entry_dir / "artwork.jpg"
    if not artwork.is_file():
        raise FileNotFoundError(f"Entry artwork is missing: {artwork}")
    if artwork.stat().st_size == 0:
        raise ValueError(f"Entry artwork is empty: {artwork}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(artwork, output_dir / "entry.png")


if __name__ == "__main__":
    main()

"""Write one short meeting-excuse text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "A wasp and I had a standoff in the stairwell, and I blinked first."


def output_directory() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        name = os.environ.get("OUTPUT_DIR", "/output")
    return Path(name)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()

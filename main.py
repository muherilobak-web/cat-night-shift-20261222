#!/usr/bin/env python3
"""Write the night-shift cat picture to the entry output path.

The artwork ships beside this program as entry.png. Copying its bytes
unchanged keeps every run byte-for-byte identical.
"""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()

    candidates = [Path("/output/entry.png"), Path("output/entry.png")]
    last_error = None
    for destination in candidates:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
            os.chmod(destination, 0o644)
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()

"""Copy the finished one-egg breakfast photo to the output directory.

The entry image (entry.png, shipped beside this script) is copied to
$MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png when that variable
is not set. Pure Python 3 standard library.
"""

import os
import shutil
import sys
from pathlib import Path

MAX_BYTES = 1_048_576


def main() -> int:
    source = Path(__file__).parent / "entry.png"
    if not source.is_file():
        print(f"error: entry image not found: {source}", file=sys.stderr)
        return 1
    size = source.stat().st_size
    if size > MAX_BYTES:
        print(
            f"error: entry image is {size} bytes, over the 1 MiB limit",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(source, dest)
    copied = dest.stat().st_size
    if copied != size:
        print(
            f"error: copied file is {copied} bytes, expected {size}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

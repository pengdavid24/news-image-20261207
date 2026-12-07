#!/usr/bin/env python3
"""news-image-20261207 entry program.

Copies the bundled board image (entry.png, sitting beside this file) to
/output/entry.png. The copy is byte-for-byte, so every run writes exactly
the same bytes. No network access is used.
"""

import hashlib
import shutil
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1

    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        print("bundled entry.png does not start with a PNG signature", file=sys.stderr)
        return 1
    if len(data) > 1024 * 1024:
        print("bundled entry.png exceeds the 1 MiB limit", file=sys.stderr)
        return 1
    # IHDR width/height live at bytes 16..24 of a PNG file.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        print(f"bundled entry.png is {width}x{height}, expected 1024x1024", file=sys.stderr)
        return 1

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)

    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"wrote {target} ({target.stat().st_size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

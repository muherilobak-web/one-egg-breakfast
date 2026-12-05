"""One Egg, One Legendary Breakfast.

Writes the finished breakfast photograph (dish.jpg, stored next to
this program) to the output folder as entry.png, byte for byte.
The image itself lives only in the separate dish.jpg file; this
program holds no image data at all.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dish.jpg")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main():
    if not os.path.isfile(SOURCE):
        print(f"ERROR: source image not found: {SOURCE}", flush=True)
        raise SystemExit(1)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, "entry.png")
    shutil.copyfile(SOURCE, destination)
    expected = os.path.getsize(SOURCE)
    actual = os.path.getsize(destination)
    if actual != expected:
        print(
            f"ERROR: copied file size mismatch: expected {expected} bytes "
            f"from {SOURCE}, got {actual} bytes in {destination}",
            flush=True,
        )
        raise SystemExit(1)
    print(f"Wrote {os.path.abspath(destination)} ({actual} bytes)")


if __name__ == "__main__":
    main()

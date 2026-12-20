"""Copy the cat artwork to /output/entry.png."""

import os
import shutil


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artwork.png")
    size = os.path.getsize(src)
    if not os.path.isfile(src) or not 0 < size <= 1024 * 1024:
        raise ValueError(f"artwork missing or oversized: {size} bytes")
    os.makedirs("/output", exist_ok=True)  # never remove /output itself
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()

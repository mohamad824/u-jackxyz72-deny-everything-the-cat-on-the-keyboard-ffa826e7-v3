"""It Wasn't Me.

Ships the orange-cat artwork that lives beside this script.
"""

import hashlib
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "artwork.png"
DESTINATION = Path("/output/entry.png")
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
CHUNK = 64 * 1024


def digest(path):
    """Stream a SHA-256 so large files never load into memory."""
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            block = stream.read(CHUNK)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def inspect(path):
    """Validate the artwork before it is allowed to travel."""
    if not path.is_file():
        raise FileNotFoundError(f"artwork missing: {path}")
    size = path.stat().st_size
    if size == 0:
        raise ValueError("artwork is empty")
    if size > MAX_BYTES:
        raise ValueError(f"artwork is {size} bytes, over the 1 MiB cap")
    with path.open("rb") as stream:
        header = stream.read(len(PNG_MAGIC))
    if header != PNG_MAGIC:
        raise ValueError("artwork does not start with a PNG signature")
    return size


def deliver(source=SOURCE, destination=DESTINATION):
    """Copy the artwork and prove the copy matches byte for byte."""
    size = inspect(source)
    destination.parent.mkdir(parents=True, exist_ok=True)
    expected = digest(source)
    # Stream the copy in chunks, then re-digest what actually landed.
    with source.open("rb") as reader, destination.open("wb") as writer:
        shutil.copyfileobj(reader, writer, length=CHUNK)
    landed = destination.stat().st_size
    if landed != size:
        raise IOError(f"copy is {landed} bytes, original was {size}")
    if digest(destination) != expected:
        raise IOError("copied file does not match the original")
    return size


def main():
    try:
        size = deliver()
    except (OSError, ValueError) as error:
        print(f"delivery failed: {error}", file=sys.stderr)
        return 1
    print(f"entry.png delivered ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

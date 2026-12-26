"""Wordless standoff: a robot vacuum and one stubborn sock, high noon on the rug."""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
MAX_BYTES = 1024 * 1024


def check_picture(path):
    """The duel only counts if the picture is a whole, gate-sized PNG."""
    data = path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("picture exceeds the 1 MiB gate")
    return len(data)


def main():
    check_picture(PICTURE)
    dest = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, dest)
    print(f"standoff delivered: {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

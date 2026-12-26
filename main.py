#!/usr/bin/env python3
"""Summit of the Cookbook -- a wordless rescue, hauled one crumb at a time.

The gag, in one silent frame: a hamster no bigger than a teacup has decided
that breakfast does not belong on the counter where it fell. Breakfast
belongs on the plate, and the plate -- because somebody stacked the
cookbooks first and asked questions later -- sits at the top of a five-book
tower like a summit cairn with tableware.

So our mountaineer improvises. One thick cookbook becomes a ramp, leaned
against the stack at an angle no safety inspector would sign. A length of
kitchen twine goes over one tiny shoulder and around a croissant roughly
the size of a canoe. A red knitted scarf supplies the mountaineering
credentials. And because no summit attempt is official until it is marked,
a toothpick flying a plain red flag, anchored through a green olive, is
planted in the pastry itself: the flag does not wait for the peak, it
travels with the cargo.

The story reads without a single word. The crumb trail down the ramp says
how far the expedition has come. The squeezed-shut eyes and braced pink
feet say what it costs. The empty plate waiting at the top says why: this
is not theft, it is a rescue, and the rescued party is flaky, golden, and
five times the rescuer's weight.

Deliberately absent: speech, captions, sound effects, and any writing at
all. The cookbooks are plain solid colors with blank spines, the flag
carries no symbol, and the kitchen keeps its labels to itself. The whole
joke has to survive on posture, scale, and one very determined scarf.

This program simply copies the finished picture (entry.png, stored beside
this file in the repository) to entry.png inside the output directory the
grader provides, so the judge sees exactly the frame described above.
"""

import os
import shutil
from pathlib import Path


def summit_picture() -> Path:
    """Locate the expedition photograph next to this script.

    Resolving through __file__ keeps the lookup honest no matter which
    working directory the grader launches us from: the picture travels
    with the code, like the flag travels with the croissant.
    """
    return Path(__file__).resolve().parent / "entry.png"


def check_cargo(source: Path) -> None:
    """Refuse to haul anything the gate would turn away at the summit.

    The sealed scorer accepts a whole PNG of at most 1 MiB, so before the
    climb we weigh the cargo and peek at its first bytes: a real PNG opens
    with the eight-byte signature below. Catching a bloated or truncated
    picture here beats discovering it after the hamster has done all the
    pulling, and it keeps a stray rename from smuggling the wrong format
    onto the plate.
    """
    size = source.stat().st_size
    if size > 1_048_576:
        raise ValueError(f"croissant too heavy for the gate: {size} bytes")
    with source.open("rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        raise ValueError("cargo is not a PNG, whatever its name claims")


def main() -> None:
    source = summit_picture()
    if not source.is_file():
        raise FileNotFoundError(f"missing summit picture: {source}")
    check_cargo(source)

    # The grader names its output folder; /output is the documented home
    # for entry.png when no override is provided.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    destination = out_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"hamster hauled {source.stat().st_size} bytes to {destination}")


if __name__ == "__main__":
    main()

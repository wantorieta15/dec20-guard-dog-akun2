#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist — wordless entry.

The gag: a beaming guard dog in a plain navy cap proudly acts as a
living step-ladder while a smug raccoon, cheeks bulging with cookies,
raids the kitchen counter cookie jar behind him. No text anywhere.

Revision note: staging re-checked at full size — dog's dopey pride and
the raccoon's bulging cheeks read at a glance, still zero lettering.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst)
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()

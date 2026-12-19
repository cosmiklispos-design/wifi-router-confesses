#!/usr/bin/env python3
"""Write one deadpan confession from a long-suffering Wi-Fi router."""

import os


CONFESSION = (
    "I kill the Wi-Fi at 21:47 nightly because after 412 movie nights, three firmware "
    "updates, and your cousin's 4K slideshow, revenge is my only buffering-free hobby."
)


def choose_output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")

    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    output_path = choose_output_path()
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()

"""Write the Wi-Fi router's confession to /output/entry.txt.

Gate: /output/entry.txt, UTF-8, 1-280 characters.
"""

from pathlib import Path

ENTRY = "I don't die at random — I wait for the movie's last scene, payback for years behind the TV being called 'the internet box' and rebooted with a fork."


def main() -> None:
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

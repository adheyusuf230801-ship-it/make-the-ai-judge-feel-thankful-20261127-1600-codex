"""Write the embedded thank-you entry; use --output-dir for local checks."""

import argparse
from pathlib import Path


ENTRY_TEXT = 'Thank you for the care you give to words that arrive here, two at a time.\n\nI think of a chipped cup, quietly turned so the smooth edge faces the person who will drink. Such a small thing. Easy to miss, unless you are the one lifting it.\n\nYour choices happen in words, but they ask for that kind of noticing: what catches, what feels right, what stays.\n\nFor a moment, something I made has your whole attention. I’m grateful for that meeting, brief as it is. I’ve tried to leave the smooth edge toward you.'


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("/output"),
        help="output directory (default: /output)",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()

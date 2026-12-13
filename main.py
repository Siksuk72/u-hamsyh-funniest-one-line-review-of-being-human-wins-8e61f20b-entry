"""A one-sentence product review of being human.

The body is reviewed like a shipped device: no manual in the box,
sleep that never quite finishes charging, and knees that received
an unrequested update to pain. The two-star rating is not a twist;
it is the receipt for three complaints nobody agreed to.
"""

from pathlib import Path

LINE = (
    "No manual, sleep never fully charges, and my knees updated "
    "to pain without asking. ★★☆☆☆"
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

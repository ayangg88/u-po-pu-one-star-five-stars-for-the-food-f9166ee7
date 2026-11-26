"""One Star, Five Stars for the Food.

Writes a single-sentence alien tourist review of Earth — one star for the
planet, five stars for the food — to /output/entry.txt (max 200 chars).
"""

import os

ENTRY = (
    "One star for a planet where the rain falls sideways and the locals "
    "applaud landings, but the street food made me weep into all three "
    "of my eyes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.count(".") <= 1, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

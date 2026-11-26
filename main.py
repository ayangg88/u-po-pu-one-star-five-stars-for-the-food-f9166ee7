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
    # Gate: 1-200 chars, measured both as characters and as UTF-8 bytes,
    # and exactly one sentence (single terminal period, no other terminator).
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert 1 <= len(encoded) <= 200, f"entry UTF-8 length {len(encoded)} out of range"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one trimmed line"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "entry must be one sentence"
    assert not any(ch in ENTRY[:-1] for ch in ".!?"), "entry must have no early terminator"
    # Robust output: create /output if needed, then verify the round-trip.
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        raise RuntimeError(f"cannot create output directory {output_dir}: {exc}") from exc
    assert os.path.isdir(output_dir), f"output path {output_dir} is not a directory"
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    with open(output_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "written entry does not match ENTRY"


if __name__ == "__main__":
    main()

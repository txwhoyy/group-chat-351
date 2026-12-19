"""The one reply that ends any group-chat argument.

The reply replaces opinion-trading with an evidence rule, then breaks
the tension with a concrete, ownable invitation: kopi tubruk for 14
people, Sunday at 7 a.m.
"""

import os

ENTRY = (
    "Claims need a receipt, a timestamp, or a photo. "
    "Opinions get a thumbs-up. "
    "Break it: kopi tubruk for 14, Sunday 7 a.m."
)


def write_entry(output_dir: str) -> str:
    """Write the single-line entry as UTF-8 with world-readable mode."""
    if not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be one non-empty line")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "wb") as handle:
        handle.write((ENTRY + "\n").encode("utf-8"))
    os.chmod(entry_path, 0o644)
    return entry_path


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()

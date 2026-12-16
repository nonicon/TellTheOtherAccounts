"""TellTheOtherAccounts: a 2 A.M. bank text, in the account's own voice.

Writes the single entry line to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when that variable is set, which keeps local verification simple).
Standard library only; no network access and no third-party packages.
"""

import os
from pathlib import Path

# The entry: a formal late-night alert that turns, in its last sentence,
# into the account gossiping about its owner to the other accounts.
ENTRY = (
    "2:17 AM alert: $74.20 for a glow-in-the-dark toilet seat. "
    "Balance: $9.63. I process millions of transactions. "
    "Yours are the ones I tell the other accounts about."
)


def main() -> None:
    """Write the entry text, exactly, with no trailing newline."""
    assert 1 <= len(ENTRY) <= 179, "entry must be 1-179 characters"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

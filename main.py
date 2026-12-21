"""The cat's official statement regarding the fallen object.

No remorse is expressed. Gravity, the other pet, is blamed.
"""

import os
from pathlib import Path

STATEMENT = (
    "I merely tapped it; gravity, your other pet, did the rest — "
    "take it up with physics, I have a nap."
)


def file_statement():
    if not 1 <= len(STATEMENT) <= 280:
        raise ValueError("statement outside the limit")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    record = dest / "entry.txt"
    record.write_text(STATEMENT + "\n", encoding="utf-8")
    reread = record.read_text(encoding="utf-8")
    if reread != STATEMENT + "\n":
        raise ValueError("the record was tampered with")
    print(f"statement filed ({len(STATEMENT)} chars); cat remains unbothered")


if __name__ == "__main__":
    file_statement()

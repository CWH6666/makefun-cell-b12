"""Cell B12

I considered Her Half of the Song and The Fourth Pip. Cell B12 won because
the replay ritual is explicit and one keystroke, Esc, delivers the punchline.

Revision note: I kept I QUIT in capitals and cut the explanation after Esc
so the reader gets to see the resignation disappear.
"""

import os
from pathlib import Path


ENTRY = (
    '"9 to 5" by Dolly Parton. At my first temp job I\'d replay those opening '
    'typewriter clicks, type I QUIT into cell B12 to the beat, then hit Esc.'
)
assert 0 < len(ENTRY) <= 200


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} characters — typed, timed, escaped")


if __name__ == "__main__":
    main()

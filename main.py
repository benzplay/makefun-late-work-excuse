#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters,
one line, a funny excuse for being late to work. Draft angle:
skip the crowded alarm, pillow, and traffic excuses and blame
a household appliance with unexpected civic pride instead:
the fridge hums the national anthem, and the only polite,
half-believable move is to stand respectfully until the end,
as if the law required it. Sayable to a manager with a
straight face, which is exactly why it lands. Stdlib only,
deterministic.
"""

import os

ENTRY = (
    "Sorry I'm late; my fridge started humming the national "
    "anthem, and standing respectfully until it finished felt "
    "legally required."
)
assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert ENTRY.strip()
assert "\n" not in ENTRY
assert "http" not in ENTRY.lower()


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

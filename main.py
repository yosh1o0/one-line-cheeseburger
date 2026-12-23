"""One-line recipe for a classic fast-food style cheeseburger.

Draft candidates:
1. Grill a beef patty, add cheese, and put it in a bun with pickles and sauce.
2. Smash a thin beef patty until the edges go lacy, melt American cheese over it, and stack it on a toasted bun.
3. Thin patty, American cheese, pickles, diced onion, ketchup, mustard, toasted bun, done.

The second candidate sounds tastiest, but it is missing the classic
toppings from the third, so the revision will merge them.

Revision: the draft had the smashed patty and cheese but none of the
signature fast-food toppings, so it could describe any burger. The final
line compresses the smash into "lacy-edged", adds salting, and spends the
saved characters on pickles, diced onion, ketchup and mustard, which is
the exact combination that makes it taste like the classic.
"""

import os
from pathlib import Path

LINE = (
    "Smash a thin beef patty lacy-edged, salt it, melt American cheese "
    "over it, and stack on a toasted bun with pickles, diced onion, "
    "ketchup and mustard."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

"""One-Line Office Joke Laugh-Off entry.

Writes one short office-life joke to /output/entry.txt.
"""

import os

JOKE = "I promoted the empty cubicle to manager; it approved my leave before I asked."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()

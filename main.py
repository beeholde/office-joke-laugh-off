"""One-Line Office Joke Laugh-Off entry.

Writes one short office-life joke to /output/entry.txt.
"""

import os

JOKE = "My train is late so often, the conductor now apologises to me by name."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()

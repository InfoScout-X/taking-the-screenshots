"""Your Phone at 3%: A One-Line Comedy Contest.

Gate: /output/entry.txt, UTF-8, 1-140 characters.
"""

import os

ENTRY = "At 3% I have seen things: 47 open tabs, your ex's profile twice, and no charger in sight; I'm taking the screenshots with me."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: specific browsing shame (47 tabs, the ex twice) makes the final threat feel earned rather than generic.

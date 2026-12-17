"""One line: the excuse your umbrella gave for vanishing in the rain.

The umbrella talks like a wronged partner, not an object: it
remembers being left in a taxi, and this time it left first. The
twist has to be concrete (a hallway, a stranger, staying dry) and
fit the 280-character gate; the winner goes to entry.txt.
"""
import os
from pathlib import Path

CANDIDATES = [
    "Sorry, I panicked: last rain you left me in a taxi, so this "
    "time I left first. We're even, and I'm dry in a stranger's "
    "hallway.",
    "I didn't vanish, I retired mid-shift: one gust turned me "
    "inside out in front of a bus stop, and a lady has dignity.",
    "You only remember me when it rains, so I found someone who "
    "checks the forecast. His name is Greg and he owns a stand.",
    "My ribs are bent, my strap is gone, and you still lent me "
    "to your cousin. I am not missing, I am in witness protection.",
]


def score(line):
    points = 0
    if ":" in line:
        points += 2  # excuse first, punchline after the colon
    if "taxi" in line or "hallway" in line:
        points += 3  # umbrella-specific places, not generic rain
    if 100 <= len(line) <= 180:
        points += 2  # one line, but room for the revenge twist
    if line.startswith(("Sorry", "I didn't", "You only")):
        points += 1  # the umbrella is defending itself
    return points


def main():
    valid = [line for line in CANDIDATES if 1 <= len(line) <= 280]
    assert valid, "every candidate broke the 280-character gate"
    winner = max(valid, key=score)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(winner)


if __name__ == "__main__":
    main()

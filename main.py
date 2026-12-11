"""Phone Dies at 1% — one-line entry.

The last 1% outlasts everything, then dies the second salvation
arrives — and the user plugged the charger in backwards. Two beats,
twist in the second half, exact numbers (47 minutes, 12 texts), one
concrete artifact (the charger), 112 chars. Gate is 1-140 chars.

The 47 minutes / 12 texts count is the spine: the 1% is generous
with everything except the ending.
"""

import os

LINE = "The last 1% lasted 47 minutes, through 12 goodbye texts, and died the second I plugged the charger in backwards."


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

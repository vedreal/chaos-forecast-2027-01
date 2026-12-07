"""The 2027 Chaos Forecast — one-line entry.

Writes a single forecast line (at most 140 characters) to /output/entry.txt.
The line: a record-high stock market on the same morning 40,000 people
queue for unemployment checks in Ohio — the chaos of the 2027 economic
crisis as one photographable contrast.
"""

import os

FORECAST = (
    "In 2027 the stock market hits a record high the same morning "
    "40,000 people queue for unemployment checks in Ohio."
)


def main() -> None:
    assert 1 <= len(FORECAST) <= 140, "forecast must fit the 140-character gate"
    assert FORECAST.strip() == FORECAST, "no leading/trailing whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")


if __name__ == "__main__":
    main()

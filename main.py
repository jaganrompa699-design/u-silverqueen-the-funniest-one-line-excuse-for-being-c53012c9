#!/usr/bin/env python3
"""Write one short excuse for being late to /output/entry.txt.

Candidates considered (judged on wit, believability, specific voice,
and readability at a glance):
- alarm negotiation / cat on keys / coffee needing coffee: funny but generic
- GPS "recalculating" until disappointed: specific, modern
- neighbor weather-report trap: human and believable
- bus arriving on time as a betrayal: strongest twist on first read
"""
import os

# Revised choice: the bus line wins on first read -- it inverts the usual
# "the bus was late" template, stays believable enough to actually send
# (it even gives an ETA), and the closing word lands the joke.
EXCUSE = (
    "Running 10 minutes late \u2014 my bus arrived on time for once, "
    "and I wasn't emotionally prepared for that betrayal."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    assert EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()

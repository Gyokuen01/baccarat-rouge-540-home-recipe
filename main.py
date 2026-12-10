#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe (make.fun entry).

Writes one short DIY recipe to /output/entry.txt: an original
inspired-by blend that recreates the Baccarat Rouge 540 scent at home
from its public notes - saffron and jasmine on top, amberwood and
ambergris in the heart, fir balsam, cedar, sugar cane, ambroxan and
oakmoss in the base. The recipe gives the materials and where to find
them, proportions in drops, the order the blend is put together, a
dilution down to a wearable 18% eau de parfum, a 3-week maceration,
and plain notes on wearing and storing it.

The output is a fixed text (999 characters, UTF-8), so every run
produces byte-identical output.
"""

import os

ENTRY = """ROUGE 540 AT HOME \u2014 10 ml eau de parfum, 18%

CONCENTRATE \u2014 in a 10 ml amber bottle, in this order (1 drop \u2248 0.05 ml): 8 drops ambroxan 10% (the ambergris note), 6 drops amberwood, 5 drops cedarwood, 4 drops fir balsam, 4 drops oakmoss absolute 10%, 4 drops jasmine absolute, 3 drops saffron tincture (threads soaked 1 week in 5 ml alcohol), 2 drops benzoin resinoid for the sugar-cane sweetness. Swirl \u2014 36 drops \u2248 1.8 ml.

DILUTE \u2014 top up to 10 ml with perfumer's alcohol; shake 30 seconds.

MACERATE \u2014 rest 3 weeks in a cool dark cupboard, shaking every 2\u20133 days, until the saffron-amber spine softens and the sugared warmth blooms; if sharp, rest one more week.

WEAR & STORE \u2014 1\u20132 sprays on pulse points; it dries down to the warm amber-sugar skin scent BR540 is known for. Patch-test first (oakmoss, jasmine can irritate). Keep out of light and heat; use within 12 months.

FIND IT \u2014 saffron in any spice aisle; the rest from perfumery suppliers (Perfumer's Apprentice, Eden Botanicals, Etsy)."""


def validate(text):
    """Fail loudly if the entry would fail the sealed gate: /output/entry.txt
    must be UTF-8 text of 1 to 1000 characters, not only white space."""
    text.encode("utf-8")  # raises on non-UTF-8 content
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} characters, gate needs 1-1000")
    if not text.strip():
        raise SystemExit("entry is only white space, gate needs real text")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

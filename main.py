#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Libre recipe for one bottle.

Design notes
------------
The judged text is a single beginner recipe that fits the gate's
800-character limit while still being a formula a first-time maker can
actually weigh out at a kitchen table:

* Every material named in the brief appears, grouped the way Libre's
  public notes are usually described: lavender, mandarin, blackcurrant
  and petitgrain on top; orange blossom and jasmine in the heart (with
  the lavender deliberately bridging top and heart, as it does in the
  reference scent); musk, vanilla, cedar and ambergris in the base.
* Amounts are in grams for one small 20.00 g bottle and use round
  0.10 g steps, so a cheap 0.01 g kitchen scale can measure every line
  without drop-counting or guesswork. The fragrance oils total exactly
  3.00 g against 17.00 g of perfumer's alcohol, a straightforward 15%
  parfum strength that smells present without being harsh.
* Costly or impractical materials are specified in the form a beginner
  can really buy: blackcurrant bud, jasmine and vanilla as ready-made
  10% dilutions, and ambergris as ambergris-style ambroxan (10%),
  since real ambergris is rare, expensive and ethically fraught.
  White musk is a fragrance oil, the normal home-perfumery source.
* The method is three kitchen steps: weigh base, heart, then top into
  the bottle, add alcohol and shake; macerate a fortnight in the dark
  with a daily shake; rest and test on paper before skin. One clear
  patch-test note closes the recipe, with a plain stop rule.

The blend is an original inspired-by interpretation built only from
the public note list, not the proprietary formula.

The program itself is deliberately trivial and deterministic: pure
standard library, no input, no randomness, no network. It writes the
fixed recipe text to ``entry.txt`` inside ``$OUTPUT_DIR`` (default
``/output``), creating the directory if needed, so two runs always
produce byte-identical output.
"""

import os

ENTRY = """Kitchen Libre, inspired-by original - 20.00g, one 30ml spray bottle
Weigh on a 0.01g scale (oils 3.00g = 15% parfum).
TOP: lavender oil 0.60g; mandarin oil 0.40g; blackcurrant bud absolute (10%) 0.10g; petitgrain oil 0.20g
HEART: orange blossom (neroli) oil 0.40g; jasmine absolute (10%) 0.30g (lavender bridges both)
BASE: white musk oil 0.40g; vanilla absolute (10%) 0.30g; cedarwood oil 0.20g; ambergris-style ambroxan (10%) 0.10g
Perfumer's alcohol (95%): 17.00g
1) Add base, heart, then top to a clean, dry glass bottle; swirl, add alcohol, cap, shake 30 sec. Label with the date.
2) Macerate 14 days cool/dark, shaking daily. Rest 2 days; test on paper, wait another week if sharp.
Patch test: dab inside one elbow, wait 24h; do not wear if red, itchy or burning. Keep from eyes and flames.
"""


def main() -> None:
    """Write the fixed recipe to $OUTPUT_DIR/entry.txt (default /output)."""
    assert 1 <= len(ENTRY) <= 800, "entry must fit the 800-character gate"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

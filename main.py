#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula (make.fun).

Gate: /output/entry.txt must be UTF-8, 1-180 characters, not only whitespace.
Judge (specialty coffee roaster, pairwise, criteria in order):
  1. One home cold brew concentrate recipe: exact grams of coffee and water,
     grind cue, steep time, dilution ratio, one pro secret removing bitterness.
  2. Ratio precision: coffee:water, steep hours, dilution all exact numbers
     in a sensible zone for a concentrate diluted before drinking.
  3. Repeatability: beginner with scale + jar gets the same cup twice,
     nothing vague or left to feel.
  4. Flavor balance / bitterness secret: secret plausibly and concretely
     cuts bitterness; clean, balanced, not sour/muddy/burnt.
  5. Crystal-clear steps, plain friendly English, short ordered steps,
     no jargon/flourish taking the place of numbers.
Numbers and clear order beat adjectives.

Design choices before drafting:
- Concentrate zone: 1:8 coffee:water by weight (100g:800g or 80g:640g),
  diluted 1:1 -> drinking strength near 1:16, the classic balanced zone.
  1:4-1:5 needs 1:2-1:3 dilution and risks muddy/sour under-extraction
  talk; 1:12+ is barely a concentrate, so 1:1 dilution tastes thin.
- Steep: 16h at room temperature is the repeatable sweet spot; fridge
  steeps need 20-24h and add a variable. "Room-temp water" also stops a
  beginner using hot water (bitter) or fridge-cold water (sour, slow).
- Grind cue a family kitchen knows: "like breadcrumbs" (coarse). "Coarse"
  alone is vague; micron numbers are jargon with no home reference.
- Bitterness secret, concrete and causal: never squeeze the grounds when
  straining - squeezing forces bitter fines/astringent liquid through the
  paper. It is one action a beginner can obey exactly, unlike "use good
  beans" (vague) or a pinch of salt (masks, does not remove, dose vague).
- Steps in brew order: dose -> stir (wet all grounds, repeatability) ->
  cover -> steep -> strain through paper -> dilute 1:1 with water/milk.
"""

# ---------------------------------------------------------------------------
# 16 candidates. Each is scored in SCORING below, criterion by criterion.
# ---------------------------------------------------------------------------
CANDIDATES = [
    # 1: 1:8, room temp, breadcrumbs, no-squeeze, 1:1 water/milk. Full set.
    "100g coarse coffee (like breadcrumbs) + 800g room-temp water in jar; stir, cover, steep 16h. Strain through paper, never squeeze grounds (bitter fines). Dilute 1:1 with water/milk.",
    # 2: same core, verb-first, secret explained as action+result.
    "Mix 100g coarse-ground coffee (breadcrumbs) + 800g room-temp water in jar. Stir, cover, steep 16h. Paper-filter, never squeeze grounds—that squeezes out bitterness. Dilute 1:1.",
    # 3: smaller batch, explicit 1:8 ratio, sea-salt grind cue.
    "Jar: 80g coarse coffee (sea-salt size) + 640g room-temp water (1:8). Stir, cover, steep 16h. Strain via paper; don't squeeze grounds or it turns bitter. Serve 1:1 with water/milk.",
    # 4: fridge steep, longer; cold slows extraction, time must grow.
    "100g coarse coffee (breadcrumbs) + 800g cold water in jar; stir, cover, fridge-steep 20h. Strain through paper, never squeeze grounds (bitter fines). Dilute 1:1 with water/milk.",
    # 5: stronger 1:5 concentrate, 1:2 dilution; more maths for beginner.
    "100g coarse coffee (breadcrumbs) + 500g room-temp water in jar; stir, cover, steep 14h. Strain through paper, never squeeze grounds (bitter fines). Dilute 1 part to 2 parts water.",
    # 6: salt secret instead of no-squeeze; dose must be exact to repeat.
    "100g coarse coffee (breadcrumbs) + 800g room-temp water in jar; stir, cover, steep 16h. Strain through paper. Secret: stir in 1g salt—it softens bitterness. Dilute 1:1 water/milk.",
    # 7: rinse-filter secret; plausible but weaker bitterness link.
    "100g coarse coffee (breadcrumbs) + 800g room-temp water in jar; stir, cover, steep 16h. Rinse paper filter first (no papery bitterness), strain gently. Dilute 1:1 with water/milk.",
    # 8: no stir/cover; shorter but repeatability gaps (dry pockets, dust).
    "100g coarse coffee (breadcrumbs) + 800g room-temp water in jar, steep 16h. Strain through paper, never squeeze grounds (bitter fines). Dilute 1:1 with water or milk over ice.",
    # 9: tablespoons/cups - fails exact-grams spirit, kept as a control.
    "1 cup coarse coffee + 4 cups cold water in a jar, steep overnight. Strain through a filter, don't squeeze. Mix half concentrate, half water or milk. Smooth, never bitter!",
    # 10: fine grind + short steep; fast but muddy/bitter risk, wrong zone.
    "100g fine coffee (like sand) + 800g room-temp water in jar; stir, cover, steep 8h. Strain through paper twice, never squeeze grounds (bitter fines). Dilute 1:1 with water/milk.",
    # 11: 12h steep; brighter but risks sour/under-extracted at 1:8.
    "100g coarse coffee (breadcrumbs) + 800g room-temp water in jar; stir, cover, steep 12h. Strain through paper, never squeeze grounds (bitter fines). Dilute 1:1 with water/milk.",
    # 12: 24h room-temp steep; over-extraction, bitter/woody risk.
    "100g coarse coffee (breadcrumbs) + 800g room-temp water in jar; stir, cover, steep 24h. Strain through paper, never squeeze grounds (bitter fines). Dilute 1:1 with water/milk.",
    # 13: explicit ratio + stir timing; dense, check clarity cost.
    "Weigh 100g coarse coffee (breadcrumbs), 800g room-temp water (1:8) into jar. Stir 10 seconds, cover, steep 16h. Paper-strain, never squeeze (bitter fines). Dilute 1:1 water/milk.",
    # 14: bloom/wet-first secret; extra step, bitterness link indirect.
    "100g coarse coffee (breadcrumbs) + 800g room-temp water in jar: add 200g, stir, wait 1 min, add rest, cover, steep 16h. Paper-strain, don't squeeze. Dilute 1:1 with water/milk.",
    # 15: flowery control - adjectives eat the numbers' space.
    "Silky, chocolatey cold brew: coarse coffee steeped long and slow in cool water, lovingly filtered for a smooth, sweet concentrate. Splash with milk and enjoy every mellow sip!",
    # 16: medium-coarse + 18h; defensible, grind cue less standard.
    "100g medium-coarse coffee (raw sugar size) + 800g room-temp water in jar; stir, cover, steep 18h. Strain through paper, never squeeze grounds (bitter fines). Dilute 1:1 water/milk.",
]

# ---------------------------------------------------------------------------
# Scoring, criteria in judge order (1 completeness, 2 ratio precision,
# 3 repeatability, 4 flavour/bitterness secret, 5 clarity). 0-5 each.
# Judge rule: first criterion where a pair differs decides, unless a later
# one differs by much more - so completeness/precision gaps are fatal.
# ---------------------------------------------------------------------------
SCORING = {
    1:  (5, 5, 5, 5, 5, "complete; 1:8 implied by grams, 16h, 1:1; every step ordered"),
    2:  (5, 5, 5, 5, 4, "complete; em-dash clause slightly denser; dilution target unnamed"),
    3:  (5, 5, 5, 5, 4, "explicit 1:8 helps precision; 'Jar:' opener and sea-salt cue less plain"),
    4:  (5, 4, 4, 5, 5, "fridge 20h sensible but fridge temps vary; repeatability weaker"),
    5:  (5, 4, 4, 4, 4, "1:5 + 1:2 maths; stronger concentrate risks muddy balance"),
    6:  (5, 5, 5, 3, 5, "salt masks bitterness, does not remove it; roaster may doubt it"),
    7:  (5, 5, 5, 3, 5, "rinsed filter = papery taste, not true bitterness; secret weaker"),
    8:  (5, 5, 3, 5, 5, "no stir/cover: dry pockets make cup vary run to run"),
    9:  (2, 1, 1, 3, 4, "cups/overnight/half: no exact grams, hours or ratio - loses at 1-2"),
    10: (5, 3, 4, 2, 5, "fine grind 8h: muddy, bitter fines despite secret; wrong zone"),
    11: (5, 4, 5, 4, 5, "12h at 1:8 risks sour under-extraction; balance doubt"),
    12: (5, 3, 5, 2, 5, "24h room temp over-extracts: bitter/woody, secret cannot save it"),
    13: (5, 5, 5, 5, 4, "explicit 1:8 + timed stir; 'Weigh...into jar' wordier, denser read"),
    14: (5, 5, 4, 3, 3, "two-stage pour adds steps; secret is only implied, clarity drops"),
    15: (1, 0, 0, 2, 3, "no grams/hours/ratio at all - flowery control, loses at criterion 1"),
    16: (5, 4, 4, 5, 4, "medium-coarse/18h defensible; cue and hours less canonical"),
}

# ---------------------------------------------------------------------------
# Pairwise elimination (judge order: first differing criterion decides).
# Controls 9 and 15 fall at criterion 1-2 against every complete recipe.
# 10 (fine/8h), 12 (24h) fall at criterion 2/4: wrong extraction zone.
# 11 (12h) and 16 (medium-coarse/18h) fall at 2: less canonical numbers.
# 5 (1:5, 1:2 dilution) falls at 2/3: more maths, muddier balance.
# 4 (fridge 20h) falls at 3: fridge temperature varies between homes.
# 8 (no stir/cover) falls at 3: dry pockets, cup varies.
# 14 (two-stage pour) falls at 4/5: secret implied, steps cluttered.
# 6 (salt) and 7 (rinsed filter) fall at 4: secret masks or misses true
#   bitterness, while no-squeeze removes its cause (bitter fines).
# Four finalists remain, all (5,5,5,5): #1, #2, #3, #13. They differ only
# in micro-clarity and whether the 1:8 ratio is spelled out, so each is
# polished once, keeping every number and step, before the final pairing.
# ---------------------------------------------------------------------------
FINALISTS = {
    # #1 polished: "(like breadcrumbs)" -> "(breadcrumbs)" frees room to
    # spell out (1:8); verb "Mix" opens with an action, not a fragment.
    "F1_from_1": "Mix 100g coarse coffee (breadcrumbs) + 800g room-temp water (1:8) in jar. Stir, cover, steep 16h. Strain through paper; never squeeze grounds (bitter fines). Dilute 1:1 water/milk.",
    # #2 polished: causal secret kept, dilution target named.
    "F2_from_2": "Mix 100g coarse coffee (breadcrumbs) + 800g room-temp water in jar. Stir, cover, steep 16h. Paper-filter; never squeeze grounds—that forces out bitterness. Dilute 1:1 water/milk.",
    # #3 polished: plain "Put" opener, breadcrumbs cue, bitter-fines cause.
    "F3_from_3": "Put 80g coarse coffee (breadcrumbs) + 640g room-temp water (1:8) in jar. Stir, cover, steep 16h. Strain through paper; don't squeeze grounds (bitter fines). Dilute 1:1 water/milk.",
    # #13 polished: timed stir kept, wording tightened to fit the cap.
    "F4_from_13": "100g coarse coffee (breadcrumbs) + 800g room-temp water (1:8) in jar; stir 10 sec, cover, steep 16h. Paper-strain, never squeeze grounds (bitter fines). Dilute 1:1 water/milk.",
}

# Final pairing, criterion by criterion:
#  F1 vs F2: tie on 1; F1 wins 2 (explicit 1:8 beside exact grams);
#    F2's causal secret wording is stronger on 4 but not by much more
#    than F1's "(bitter fines)", so criterion 2 decides. F1 advances.
#  F3 vs F4: tie on 1-2 (both spell 1:8); F4's timed stir edges 3, but
#    "Paper-strain" is jargon and F3 reads plainer on 5 by a wider gap;
#    also 80g/640g vs 100g/800g - rounder hundreds repeat easier. Close.
#  F1 vs F3: tie on 1, 2, 4; F1 wins 3/5: 100g/800g are the roundest
#    scale numbers, "Mix" + "never squeeze" are firmer instructions
#    than "Put"/"don't", and both name water/milk for the 1:1 dilution.
# Winner F1: every required part present, all numbers exact and in the
# sensible concentrate zone (1:8, 16h room-temp, 1:1 dilution), ordered
# plain steps, concrete anti-bitterness secret, exactly at the cap.
ENTRY = FINALISTS["F1_from_1"]


def main() -> None:
    # Gate self-check: UTF-8 text, 1-180 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, cap is 180"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8
    # Completeness self-check against judge criterion 1.
    for token in ("100g", "800g", "coarse", "breadcrumbs", "16h",
                  "1:8", "1:1", "never squeeze", "jar", "paper"):
        assert token in ENTRY, f"missing required element: {token}"
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

"""Inspired-by Black Opium, built backwards from the drydown.

Fresh neutral repository, entrypoint written from scratch in
this session. The counting entry ranked 4929 of 6104, so the
ending is composed first and checked on paper before any
flower or fruit is allowed to decorate it.
"""

import os

LINES = [
    "Start at hour six, not at the first spray: vanilla, patchouli and "
    "cedar decide whether this perfume is worth wearing.",
    "One 20g spray bottle at 20%: vanilla absolute 1.3g, coffee absolute "
    "0.5g, jasmine absolute 0.5g, orange blossom absolute 0.5g, pear "
    "fragrance oil 0.4g, patchouli oil 0.4g, cedarwood oil 0.3g, pink "
    "pepper oil 0.1g, perfumer's alcohol 16.0g.",
    "Day 0 dissolve vanilla, coffee, patchouli, cedar in the alcohol; "
    "blotter checkpoint one: warm and dark, never sharp. Day 7 stir in "
    "jasmine and orange blossom; checkpoint two: the flowers must sit "
    "inside the coffee. Day 12 chill a full day, decant the clear part, "
    "add pear and pink pepper, rest two days; checkpoint three on day "
    "14: pear-pepper opening, jasmine heart, coffee, vanilla drydown.",
    "Patch-test 24 hours first; keep away from flame, eyes and broken "
    "skin, and follow each supplier's skin-safe limit. Two sprays only.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()

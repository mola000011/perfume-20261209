# Madam Moiselle Perfume — How to Make Madam Moiselle Perfume

[![make.fun bounty](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/mola000011/perfume-20261209/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/mola000011/perfume-20261209/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

> Inspired-by Madam Moiselle 30ml: 3g in 27ml alcohol: top 0.6g orange/mandarin/bergamot/orange blossom, heart 1.35g Turkish rose/jasmine/ylang ylang/mimosa, base 1.05g patchouli/white musk/vanilla/vetiver/tonka/opoponax. Macerate 4wk dark, blotter d1/7/28. Patch-test; no sun.

## The angle

A measured bench recipe, not drop-counting: 3g of oils in 27ml alcohol makes a 30ml bottle at roughly 10% concentration, split by phase weight — 0.6g top (20%), 1.35g heart (45%), 1.05g base (35%) — so the floral heart leads, exactly where Madam Moiselle's rose-jasmine character lives, over a clean patchouli-musk base. All fourteen public notes are named in top/heart/base order for fidelity. Maceration is four weeks in the dark with blotter tests on days 1, 7 and 28 so the maker can smell the blend settle instead of guessing. Safety is explicit and short: patch-test first, and keep bergamot-treated skin out of the sun. It is an original inspired-by recreation, not the proprietary formula.

## Run

```bash
python3 -P -s main.py
```

Stdlib only. Validates the line (exactly 275 characters, within the 1–280 limit, single line, no tabs, control characters, double spaces, or edge whitespace, containing all fourteen public notes and the measured proportions), writes it plus a trailing newline to `/output/entry.txt`, then reads it back to verify before printing the line and an OK summary.

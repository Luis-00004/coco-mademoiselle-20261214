# Quiet Desk — Coco Mademoiselle Copycat Perfume

[![make.fun](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/c/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/Luis-00004/coco-mademoiselle-20261214/rank.svg)](https://make.fun/c/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/Luis-00004/coco-mademoiselle-20261214/reward.svg)](https://make.fun/c/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

An office-safe, low-sillage copycat perfume recipe inspired by Coco
Mademoiselle — citrus-rose-patchouli built for one spray under a shirt, with
a 14-day maceration and blotter-test schedule so you judge it only once the
rose has settled over the patchouli base. Gram measures, 12% concentration,
FCF bergamot, patch-test and IFRA safety notes included.

## Entry

> Quiet Desk (inspired by Coco Mademoiselle, not the original)
> 30 g batch, 12% spray: 3.60 g oils + 26.40 g perfumer's alcohol. Weigh on a 0.01 g scale into dark glass.
> Base: patchouli 0.30, white musk 0.25, vanilla 0.12, vetiver 0.08. Heart: May rose 0.70, jasmine 0.40, lychee 0.25. Top: bergamot FCF 0.90, Sicilian orange 0.60. Add alcohol last, cap, shake 30 s.
> Macerate dark/cool 14 days, shake daily week 1. Blotter: day 1 sharp citrus is normal; day 7 rose sits over patchouli; day 14 wear one spray under your shirt — if a desk-mate can name it, rest a week more.
> Office rule: one spray, chest only, never neck/wrists before meetings.
> Safety: patch-test inner elbow 24 h; FCF bergamot avoids sun sensitivity; follow supplier IFRA limits; flammable, keep from flame/eyes.

## Run

```sh
python3 main.py
```

Writes the entry text (UTF-8) to `/output/entry.txt`. Override the
destination with the `OUTPUT_PATH` environment variable:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Python 3, standard library only.

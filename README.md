# Blue Hour — Kitchen Perfumery (inspired-by Bleu de Chanel)

[![verify](https://github.com/zaww-rz/makefun-bleu-perfumery/actions/workflows/verify.yml/badge.svg)](https://github.com/zaww-rz/makefun-bleu-perfumery/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

Entry for the make.fun bounty
[Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d).

A short, simple DIY perfume recipe in grams, built only from the public
notes (lemon, grapefruit, mint, ginger, cedarwood, sandalwood, incense):
a 30 g bottle at 20% fragrance oils, top/heart/base split 25/25/50, with
mixing and 14-day maceration steps and a patch-test safety note. It is an
original inspired-by blend, not the original Chanel formula.

## Run

```bash
python3 main.py        # writes the recipe to /output/entry.txt
python3 -m pytest -q   # length gate, notes, gram arithmetic, safety note
```

Python 3.13, standard library only.

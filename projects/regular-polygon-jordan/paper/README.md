# A four-piece lower bound for Jordan dissections of regular polygons

**tara-sooo** · 27 December 2026 · Research manuscript

[PDF](regular-polygon-jordan.pdf) · [LaTeX](main.tex) · [日本語解説](../README.ja.md) · [Formal theorem](../lean/RegularJordan/CoreJordanFour.lean)

Section 4 explains why independently approximating three pieces can lose the exact fit and how a simultaneous redrawing avoids that problem. Sections 5–7 give a finite proof of the remaining cases. The two diagrams are drawn in TikZ in the source.

## Recompute the table

Run these commands here with Python 3.10 or later. Both scripts use the standard library.

```sh
python3 check.py
python3 compare.py
```

[check.py](check.py) starts with the bound $m+n\leq 22$ and the arithmetic and geometric constraints proved in the paper. It reads no data files. It generates the candidate rows, the two circular words, and all pairings left by the colour constraints. A matching for which the star test fails raises an exception. [counts.txt](counts.txt) gives the expected output. The last three columns assign a matching to the first obstructing triangle side in word order.

[compare.py](compare.py) separately checks that output and compares each multiset with the explicit [Lean lists](../lean/CurvedJ3/SmallLedgers.lean). For this comparison it maps $(r,v,p',q',w)$ to $(r,v,w,p'+q')$ and checks the signed equation for the two virtual columns. Repeated rows are retained. This extra comparison requires the repository layout and can also be run with `make check`.

The formal route to the final contradiction uses additional restrictions on the rim words, followed by the measured side argument. The Lean proof has no dependency on either Python script. The enumerated matchings are necessary combinatorial possibilities and need not be realizable as dissections.

## Typeset the manuscript

Use a recent TeX Live with pdfLaTeX, AMS-LaTeX, geometry, booktabs, microtype, TikZ, fancyhdr and hyperref. Run `make pdf` in this directory. This produces [regular-polygon-jordan.pdf](regular-polygon-jordan.pdf) after three passes. Alternatively run the following command three times.

```sh
pdflatex -halt-on-error -interaction=nonstopmode -jobname=regular-polygon-jordan main.tex
```

`make` runs the checks and builds the PDF. `make clean` removes the auxiliary files. The [paper workflow](../../../.github/workflows/regular-polygon-paper.yml) repeats both checks on changes to this directory or the Lean tables. The Makefile fixes the PDF timestamp. Fonts, pagination and file hashes can vary by TeX distribution.

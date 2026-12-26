# Regular polygons and Jordan pieces

**Theorem.** Two equal-area regular polygons with different numbers of sides require at least four closed Jordan pieces. Each piece moves by an arbitrary independent isometry. Both covers are exact and interiors are pairwise disjoint in each placement.

[Statement](lean/RegularJordan/JordanReduction.lean) · [Proof](lean/RegularJordan/CoreJordanFour.lean) · [Expanded check](lean/CoreCheck.lean)

## Lean 4.32.2

From the repository root, with Elan and Python 3.10 or later installed, run

```sh
cd projects/regular-polygon-jordan/lean
lake exe cache get
python3 tools/verify.py
```

The shorter target for the theorem alone is `lake build +RegularJordan.CoreJordanFour`. The full check also imports the statement with the exact covers and individual motions written out. The [shared geometric library](../../packages/curved-dudeney) is a local Lake dependency.

The [original verification](https://github.com/tara-sooo/math/actions/runs/51965607142/job/160668540319) used the [original package](https://github.com/tara-sooo/math/tree/d421f168518111df6f6c8a682bb48e49b2d569f1/research/regular-polygon-jordan-lean). Its [axiom report](lean/audit/CORE-J3-axioms.txt) is retained for comparison. The polygonal theorem is ported from [the regular polygon dissection project](lean/vendor/regular-polygon-dissection/PORT.md). See the [licence records](lean/audit/DEPENDENCY-LICENSES.md).

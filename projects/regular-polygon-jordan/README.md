# A four-piece lower bound for Jordan dissections of regular polygons

**tara-sooo** · 27 December 2026

[Paper (PDF)](paper/regular-polygon-jordan.pdf) · [日本語解説](README.ja.md) · [LaTeX and computations](paper/) · [Lean theorem](lean/RegularJordan/CoreJordanFour.lean) · [Verification record](verification/)

## The result

Two closed regular polygons of equal positive area with different numbers of sides require **at least four closed Jordan pieces** in any dissection. Each piece may move by an arbitrary plane isometry, including an independent reflection. The interiors are pairwise disjoint in each placement and both unions are exact, including their boundaries.

A Jordan piece consists of a simple closed curve together with its bounded inside. No smoothness, rectifiability or zero-area assumption is imposed on the curves. The result gives a lower bound. It leaves open the minimum for a particular pair whenever a matching construction is unknown. Pieces with holes and arbitrary compact pieces lie outside this model.

## Reading the proof

The proof reduces to exactly three pieces. A simultaneous polygonal redrawing handles the case in which every residual component has nonnegative Euler characteristic. A negative component forces the side counts to be $(3,4)$, $(3,6)$ or $(4,6)$ up to order. A finite analysis of paired boundary intervals and whole side lengths rules out all three.

| Paper | Mathematical step | Lean sources |
| --- | --- | --- |
| §1 | Model, exact covers and reduction to three | [Jordan pieces](../../packages/curved-dudeney/CurvedDudeney/Statement.lean) · [Regular hosts](lean/RegularJordan/JordanReduction.lean) |
| §2 | Junction charges and first return of full intervals | [Incidence](lean/CurvedJ3/Physical.lean) · [Return](lean/CurvedJ3/ExteriorReturn.lean) |
| §3 | Horizontal components, vertical edges and ranks | [Euler count](lean/RegularJordan/ActualHorizontalLedger.lean) · [Rank bounds](lean/RegularJordan/ActualHorizontalBound.lean) |
| §4 | Finite closure of marked points and compatible replacement | [Plane walks](lean/RegularJordan/PlaneTrace.lean) · [Finite orbits](lean/RegularJordan/ActualFiniteSeed.lean) · [Redrawing](lean/RegularJordan/PolyGuardedEdges.lean) · [Polygonal obstruction](lean/RegularJordan/ActualObstruction.lean) |
| §5 | Collar angles and the three exceptional pairs | [Angles](lean/RegularJordan/ActualLocalAngle.lean) · [Classification](lean/CurvedJ3/WeakClassification.lean) · [22 lists](lean/CurvedJ3/SmallLedgers.lean) · [Side counts](lean/RegularJordan/OrderedReduction.lean) |
| §6 | Colour constraints from the two placements | [Shared colour](lean/RegularJordan/ActualCapNoCross.lean) · [One boundary](lean/RegularJordan/ActualHorizontalOneBoundary.lean) |
| §7 | Excluding the final cases | [Square and hexagon](lean/audit/Port46.lean) · [Triangle cases](lean/audit/PhysicalMetric.lean) · [Assembly](lean/audit/PhysicalFinalBundle.lean) |
| §8 | The theorem and its expanded statement | [Proof](lean/RegularJordan/CoreJordanFour.lean) · [Import check](lean/CoreCheck.lean) |

The last step in the manuscript has a short independent implementation in [check.py](paper/check.py). It enumerates 355 possible matchings and finds an impossible equality of side lengths in every case. Lean uses stronger combinatorial restrictions and a separate geometric proof. It has no dependency on the result of the Python computation. See [the paper guide](paper/README.md) to recompute the table.

## Reproducing the proof

Clone the repository with its shared library. With Elan, Git and Python 3.10 or later, start at the repository root.

```sh
cd projects/regular-polygon-jordan/lean
lake exe cache get
python3 tools/verify.py
lake env python3 tools/audit_port.py
```

The project selects Lean 4.32.2. The verifier builds `RegularJordanCheckpoint` and imports the proof from three check files. The last command checks the polygonal port. To build just the theorem after fetching the Mathlib cache use `lake build +RegularJordan.CoreJordanFour`.

```lean
import RegularJordan.CoreJordanFour

example : RegularJordan.CORE_J3 := RegularJordan.core_jordan_four
#print axioms RegularJordan.core_jordan_four
```

[CoreCheck.lean](lean/CoreCheck.lean) also states the result directly in terms of the pieces, motions, unions, interiors and areas. The [saved audit](verification/axioms.txt) gives exactly `propext`, `Classical.choice` and `Quot.sound` for the main theorem. See [verification and attribution](verification/README.md) for the checked revision, dependency versions and previous development in `tara-sooo/math`.

## Citation

```bibtex
@misc{tarasooo2026jordan,
  author = {{tara-sooo}},
  title  = {A four-piece lower bound for {Jordan} dissections of regular polygons},
  year   = {2026},
  month  = dec,
  note   = {Research manuscript and Lean 4 formalization, 27 December 2026},
  url    = {https://github.com/tara-sooo/Dissection-Problem/tree/main/projects/regular-polygon-jordan}
}
```

For an exact quotation or replay, cite the commit used. The manuscript describes the role of AI in proof development, formalization, testing and writing.

[All dissection projects](../../README.md)

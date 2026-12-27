# Verification record and provenance

[Project](../README.md) · [Reproduction commands](../README.md#reproducing-the-proof) · [Axiom output](axioms.txt) · [Expanded Lean statement](../lean/CoreCheck.lean)

## Checked revision

The [Lean workflow](../../../.github/workflows/regular-polygon-jordan.yml) passed for [cf2959992589371e05d13977f581a4cb5911076d](https://github.com/tara-sooo/Dissection-Problem/commit/cf2959992589371e05d13977f581a4cb5911076d) on 27 December 2026 at 00:43 JST. The [Actions job](https://github.com/tara-sooo/Dissection-Problem/actions/runs/51967519954/job/160674615837) used Lean 4.32.2, the locked dependencies and the local shared package. The source, build configuration and workflow can be retrieved at that revision independently of the current branch.

| Check | Observed result |
| --- | --- |
| [Checkpoint](../lean/RegularJordanCheckpoint.lean) | Lake completed 9,266 jobs including dependencies. The local import scan found 424 reachable modules among 451 project modules. |
| [Import and axiom tests](../lean/tools/verify.py) | 71 distinct queried declarations passed across [CoreCheck](../lean/CoreCheck.lean), [ReturnCheck](../lean/ReturnCheck.lean) and the checkpoint. |
| [Polygonal port](../lean/tools/audit_port.py) | All 15 ported module hashes matched the manifest. All 126 queried declarations passed. |
| [Main theorem](../lean/RegularJordan/CoreJordanFour.lean) | `RegularJordan.core_jordan_four` depends on `propext`, `Classical.choice` and `Quot.sound`. |

[axioms.txt](axioms.txt) retains the successful build line and the two import checks from the job log with timestamps stripped. The counts refer to declarations checked explicitly. The [older report](../lean/audit/CORE-J3-axioms.txt) belongs to the original `math` job.

The [manuscript computation](../paper/check.py) is a second route through the final cases. Its [comparison test](../paper/compare.py) checks the printed output and the complete multisets from the Lean tables. This is separate from the Lean kernel check. The paper also gives a short area observation in Remark 3. The formal statement keeps equality and positivity of the two host areas as hypotheses.

## Sources and attribution

- The argument develops **CORE-J3** in [Round 02 of the audited proof](https://github.com/tara-sooo/math/blob/7c81e7f8259201c8be2b99eb5747b91df483d434/research/regular-polygon-dissection-core/ROUND-02-AUDITED-PROOF.md). The other results in those notes have a different scope.
- The project preserves 453 Lean files, including two standalone import checks, from [the original source package](https://github.com/tara-sooo/math/tree/4f2a75a094827ea4fc7dca669f79f55d7a34d55f/research/regular-polygon-jordan-lean). The [original build](https://github.com/tara-sooo/math/actions/runs/51965607142/job/160668540319) used [d421f16851](https://github.com/tara-sooo/math/commit/d421f168518111df6f6c8a682bb48e49b2d569f1). The historical drafts and development journals remain in `math`.
- [CurvedDudeney](../../../packages/curved-dudeney/) contains the 57 imported geometry files from [the earlier Jordan project](https://github.com/tara-sooo/math/tree/1861add9da902819bf2627365038e113ca14a251/research/dudeney-curved/formalization). This repository adds a package entry point. The [Lake configuration](../lean/lakefile.toml) and [lockfile](../lean/lake-manifest.json) refer to this local package, so replay needs no checkout of `tara-sooo/math`.
- The package pins [Mathlib](https://github.com/leanprover-community/mathlib4/tree/905b95818eb32af7874a58b427f50c1711a5e96c) and [Álvaro Begué's Jordan–Schönflies formalization](https://github.com/alonamaloh/schoenflies-lean/tree/05a43d29cde026618777db3d4e4316204ccca237). The adapted ordered polygonal construction has its own [change notice](../lean/vendor/schoenflies-ordered/ATTRIBUTION.md) and [licence](../lean/vendor/schoenflies-ordered/LICENSE).
- The polygonal theorem comes from [Kaito Ariga's project](https://github.com/kanicoro0/regular-polygon-dissection/tree/757b4a18eea87584707afe09edc34cd3d36325cd). The source port from Lean 4.19.0 keeps two separate modules and groups the remaining 372 inputs into 13 bundles. See the [accepted manifest](../lean/vendor/regular-polygon-dissection/accepted-manifest.json), [source map](../lean/vendor/regular-polygon-dissection/accepted-sources.json), [port history](../lean/vendor/regular-polygon-dissection/PORT.md), [attribution](../lean/vendor/regular-polygon-dissection/ATTRIBUTION.md), [citation](../lean/vendor/regular-polygon-dissection/CITATION.md) and [licences](../lean/vendor/regular-polygon-dissection/LICENSE.md). The early entries of the port history describe intermediate builds. The manifest and the import checks above describe the completed port.

The [dependency inventory](../lean/audit/DEPENDENCY-LICENSES.md) records the root licence files at the pinned versions. The upstream polygonal manuscript and figures are not included. The present manuscript has its own text and diagrams. Third-party notices apply to their respective materials. No blanket licence is assigned here to the collection.

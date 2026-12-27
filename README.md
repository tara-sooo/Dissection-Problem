# Dissection problems · 裁ち合わせ問題

A collection of papers, expositions and machine-checked proofs on cutting and rearranging plane figures, maintained by [tara-sooo](https://github.com/tara-sooo).

図形の裁ち合わせ問題に関する研究を、成果ごとに掲載します。各プロジェクトから論文、日本語解説、証明と検証手順をたどれます。

## Research projects · 研究一覧

| Project | Result | Read | Verify |
| --- | --- | --- | --- |
| [Regular polygons and Jordan pieces](projects/regular-polygon-jordan/) | At least four pieces for all equal-area regular polygons with different side counts, allowing curved cuts and independent reflections | [Paper](projects/regular-polygon-jordan/paper/regular-polygon-jordan.pdf) · [日本語解説](projects/regular-polygon-jordan/README.ja.md) | [Lean theorem](projects/regular-polygon-jordan/lean/RegularJordan/CoreJordanFour.lean) · [Checks](projects/regular-polygon-jordan/verification/) |

## Shared mathematics · 共通ライブラリ

[CurvedDudeney](packages/curved-dudeney/) contains the Euclidean plane and Jordan piece definitions, disk topology and incidence lemmas used to study dissections with curved boundaries.

## Repository layout

Each result has its own directory under [projects/](projects/). Start with the project README for the theorem, model, references and reproduction steps. A project can provide a `paper/` directory for the manuscript and its computations, a `lean/` package for the formal proof, `README.ja.md` for Japanese readers and `verification/` for records of specific checks.

Place reusable libraries under [packages/](packages/). Keep toolchain versions, lockfiles and citations with the project or package that uses them. Checks in [.github/workflows/](.github/workflows/) are scoped to the projects they concern. Adding a paper does not require changing a repository-wide Lean version or rebuilding unrelated projects.

Third-party source code and documents retain the terms recorded with each project. See the [source and attribution guide](projects/regular-polygon-jordan/verification/README.md#sources-and-attribution) for the regular polygon result.

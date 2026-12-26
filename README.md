# Dissection problems · 裁ち合わせ問題

Research papers, mathematical expositions and machine-checked proofs of plane dissection results by [tara-sooo](https://github.com/tara-sooo).

Each result has a separate directory under `projects/`. Shared Lean libraries live in `packages/`. The toolchain and dependency lock belong to each project, so that future results can use different versions of Lean.

研究ごとに論文・日本語解説・形式証明をまとめ、複数の研究で共用する補題は独立したパッケージとして管理します。

## Results

| Problem | Model | Result | Proof |
| --- | --- | --- | --- |
| [Regular polygons](projects/regular-polygon-jordan/) | Closed Jordan pieces, independent isometries | At least four pieces for equal area and different side counts | [Lean 4](projects/regular-polygon-jordan/lean/RegularJordan/CoreJordanFour.lean) |

## Libraries

[CurvedDudeney](packages/curved-dudeney/) provides definitions and lemmas on planar Jordan pieces, incidence and dissection geometry.

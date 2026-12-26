# Shared Jordan geometry

The 57 files in `CurvedDudeney/` are the transitive local imports needed by the regular polygon project. They are byte-identical to their [source snapshot](https://github.com/tara-sooo/math/tree/1861add9da902819bf2627365038e113ca14a251/research/dudeney-curved/formalization). This package exposes that subset through a new umbrella file, [CurvedDudeney.lean](CurvedDudeney.lean). The full historical project, including other experiments, stays in the source repository.

Start with [Statement.lean](CurvedDudeney/Statement.lean) for the Euclidean plane, Jordan curves and exact dissections. The `Alpha` modules provide the disk and incidence lemmas. The project uses Lean 4.32.2, Mathlib, and [Schoenflies](https://github.com/alonamaloh/schoenflies-lean/tree/05a43d29cde026618777db3d4e4316204ccca237). Run `lake exe cache get` and `lake build CurvedDudeney` here to check the library alone.

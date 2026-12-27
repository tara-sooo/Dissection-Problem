"""Compare the paper's computation with the printed tables in SmallLedgers.lean.

The standalone check.py never reads the Lean sources. This extra test checks
every row, ignoring order while preserving multiplicities. It deliberately
fails on a change in the format of the three printed Lean lists.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import check

HERE = Path(__file__).resolve().parent
CELL = re.compile(r"⟨(\d+),(\d+),(\d+),(\d+),(\d+)⟩")


def signatures(lean, m, n):
    table = lean.split(f"def table{m}{n} : List (List Cell) := [\n", 1)[1].split("\n]", 1)[0]
    out = []
    for line in table.splitlines():
        if not re.fullmatch(r"  \[" + CELL.pattern + r"(?:, " + CELL.pattern + r")*\],?", line):
            raise ValueError(f"Unexpected Lean table entry {line}")
        rows = []
        for fields in CELL.findall(line):
            r, v, p, q, w = map(int, fields)
            if (q-p)*m*n != 2*(r*n-v*m):
                raise ValueError(f"Bad virtual columns {fields}")
            rows.append((r, v, w, p+q))
        out.append(tuple(sorted(rows)))
    return sorted(out)


def main():
    buffer = StringIO()
    with redirect_stdout(buffer):
        check.main()
    actual = buffer.getvalue()
    print(actual, end="")
    if actual != (HERE / "counts.txt").read_text(encoding="utf-8"):
        raise SystemExit("The counts differ from counts.txt")
    lean = (HERE.parent / "lean/CurvedJ3/SmallLedgers.lean").read_text(encoding="utf-8")
    for m, n in ((3, 4), (3, 6), (4, 6)):
        rows = signatures(lean, m, n)
        if rows != check.lists(m, n):
            raise SystemExit(f"Different list contents for {m}, {n}")
        print(f"table{m}{n} matches all {len(rows)} multisets")


if __name__ == "__main__":
    main()

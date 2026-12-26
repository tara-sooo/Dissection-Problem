"""Rebuild the default entry point and check the three public axiom reports.

Run from this directory's parent with Python 3.10+ after lake exe cache get.
Use --imports-only to recheck a build already made by Lake.
"""
from pathlib import Path
import argparse
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
THEOREM = "RegularJordan.core_jordan_four"
PROBES = ("CoreCheck.lean", "ReturnCheck.lean", "RegularJordanCheckpoint.lean")


def run(*args):
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=True).stdout


def audit(target):
    wanted = set(re.findall(r"^#print axioms (\S+)", (ROOT / target).read_text(), re.M))
    if not wanted or (target == "CoreCheck.lean" and THEOREM not in wanted):
        raise SystemExit(f"Missing audit roots in {target}")
    output = run("lake", "env", "lean", "-E", "hasSorry", "-DwarningAsError=true", target)
    print(output, end="")
    for name in wanted:
        pat = re.escape("'" + name + "'") + r" depends on axioms:\s*\[([^\]]*)\]"
        match = re.search(pat, output)
        if not match:
            if f"'{name}' does not depend on any axioms" in output:
                continue
            raise SystemExit(f"No report for {name}")
        extra = {a.strip() for a in match[1].split(",")} - ALLOWED
        if extra:
            raise SystemExit(f"{name} uses additional axioms {extra}")
    return wanted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--imports-only", action="store_true")
    args = parser.parse_args()
    print(run("lean", "--version").strip(), flush=True)
    print(run(sys.executable, "tools/replay_checkpoint.py", "--list-only",
              "RegularJordanCheckpoint").splitlines()[0], flush=True)
    if not args.imports_only:
        subprocess.run(["lake", "build", "RegularJordanCheckpoint"], cwd=ROOT, check=True)
    roots = set().union(*(audit(target) for target in PROBES))
    print("JORDAN_AXIOMS_OK", len(roots))


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as exc:
        print(exc.stdout or "", file=sys.stderr)
        print(exc.stderr or "", file=sys.stderr)
        sys.exit(exc.returncode)

#!/usr/bin/env python3
"""Build one Sculta model and produce everything needed to check and deliver it.

usage: python3 build.py <model.sculta> <output-dir> [name] [--step]
       (Windows: python instead of python3; absolute paths are safest)

Writes into <output-dir>:
  <name>.stl        for slicing / printing
  <name>.glb        for web viewers and presentations
  <name>.step       only with --step (mesh-based STEP, not editable CAD)
  <name>.png        four-view preview (look at it before delivering)
  <name>_top.png    plan view, larger (check spacing, vent holes, outlines)
  <name>.svg        dimensioned drawing
  <name>.log        engine report (WT / NM / size / volume / critique)
Exit code is non-zero if the model is not watertight or the script has errors.
"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works even under python -I
from sculta_path import find_sculta, VERSION

args = [a for a in sys.argv[1:] if not a.startswith("--")]
want_step = "--step" in sys.argv
if len(args) < 2:
    sys.exit(__doc__)
src, out = os.path.abspath(args[0]), os.path.abspath(args[1])
name = os.path.basename(args[2]) if len(args) > 2 else os.path.splitext(os.path.basename(src))[0]   # a name, never a path
os.makedirs(out, exist_ok=True)
sculta = find_sculta()
if not sculta:
    sys.exit(f"sculta {VERSION} is not installed: run scripts/install_sculta.py first")
code = open(src, encoding="utf-8").read()
p = lambda ext: os.path.join(out, name + ext)

# remove this model's old outputs first, so a failed run never leaves stale files that look fine
for ext in (".stl", ".glb", ".step", ".png", "_top.png", ".svg", ".log"):
    if os.path.exists(p(ext)):
        os.remove(p(ext))


def run(extra):
    # --no-fs: the script cannot read or write files on its own; only the paths given here are written
    r = subprocess.run([sculta, "eval", "--strict", "--scene", "--no-fs"] + extra,
                       input=code, capture_output=True, text=True, timeout=300)
    return r.returncode, (r.stdout + r.stderr).strip()


rc, log = run(["--critique", "--profile", "print", "--out", p(".stl"), "--render", p(".png"), "--draw", p(".svg")])
report = [log]
if rc == 0:
    for extra in (["--out", p(".glb")], ["--render", p("_top.png"), "--view", "top"]) + ((["--out", p(".step")],) if want_step else ()):
        r2, l2 = run(extra)
        if r2 != 0:
            report.append(l2)
            rc = r2
if rc != 0:   # a failed run must not leave half-written model files behind
    for ext in (".stl", ".glb", ".step", ".png", "_top.png", ".svg"):
        if os.path.exists(p(ext)):
            os.remove(p(ext))
open(p(".log"), "w", encoding="utf-8").write("\n".join(report) + "\n")
print("\n".join(report))
print("RESULT", "ok" if rc == 0 else "FAIL", out)
sys.exit(rc)

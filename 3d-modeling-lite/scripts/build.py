#!/usr/bin/env python3
"""Build one Sculta model and produce everything needed to check and deliver it.

usage: build.py <model.sculta> <output-dir> [name] [--step]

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
import os, shutil, subprocess, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
want_step = "--step" in sys.argv
if len(args) < 2:
    sys.exit(__doc__)
src, out = os.path.abspath(args[0]), os.path.abspath(args[1])
name = args[2] if len(args) > 2 else os.path.splitext(os.path.basename(src))[0]
os.makedirs(out, exist_ok=True)
def find_sculta():
    env = os.environ.get("SCULTA_BIN")
    if env:
        return env
    found = shutil.which("sculta")
    if found:
        return found
    for cand in (os.path.expanduser("~/.local/bin/sculta"),
                 os.path.join(os.environ.get("LOCALAPPDATA", ""), "sculta", "0.4.7", "sculta.exe")):
        if os.path.exists(cand):
            return cand
    return None


sculta = find_sculta()
if not sculta:
    sys.exit("sculta is not installed: run scripts/install_sculta.py first")
code = open(src, encoding="utf-8").read()
p = lambda ext: os.path.join(out, name + ext)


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
open(p(".log"), "w", encoding="utf-8").write("\n".join(report) + "\n")
print("\n".join(report))
print("RESULT", "ok" if rc == 0 else "FAIL", out)
sys.exit(rc)

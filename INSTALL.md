# Installation guide (for AI agents)

This file is written for an AI agent (Claude Code, Meta Muse, or similar) that has been asked to set up this skill. Follow the steps in order, run the check after each step, and tell the user what you installed. Stop if a step fails instead of guessing.

No GPU, root access or package manager is needed.

## Step 0: check the environment
- Python 3.8 or newer: `python3 --version` (Windows: `python --version`).
- Internet access to `github.com` (the installer downloads one file from the official Sculta release).

## Step 1: put the skill in place
Copy the `3d-modeling-lite` folder into the agent's skills folder:
- Claude Code on macOS / Linux: `~/.claude/skills/3d-modeling-lite/`
- Claude Code on Windows: `%USERPROFILE%\.claude\skills\3d-modeling-lite\`
- Meta Muse: `~/workspace/custom-skills/3d-modeling-lite/` (the folder already contains the `skill.yaml` Muse expects)

Restart the agent if it only loads skills at startup.

## Step 2: install Sculta
Inside the `3d-modeling-lite` folder:
```
python3 scripts/install_sculta.py
```
Expected last line: `RESULT installed: ... (sculta 0.4.7)` or `RESULT already installed: ...`.
It downloads the official build for this OS and CPU, checks it against the SHA-256 pinned in the script, and installs it under the user's home folder. If the checksum does not match it refuses to install; do not edit the checksum to get past it, report it to the user.

## Step 3: verify (required)
```
python3 scripts/build.py examples/plate_with_boss.sculta out/plate
```
Expected:
- The last line is `RESULT ok`.
- `out/plate/plate_with_boss.log` has a line with `WT=ok NM=0 B=0 g=4` and `size=[80.00,50.00,13.00]`.
- `out/plate/` contains `plate_with_boss.stl`, `.glb`, `.png`, `_top.png` and `.svg`.

Open `plate_with_boss.png` and confirm it shows a plate with rounded corners, a round boss in the middle and four holes near the corners.

Report to the user which steps passed. If any step failed, say which one and show the error.

## Known gaps
- Tested on Linux x86_64 (including Meta Muse) with Sculta 0.4.7. macOS, Windows and Linux ARM use the official release builds but have not been run yet.
- To upgrade Sculta, change `VERSION` and the SHA-256 values in `scripts/install_sculta.py` (from the release's `.sha256` files) and rerun the verification.

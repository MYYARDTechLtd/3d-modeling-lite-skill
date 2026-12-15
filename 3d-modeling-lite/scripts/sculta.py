#!/usr/bin/env python3
"""Run the installed Sculta with any arguments, without needing it on PATH.

examples:
  python3 scripts/sculta.py spec
  python3 scripts/sculta.py spec --topic deform
  python3 scripts/sculta.py --version
"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works even under python -I
from sculta_path import find_sculta, VERSION

exe = find_sculta()
if not exe:
    sys.exit(f"sculta {VERSION} is not installed: run scripts/install_sculta.py first")
sys.exit(subprocess.run([exe] + sys.argv[1:]).returncode)

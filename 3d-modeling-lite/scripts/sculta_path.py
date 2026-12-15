"""Where install_sculta.py puts Sculta, shared by every script here.

Change VERSION here (and the checksums in install_sculta.py) to upgrade.
"""
import os, platform, subprocess

VERSION = "0.4.7"
WINDOWS = platform.system() == "Windows"
EXE = "sculta.exe" if WINDOWS else "sculta"

if WINDOWS:
    INSTALL_DIR = os.path.join(os.environ.get("LOCALAPPDATA") or os.path.expanduser("~"), "sculta", VERSION)
    COMMAND = os.path.join(INSTALL_DIR, EXE)          # no link on Windows; scripts call it by full path
else:
    INSTALL_DIR = os.path.expanduser(f"~/.local/share/sculta/{VERSION}")
    COMMAND = os.path.expanduser("~/.local/bin/sculta")


def version_ok(path):
    try:
        out = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=10).stdout
        return out.strip() == f"sculta {VERSION}"
    except Exception:
        return False


def find_sculta():
    """The installer's copy, checked to be the pinned version. SCULTA_BIN overrides (for testing)."""
    override = os.environ.get("SCULTA_BIN")
    if override:
        return override
    return COMMAND if version_ok(COMMAND) else None

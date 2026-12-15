#!/usr/bin/env python3
"""Install Sculta (pinned release) for the current user. No GPU, root or package manager needed.

Downloads the official build for this OS/CPU from GitHub Releases, checks the SHA-256
against the values pinned below, and installs to <data>/sculta/<version>/ with a link
(or copy on Windows) at <bin>/sculta. Safe to run again.

  Linux / macOS: ~/.local/share/sculta/<v>/sculta, linked from ~/.local/bin/sculta
  Windows:       %LOCALAPPDATA%\\sculta\\<v>\\sculta.exe (no link; build.py finds it there)
"""
import hashlib, io, os, platform, shutil, subprocess, sys, tarfile, urllib.request, zipfile

VERSION = "0.4.7"
BASE = f"https://github.com/wrong-nebula/sculta/releases/download/v{VERSION}/"
# asset name -> sha256, copied from the release's .sha256 files
ASSETS = {
    ("Linux", "x86_64"): ("sculta-linux-x86_64-musl.tar.gz", "6372c368ff2fd2c5525d400ef1746ea8765617c0c0f701809933027d6d107f29"),
    ("Linux", "aarch64"): ("sculta-linux-aarch64-musl.tar.gz", "214a9b47ebfdcca1d7e2f16b012c8f73300663c81f85b783384d12f1ae4e532d"),
    ("Darwin", "arm64"): ("sculta-macos-aarch64.tar.gz", "5dad2c36edd2341759995ee164d1462e0f54d67aeedbf73d1cc2a4467e7ae554"),
    ("Darwin", "x86_64"): ("sculta-macos-x86_64.tar.gz", "df10df3d161469af1540b35d14dcd3450871097845d17a4dda5904c4a93af9cc"),
    ("Windows", "AMD64"): ("sculta-windows-x86_64.zip", "e3219806d314595138a8cba5ab9cbee6c8dc3f2d212ceaa5bbff75808eb30eea"),
}
ALIASES = {"amd64": "x86_64", "arm64": "aarch64"}

system, machine = platform.system(), platform.machine()
if system == "Linux":
    machine = ALIASES.get(machine.lower(), machine)
key = (system, machine)
if key not in ASSETS:
    sys.exit(f"RESULT fail: no official build for {system} {machine}; build from source (cargo build --release) instead")
asset, sha = ASSETS[key]

exe = "sculta.exe" if system == "Windows" else "sculta"
if system == "Windows":
    dest = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "sculta", VERSION)
    target = os.path.join(dest, exe)
else:
    dest = os.path.expanduser(f"~/.local/share/sculta/{VERSION}")
    target = os.path.expanduser("~/.local/bin/sculta")


def version_ok(path):
    try:
        out = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=10).stdout
        return out.strip() == f"sculta {VERSION}"
    except Exception:
        return False


if version_ok(target):
    print(f"RESULT already installed: {target} (sculta {VERSION})")
    sys.exit(0)

print(f"downloading {BASE + asset}")
data = urllib.request.urlopen(BASE + asset, timeout=180).read()
got = hashlib.sha256(data).hexdigest()
if got != sha:
    sys.exit(f"RESULT fail: checksum mismatch (expected {sha}, got {got}); not installing")

os.makedirs(dest, exist_ok=True)
out_path = os.path.join(dest, exe)
if asset.endswith(".zip"):
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        names = [n for n in zf.namelist() if os.path.basename(n) == exe]
        if not names:
            sys.exit(f"RESULT fail: {exe} not found in archive")
        with zf.open(names[0]) as src, open(out_path, "wb") as dst:
            shutil.copyfileobj(src, dst)
else:
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        members = [m for m in tf.getmembers() if m.isfile() and os.path.basename(m.name) == exe]
        if not members:
            sys.exit(f"RESULT fail: {exe} not found in archive")
        with tf.extractfile(members[0]) as src, open(out_path, "wb") as dst:
            shutil.copyfileobj(src, dst)
os.chmod(out_path, 0o755)

if system != "Windows":
    os.makedirs(os.path.dirname(target), exist_ok=True)
    if os.path.lexists(target):
        os.remove(target)
    os.symlink(out_path, target)

if not version_ok(target):
    sys.exit(f"RESULT fail: installed to {target} but `sculta --version` did not answer")
print(f"RESULT installed: {target} (sculta {VERSION})")

#!/usr/bin/env python3
"""Install Sculta (pinned release) for the current user. No GPU, root or package manager needed.

Downloads the official build for this OS/CPU from GitHub Releases, checks the SHA-256
against the values pinned below, and installs it in the user's home folder
(locations are in sculta_path.py). Safe to run again.
"""
import hashlib, io, os, platform, shutil, sys, tarfile, urllib.request, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works even under python -I
from sculta_path import VERSION, WINDOWS, EXE, INSTALL_DIR, COMMAND, version_ok

BASE = f"https://github.com/wrong-nebula/sculta/releases/download/v{VERSION}/"
# (OS, CPU) -> (asset, sha256), copied from the release's .sha256 files. Update together with VERSION.
ASSETS = {
    ("Linux", "x86_64"): ("sculta-linux-x86_64-musl.tar.gz", "6372c368ff2fd2c5525d400ef1746ea8765617c0c0f701809933027d6d107f29"),
    ("Linux", "aarch64"): ("sculta-linux-aarch64-musl.tar.gz", "214a9b47ebfdcca1d7e2f16b012c8f73300663c81f85b783384d12f1ae4e532d"),
    ("Darwin", "arm64"): ("sculta-macos-aarch64.tar.gz", "5dad2c36edd2341759995ee164d1462e0f54d67aeedbf73d1cc2a4467e7ae554"),
    ("Darwin", "x86_64"): ("sculta-macos-x86_64.tar.gz", "df10df3d161469af1540b35d14dcd3450871097845d17a4dda5904c4a93af9cc"),
    ("Windows", "AMD64"): ("sculta-windows-x86_64.zip", "e3219806d314595138a8cba5ab9cbee6c8dc3f2d212ceaa5bbff75808eb30eea"),
}

system, machine = platform.system(), platform.machine()
if system == "Linux" and machine.lower() in ("amd64", "arm64"):
    machine = {"amd64": "x86_64", "arm64": "aarch64"}[machine.lower()]
if (system, machine) not in ASSETS:
    sys.exit(f"RESULT fail: no official build for {system} {machine}; build Sculta from source instead")
asset, sha = ASSETS[(system, machine)]

if version_ok(COMMAND):
    print(f"RESULT already installed: {COMMAND} (sculta {VERSION})")
    sys.exit(0)

print(f"downloading {BASE + asset}")
data = urllib.request.urlopen(BASE + asset, timeout=180).read()
got = hashlib.sha256(data).hexdigest()
if got != sha:
    sys.exit(f"RESULT fail: checksum mismatch (expected {sha}, got {got}); not installing")
print("checksum ok")

os.makedirs(INSTALL_DIR, exist_ok=True)
binary = os.path.join(INSTALL_DIR, EXE)
if asset.endswith(".zip"):
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        names = [n for n in zf.namelist() if os.path.basename(n) == EXE]
        if not names:
            sys.exit(f"RESULT fail: {EXE} not found in archive")
        with zf.open(names[0]) as src, open(binary, "wb") as dst:
            shutil.copyfileobj(src, dst)
else:
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        members = [m for m in tf.getmembers() if m.isfile() and os.path.basename(m.name) == EXE]
        if not members:
            sys.exit(f"RESULT fail: {EXE} not found in archive")
        with tf.extractfile(members[0]) as src, open(binary, "wb") as dst:
            shutil.copyfileobj(src, dst)
os.chmod(binary, 0o755)

if not WINDOWS:
    os.makedirs(os.path.dirname(COMMAND), exist_ok=True)
    if os.path.lexists(COMMAND):
        # only replace a link that an earlier run of this installer made; never overwrite someone else's file
        ours = os.path.dirname(INSTALL_DIR)
        if not (os.path.islink(COMMAND) and os.path.realpath(COMMAND).startswith(os.path.realpath(ours) + os.sep)):
            sys.exit(f"RESULT fail: {COMMAND} already exists and was not made by this installer; "
                     f"move it away or ask the user (Sculta was unpacked to {binary})")
        os.remove(COMMAND)
    os.symlink(binary, COMMAND)

if not version_ok(COMMAND):
    sys.exit(f"RESULT fail: installed to {COMMAND} but `sculta --version` did not answer")
print(f"RESULT installed: {COMMAND} (sculta {VERSION})")

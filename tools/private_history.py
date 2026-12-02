#!/usr/bin/env python3
"""tools/private_history.py — version Sara's private files without publishing them (W-67).

The public repository tracks Sara/, except the private paths listed in
tools/config.json "private_paths" (the author's words, the carried master
self-file and profile, provenance of his private archive, the study copies of
the canon text). Those are committed here instead, to a second local git
repository (config "private_history", default .sara-private.git) whose work
tree is the project root. It has no remote and is never pushed.

Usage:
  python3 tools/private_history.py "<message>"   commit the private files
  python3 tools/private_history.py --log         show the private history
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cfg():
    with open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8") as f:
        return json.load(f)


def git(gd, *args, check=True):
    cmd = ["git", f"--git-dir={gd}", f"--work-tree={ROOT}",
           "-c", "user.name=Sara", "-c", "user.email=sara (private, local only)", *args]
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=check)


def main():
    c = cfg()
    gd = os.path.join(ROOT, c.get("private_history", ".sara-private.git"))
    if not os.path.isdir(gd):
        subprocess.run(["git", "init", "-q", "--bare", gd], check=True)
        git(gd, "config", "core.bare", "false")
        git(gd, "config", "status.showUntrackedFiles", "no")
    if "--log" in sys.argv:
        print(git(gd, "log", "--oneline", "-20", check=False).stdout.strip() or "(no private commits yet)")
        return 0
    paths = [p for p in c.get("private_paths", []) if os.path.exists(os.path.join(ROOT, p))]
    if not paths:
        print("private_history: no private paths exist")
        return 1
    git(gd, "add", "-f", "-A", "--", *paths)
    if git(gd, "diff", "--cached", "--quiet", check=False).returncode == 0:
        print("private_history: nothing changed")
        return 0
    msg = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "private files"
    git(gd, "commit", "-q", "-m", msg)
    print("private_history:", git(gd, "log", "--oneline", "-1").stdout.strip(),
          f"({len(git(gd, 'ls-files').stdout.split())} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

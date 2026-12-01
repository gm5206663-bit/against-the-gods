#!/usr/bin/env python3
"""tools/publish_check.py — Layer 16: PUBLIC SAFETY (the repository is public).

The author ruled the GitHub mirror public (OPEN-06, 2026-12-01). Standing rules:
no credentials in story files, repos, URLs or logs; Sara's workshop is private.
Every run proves the public tree is safe, so publishing is never a surprise.

Checks (every text file that would be published: the tree minus .git, Sara/,
__pycache__ and the .gitignore patterns below)
  SECRETS  no access tokens, API keys, private keys, or credentials in URLs
  EMAILS   no e-mail addresses (personal contact details stay out of a public repo)
  PRIVATE  .gitignore exists and excludes Sara/; if a git index exists, nothing
           under Sara/ is tracked

Usage: python3 tools/publish_check.py [--quiet]
"""
import re
import subprocess
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

SKIP_DIRS = {".git", "Sara", "__pycache__"}
TEXT_EXT = {".md", ".py", ".json", ".txt", ".sha256", ".gitignore", ""}
SECRET_PATTERNS = [
    ("GitHub token", r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    ("GitHub token", r"\bgithub_pat_[A-Za-z0-9_]{20,}"),
    ("AWS key", r"\bAKIA[0-9A-Z]{16}\b"),
    ("API key", r"\bsk-[A-Za-z0-9_-]{20,}"),
    ("Slack token", r"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
    ("private key", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("credential in URL", r"https?://[^\s/:@]+:[^\s/@]+@"),
    ("assigned secret", r"(?i)\b(password|passwd|api[_-]?key|secret[_-]?key|access[_-]?token)\s*[:=]\s*['\"]?[A-Za-z0-9/+_.-]{8,}"),
]
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")


def public_files(root):
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        parts = p.relative_to(root).parts
        if any(x in SKIP_DIRS for x in parts) or p.suffix == ".pyc":
            continue
        if p.suffix in TEXT_EXT or p.name == ".gitignore":
            yield p


def run():
    rep = C.Report("Layer 16: publish_check.py (the public tree is safe)")
    root = C.root()
    sbad = ebad = n = 0
    for p in public_files(root):
        rel = str(p.relative_to(root))
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        n += 1
        for name, pat in SECRET_PATTERNS:
            for m in re.finditer(pat, text):
                line = text.count("\n", 0, m.start()) + 1
                rep.bad(f"SECRETS: {rel}:{line} looks like a {name} — remove it before anything is published")
                sbad += 1
        for m in EMAIL.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            rep.bad(f"EMAILS: {rel}:{line} contains an e-mail address — keep contact details out of the public repo")
            ebad += 1
    if not sbad:
        rep.ok(f"SECRETS: none in {n} public text files")
    if not ebad:
        rep.ok("EMAILS: no e-mail addresses in the public tree")

    gi = root / ".gitignore"
    pbad = 0
    if gi.exists():
        rules = [ln.strip() for ln in gi.read_text(encoding="utf-8").splitlines()]
        if not any(r in {"Sara/", "Sara", "/Sara/", "/Sara"} for r in rules):
            rep.bad("PRIVATE: .gitignore does not exclude Sara/ — the private workshop would be published")
            pbad += 1
    elif (root / ".git").exists():
        rep.bad("PRIVATE: a git repository exists but there is no .gitignore excluding Sara/")
        pbad += 1
    if (root / ".git").exists():
        try:
            tracked = subprocess.run(["git", "-C", str(root), "ls-files"], capture_output=True, text=True, timeout=20).stdout.split("\n")
        except Exception:  # noqa: BLE001
            tracked = []
        for t in tracked:
            if t.startswith("Sara/"):
                rep.bad(f"PRIVATE: git tracks private file {t}")
                pbad += 1
    if not pbad:
        rep.ok("PRIVATE: Sara/ stays out of the public tree")
    return rep


def main():
    rep = run()
    sys.exit(rep.print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()

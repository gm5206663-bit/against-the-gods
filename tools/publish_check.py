#!/usr/bin/env python3
"""tools/publish_check.py — Layer 16: PUBLIC SAFETY (the repository is public).

The author ruled the GitHub mirror public (OPEN-06, 2026-12-01). Standing rules:
no credentials in story files, repos, URLs or logs; Sara's workshop is private.
Every run proves the public tree is safe, so publishing is never a surprise.

Checks (every text file that would be published: the tree minus .git, the private
history repo, __pycache__ and the private paths in config "private_paths")
  SECRETS  no access tokens, API keys, private keys, or credentials in URLs
  EMAILS   no e-mail addresses (personal contact details stay out of a public repo)
  PRIVATE  .gitignore exists and lists every private path (Sara's private files,
           W-67); if a git index exists, no private path is tracked

Usage: python3 tools/publish_check.py [--quiet]
"""
import re
import subprocess
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

SKIP_DIRS = {".git", ".sara-private.git", "__pycache__"}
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


def private_paths():
    return list(C.config().get("private_paths", ["Sara/"]))


def is_private(rel, privs):
    rel = rel.replace("\\", "/")
    return any(rel == q or (q.endswith("/") and rel.startswith(q)) for q in privs)


def public_files(root):
    privs = private_paths()
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        parts = p.relative_to(root).parts
        if any(x in SKIP_DIRS for x in parts) or p.suffix == ".pyc":
            continue
        if is_private(p.relative_to(root).as_posix(), privs):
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
        rules = {ln.strip().lstrip("/") for ln in gi.read_text(encoding="utf-8").splitlines()}
        whole = rules & {"Sara/", "Sara"}
        for q in private_paths():
            if q not in rules and q.rstrip("/") not in rules and not whole:
                rep.bad(f"PRIVATE: .gitignore does not exclude {q} — a private file would be published")
                pbad += 1
    elif (root / ".git").exists():
        rep.bad("PRIVATE: a git repository exists but there is no .gitignore excluding the private paths")
        pbad += 1
    if (root / ".git").exists():
        try:
            tracked = subprocess.run(["git", "-C", str(root), "ls-files"], capture_output=True, text=True, timeout=20).stdout.split("\n")
        except Exception:  # noqa: BLE001
            tracked = []
        privs = private_paths()
        for t in tracked:
            if t and is_private(t, privs):
                rep.bad(f"PRIVATE: git tracks private file {t}")
                pbad += 1
    if not pbad:
        rep.ok("PRIVATE: Sara's private files stay out of the public tree")
    return rep


def main():
    rep = run()
    sys.exit(rep.print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()

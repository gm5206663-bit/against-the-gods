#!/usr/bin/env python3
"""tools/run_all.py — run every layer, aggregate honestly, optionally red-test.

  python3 tools/run_all.py              all layers (quiet PASS lines)
  python3 tools/run_all.py --verbose    show PASS lines too
  python3 tools/run_all.py --selftest   mutation red-tests first (H2), then layers

Exit 1 if any layer FAILs. A green run is a claim about these tools only —
not canon truth, not acceptance, not quality (H1). The cold read is gate 13.
"""
import sys as _sys
_sys.dont_write_bytecode = True  # a stale .pyc once hid a neutered checker (LESSONS H-series, 2026-12-01)
import importlib
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))

LAYERS = ["check", "state", "sync_audit", "lint_prose", "voice_check", "presence_audit",
          "divergence_engine", "world_tick", "coverage_check", "check_sara",
          "label_gate", "knowledge_check", "technique_ledger", "pov_check",
          "coherence_check", "publish_check", "term_check"]


def run_layers(quiet=True):
    total_f = total_w = 0
    summary = []
    for name in LAYERS:
        mod = importlib.import_module(name)
        rep = mod.run()
        rep.print(quiet=quiet)
        total_f += len(rep.fails)
        total_w += len(rep.warns)
        summary.append((name, len(rep.fails), len(rep.warns)))
        print()
    print("=" * 64)
    for name, f, w in summary:
        print(f"  {'FAIL' if f else 'ok  '}  {name:<18} {f} fail · {w} warn")
    print(f"TOTAL: {total_f} FAIL · {total_w} WARN across {len(LAYERS)} layers")
    print("RESULT:", "PASS" if total_f == 0 else "FAIL", "(structure only — the cold read is still owed)")
    return 1 if total_f else 0


def main():
    if "--selftest" in sys.argv:
        import selftest
        if selftest.main(exit_=False):
            print("SELFTEST FAILED — do not trust the layers below until fixed (H2)")
            sys.exit(1)
        print()
    sys.exit(run_layers(quiet="--verbose" not in sys.argv))


if __name__ == "__main__":
    main()

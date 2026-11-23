#!/usr/bin/env python3
"""Inspect the scope and whitespace of a fixed Git revision range."""
import argparse
import json
import subprocess
from pathlib import Path


def run(repo, *args, check=True):
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, check=check,
        text=True, encoding="utf-8",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--allow", action="append", default=[], help="Exact permitted Git path, repeatable")
    args = parser.parse_args()
    try:
        base, head = [
            run(args.repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").stdout.strip()
            for ref in (args.base, args.head)
        ]
        paths = sorted(filter(None, run(args.repo, "diff", "--name-only", "--no-renames", "-z", base, head, "--").stdout.split("\0")))
        whitespace = run(args.repo, "diff", "--no-ext-diff", "--check", base, head, "--", check=False)
        if whitespace.returncode not in (0, 2):
            raise ValueError(whitespace.stderr.strip() or "git diff --check did not run")
        outside_scope = sorted(set(paths) - set(args.allow)) if args.allow else []
        status = "FAIL" if whitespace.returncode or outside_scope else "PASS" if paths else "UNCOVERED"
        result = {
            "status": status, "base": base, "head": head, "files": paths,
            "tests_touched": [p for p in paths if p.startswith("test/")],
            "outside_scope": outside_scope, "whitespace": whitespace.stdout.splitlines(),
        }
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        status = "UNCOVERED"
        result = {"status": status, "error": getattr(exc, "stderr", "").strip() or str(exc)}
    print(json.dumps(result, ensure_ascii=False))
    return {"PASS": 0, "FAIL": 1, "UNCOVERED": 2}[status]


if __name__ == "__main__":
    raise SystemExit(main())

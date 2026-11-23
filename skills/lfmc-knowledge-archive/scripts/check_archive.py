#!/usr/bin/env python3
"""Check committed knowledge edits against an explicit list of allowed paths."""
import argparse
from collections import Counter
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit


def git(repo, *args, check=True):
    return subprocess.run(["git", "-C", str(repo), *args], text=True, encoding="utf-8",
                          capture_output=True, check=check)


def document(repo, rev, path):
    result = git(repo, "show", f"{rev}:{path}", check=False)
    return result.stdout if result.returncode == 0 else None


def visible_lines(text):
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
        else:
            yield line
    if fence:
        yield None


def headings(text):
    seen = set()
    for line in visible_lines(text):
        match = re.match(r"^ {0,3}#{1,6} +(.+?)\s*#*\s*$", line or "")
        if match:
            slug = re.sub(r"[^\w -]", "", match[1].lower()).replace(" ", "-")
            candidate, index = slug, 1
            while candidate in seen:
                candidate = f"{slug}-{index}"
                index += 1
            seen.add(candidate)
    return seen


def markdown_issues(repo, rev, path, text):
    issues = Counter()
    lines = list(visible_lines(text))
    if None in lines:
        issues["Unclosed fenced block"] += 1
    for index, line in enumerate(lines):
        if line is None:
            continue
        if re.fullmatch(r"\s*\|\s*[:-]+\s*(?:\|\s*[:-]+\s*)+\|\s*", line):
            columns = len(re.split(r"(?<!\\)\|", line))
            if not index or not (lines[index - 1] or "").lstrip().startswith("|"):
                issues["Table separator without header"] += 1
            else:
                rows = [lines[index - 1]]
                for row in lines[index + 1:]:
                    if not (row or "").lstrip().startswith("|"):
                        break
                    rows.append(row)
                for row in rows:
                    if len(re.split(r"(?<!\\)\|", row)) != columns:
                        issues[f"Wrong table column count: {row}"] += 1
        for target in re.findall(r"\]\(([^()\s]+)\)", line):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            relative = unquote(parsed.path)
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), relative)) if relative else path
            if relative.startswith("/") or dest.startswith("../"):
                issues[f"Link outside repository: {target}"] += 1
            elif parsed.fragment:
                content = text if dest == path else document(repo, rev, dest)
                if content is None or dest.endswith(".md") and unquote(parsed.fragment) not in headings(content):
                    issues[f"Missing link or heading: {target}"] += 1
            elif git(repo, "cat-file", "-e", f"{rev}:{dest}", check=False).returncode:
                issues[f"Missing local link: {target}"] += 1
    return issues


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON field: {key}")
        result[key] = value
    return result


class RegistryStructureError(ValueError):
    """A malformed evidence field prevents verification."""


def registry_ids(data):
    if not isinstance(data["samples"], list):
        raise ValueError("Registry samples must be an array")
    ids = set()
    for row in data["samples"]:
        for field in ("id", "path", "version", "sha256"):
            if not isinstance(row[field], str) or not row[field]:
                raise ValueError(f"Invalid registry field: {field}")
        path = PurePosixPath(row["path"])
        if path.is_absolute() or ".." in path.parts or "\\" in row["path"]:
            raise ValueError(f"Invalid registry path for {row['id']}")
        if not re.fullmatch(r"[a-f0-9]{64}", row["sha256"]) or type(row["size"]) is not int or row["size"] < 0:
            raise ValueError(f"Invalid registry size or SHA-256 for {row['id']}")
        if row["id"] in ids:
            raise ValueError(f"Duplicate sample ID: {row['id']}")
        ids.add(row["id"])
        location = f"samples[{row['id']}].verification"
        verification = row.get("verification", {})
        if not isinstance(verification, dict):
            raise RegistryStructureError(f"{location} must be an object")
        checks = verification.get("checks", {})
        if not isinstance(checks, dict):
            raise RegistryStructureError(f"{location}.checks must be an object")
        for name, item in checks.items():
            field = f"{location}.checks.{name}"
            if not isinstance(item, dict):
                raise RegistryStructureError(f"{field} must be an object")
            status = item.get("status")
            if not isinstance(status, str):
                raise RegistryStructureError(f"{field}.status must be a string")
            if status not in ("PASS", "FAIL", "UNCOVERED"):
                raise ValueError(f"Unknown evidence status at {field}.status: {status!r}")
    return ids


def check_archive(args):
    base, head = [
        git(args.repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").stdout.strip()
        for ref in (args.base, args.head)
    ]
    paths = sorted(filter(None, git(args.repo, "diff", "--name-only", "--no-renames", "-z", base, head, "--").stdout.split("\0")))
    whitespace = git(args.repo, "diff", "--no-ext-diff", "--check", base, head, "--", check=False)
    if whitespace.returncode not in (0, 2):
        raise ValueError(whitespace.stderr.strip() or "git diff --check did not run")
    issues = whitespace.stdout.splitlines()
    uncovered = []
    allowed = set(args.allow)
    for path in paths:
        if (path not in allowed or not path.startswith("knowledge/") or path.startswith("knowledge/history/")
                or PurePosixPath(path).suffix not in (".md", ".json")):
            issues.append(f"Outside editable documentation scope: {path}")
            continue
        old = document(args.repo, base, path) or ""
        content = document(args.repo, head, path)
        if content is None:
            issues.append(f"Missing requested document: {path}")
            continue
        try:
            if path.endswith(".json"):
                data = json.loads(content, object_pairs_hook=unique_object)
                if path == "knowledge/samples/registry.json":
                    before = registry_ids(json.loads(old)) if old else set()
                    if before - registry_ids(data):
                        issues.append("Existing sample IDs disappeared from registry")
            else:
                previous = markdown_issues(args.repo, base, path, old)
                current = markdown_issues(args.repo, head, path, content)
                issues.extend(f"{path}: {issue}" for issue in (current - previous).elements())
                if path == "knowledge/bug-catalog/bug-index.md":
                    ids = r"^### (B-[A-Z]+-\d+[a-z]?)\b"
                    before = re.findall(ids, old, re.M)
                    after = re.findall(ids, content, re.M)
                    if (set(before) - set(after) or len(after) != len(set(after))
                            or [i for i in after if i in before] != before):
                        issues.append("Existing Bug headings were removed, renumbered, reordered or duplicated")
        except RegistryStructureError as exc:
            uncovered.append(f"{path}: {exc}")
        except (KeyError, TypeError, ValueError) as exc:
            issues.append(f"{path}: {exc}")
    return {
        "status": "FAIL" if issues else "UNCOVERED" if uncovered or not paths else "PASS",
        "base": base, "head": head, "files": paths, "issues": issues + uncovered,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--allow", action="append", required=True, help="Exact permitted Git path, repeatable")
    args = parser.parse_args()
    try:
        result = check_archive(args)
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        result = {"status": "UNCOVERED", "error": getattr(exc, "stderr", "").strip() or str(exc)}
    print(json.dumps(result, ensure_ascii=False))
    return {"PASS": 0, "FAIL": 1, "UNCOVERED": 2}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())

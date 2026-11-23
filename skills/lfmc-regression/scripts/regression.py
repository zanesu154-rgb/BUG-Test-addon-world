#!/usr/bin/env python3
"""Verify a registered LFMC sample or compare normalized conversion snapshots."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re


MODES = ("fresh", "zh-only", "en-zh")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON field: {key}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def verify_sample(args):
    entries = read_json(args.registry)["samples"]
    matches = [entry for entry in entries if entry["id"] == args.id]
    if len(matches) != 1:
        raise ValueError("Expected exactly one matching sample ID")
    entry = matches[0]
    expected = entry["sha256"]
    if not re.fullmatch(r"[a-f0-9]{64}", expected) or type(entry["size"]) is not int or entry["size"] < 0:
        raise ValueError("Invalid sample hash or size in registry")
    root = args.root.resolve(strict=True)
    relative = Path(entry["path"])
    path = (root / relative).resolve(strict=True)
    if relative.is_absolute() or not path.is_relative_to(root) or not path.is_file():
        raise ValueError("Sample must be a file in the supplied root")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    actual = digest.hexdigest()
    size = path.stat().st_size
    return {
        "status": "PASS" if actual == expected and size == entry["size"] else "FAIL",
        "id": args.id, "size": size, "expected_size": entry["size"],
        "sha256": actual, "expected_sha256": expected,
    }


def snapshot(path):
    data = read_json(path)
    if data["mode"] not in MODES or not isinstance(data["entries"], list):
        raise ValueError(f"Invalid snapshot mode or entries in {path}")
    entries = {}
    for row in data["entries"]:
        scope, key, source = (row[name] for name in ("scope", "key", "source"))
        translations = row["translations"]
        if not all(isinstance(x, str) and x for x in (scope, key, source)):
            raise ValueError("Expected non-empty scope, key and source strings")
        if not isinstance(translations, dict) or not all(lang and isinstance(value, str) for lang, value in translations.items()):
            raise ValueError("Expected translations to map languages to strings")
        if (scope, key) in entries:
            raise ValueError(f"Duplicate entry: {scope}/{key}")
        entries[scope, key] = (source, translations)
    return data, entries


def by_source(entries):
    groups = defaultdict(set)
    for (scope, key), (source, _) in entries.items():
        groups[scope, source].add(key)
    return groups


def compare(args):
    before, old = snapshot(args.baseline)
    after, new = snapshot(args.candidate)
    if before["mode"] != after["mode"] or not old:
        raise ValueError("Use non-empty baseline entries and compare identical modes")
    lost = sorted(old.keys() - new.keys())
    added = sorted(new.keys() - old.keys())
    changed = []
    for scope, key in sorted(old.keys() & new.keys()):
        old_source, old_lang = old[scope, key]
        new_source, new_lang = new[scope, key]
        langs = sorted(lang for lang in old_lang.keys() | new_lang.keys() if old_lang.get(lang) != new_lang.get(lang))
        if old_source != new_source or langs:
            changed.append({"scope": scope, "key": key, "source_changed": old_source != new_source, "languages": langs})
    old_sources, new_sources = by_source(old), by_source(new)
    reassigned, ambiguous = [], []
    for scope, key in sorted(new):
        source = new[scope, key][0]
        previous = old_sources.get((scope, source), set())
        if previous and key not in previous:
            item = {"scope": scope, "old_keys": sorted(previous), "new_key": key}
            if len(previous) == 1 and len(new_sources[scope, source]) == 1:
                reassigned.append(item)
            else:
                ambiguous.append(item)
    details = {"lost": lost, "changed": changed, "reassigned": reassigned, "ambiguous": ambiguous, "added": added}
    return {
        "status": "FAIL" if lost or changed or reassigned else "UNCOVERED" if ambiguous else "PASS",
        "mode": before["mode"], "baseline": before.get("revision"), "candidate": after.get("revision"),
        "preserved": len(old) - len(lost) - len(changed),
        "counts": {key: len(value) for key, value in details.items()}, "details": details,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True)
    sample = sub.add_parser("sample", help="Verify file size and SHA-256")
    sample.add_argument("--registry", required=True, type=Path)
    sample.add_argument("--root", required=True, type=Path)
    sample.add_argument("--id", required=True)
    sample.set_defaults(action=verify_sample)
    diff = sub.add_parser("compare", help="Compare snapshots produced in the same conversion mode")
    diff.add_argument("baseline", type=Path)
    diff.add_argument("candidate", type=Path)
    diff.set_defaults(action=compare)
    args = parser.parse_args()
    try:
        result = args.action(args)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        result = {"status": "UNCOVERED", "error": str(exc)}
    print(json.dumps(result, ensure_ascii=False))
    return {"PASS": 0, "FAIL": 1, "UNCOVERED": 2}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())

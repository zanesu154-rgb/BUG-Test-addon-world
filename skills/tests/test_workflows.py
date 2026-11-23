"""CLI checks for the three LFMC skills using disposable data and Git histories."""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[1]


class Workflows(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def cli(self, skill, script, *args):
        p = subprocess.run([sys.executable, str(SKILLS / skill / "scripts" / script), *map(str, args)],
                           text=True, capture_output=True)
        return p.returncode, json.loads(p.stdout)

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True).strip()

    def repo(self):
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")

    def write(self, path, content):
        f = self.root / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(content, encoding="utf-8")
        return f

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "Fixture")
        return self.git("rev-parse", "HEAD")

    def review(self, base, head, *args):
        return self.cli("lfmc-code-review", "review_diff.py", "--repo", self.root,
                        "--base", base, "--head", head, *args)

    def archive(self, base, head, *paths):
        allow = [arg for path in paths for arg in ("--allow", path)]
        return self.cli("lfmc-knowledge-archive", "check_archive.py", "--repo", self.root,
                        "--base", base, "--head", head, *allow)

    def compare(self, before, after, *, mode="fresh"):
        a = self.write("baseline.json", json.dumps({"mode": "fresh", "entries": before}))
        b = self.write("candidate.json", json.dumps({"mode": mode, "entries": after}))
        return self.cli("lfmc-regression", "regression.py", "compare", a, b)

    @staticmethod
    def entry(key, source, zh="译文", scope="RP"):
        return {"scope": scope, "key": key, "source": source, "translations": {"zh_CN": zh}}

    def test_review_accepts_allowed_paths_and_lists_tests(self):
        self.repo()
        self.write("src/a.js", "old\n")
        base = self.commit()
        self.write("src/a.js", "new\n")
        self.write("test/run-tests.js", "test\n")
        head = self.commit()
        code, report = self.review(base, head, "--allow", "src/a.js", "--allow", "test/run-tests.js")
        self.assertEqual((code, report["status"], report["tests_touched"]), (0, "PASS", ["test/run-tests.js"]))
        code, report = self.review(base, head, "--allow", "src/a.js")
        self.assertEqual((code, report["outside_scope"]), (1, ["test/run-tests.js"]))

    def test_review_detects_whitespace_and_unknown_ref(self):
        self.repo()
        self.write("README.md", "old\n")
        base = self.commit()
        self.write("README.md", "new \n")
        head = self.commit()
        code, report = self.review(base, head)
        self.assertEqual(code, 1)
        self.assertTrue(report["whitespace"])
        self.assertEqual(self.review("invalid-ref", head)[0], 2)
        self.assertEqual(self.review(head, head)[0], 2)

    def test_sample_identity_missing_and_mismatch(self):
        sample = self.write("source.bin", "sample")
        registry = self.write("registry.json", json.dumps({"samples": [
            {"id": "sample", "path": sample.name, "size": 6, "sha256": hashlib.sha256(b"sample").hexdigest()}
        ]}))

        def verify():
            return self.cli("lfmc-regression", "regression.py", "sample", "--registry", registry,
                            "--root", self.root, "--id", "sample")

        self.assertEqual(verify()[0], 0)
        sample.write_bytes(b"different")
        self.assertEqual(verify()[0], 1)
        sample.unlink()
        self.assertEqual(verify()[0], 2)

    def test_snapshot_stable_across_distinct_scopes(self):
        before = [self.entry("a", "Open")]
        after = before + [self.entry("new", "Open", scope="Other pack")]
        code, report = self.compare(before, after)
        self.assertEqual((code, report["preserved"], report["counts"]["added"]), (0, 1, 1))
        self.assertEqual(self.compare(before, after, mode="en-zh")[0], 2)

    def test_snapshot_reassignment_and_translation_change(self):
        before = [self.entry("a", "Open"), self.entry("b", "Close")]
        after = [self.entry("next", "Open"), self.entry("b", "Close", zh="changed")]
        code, report = self.compare(before, after)
        self.assertEqual((code, report["counts"]["lost"], report["counts"]["changed"],
                          report["counts"]["reassigned"]), (1, 1, 1, 1))
        self.assertEqual(report["details"]["changed"][0]["languages"], ["zh_CN"])

    def test_snapshot_swap_and_ambiguity(self):
        a = self.entry("a", "Open")
        code, swap = self.compare([a, self.entry("b", "Close")],
                                  [self.entry("a", "Close"), self.entry("b", "Open")])
        self.assertEqual((code, swap["counts"]["reassigned"]), (1, 2))
        code, report = self.compare([a], [a, self.entry("b", "Open")])
        self.assertEqual((code, report["status"], report["counts"]["ambiguous"]), (2, "UNCOVERED", 1))
        self.assertEqual(self.compare([], [a])[0], 2)
        self.assertEqual(self.compare([a, a], [a])[0], 2)

    def test_archive_links_tables_and_protected_history(self):
        self.repo()
        path = "knowledge/report.md"
        frozen = "knowledge/history/index.txt"
        self.write(path, "# Test\n")
        self.write(frozen, "history\n")
        base = self.commit()
        self.write(path, "# Test\n\n[Index](history/index.txt) · [Heading](#test)\n\n| A | B |\n| --- | --- |\n| a | b |\n")
        good = self.commit()
        self.assertEqual(self.archive(base, good, path)[0], 0)
        self.write(path, "# Test\n\n[Bad](#missing)\n\n| A | B |\n| --- | --- |\n| a |\n")
        self.write(frozen, "changed\n")
        bad = self.commit()
        code, report = self.archive(base, bad, path, frozen)
        self.assertEqual(code, 1)
        for text in ("Outside editable documentation scope", "Missing link or heading", "Wrong table column count"):
            self.assertTrue(any(text in issue for issue in report["issues"]), report)

    def test_archive_preserves_bug_identity_and_checks_registry(self):
        self.repo()
        bugs = "knowledge/bug-catalog/bug-index.md"
        registry = "knowledge/samples/registry.json"
        self.write(bugs, "### B-FP-01 Example\n\n### B-FP-02 Example\n")
        self.write(registry, '{"samples": []}\n')
        base = self.commit()
        self.write(bugs, "### B-FP-02 Example\n\n### B-FP-01 Example\n")
        self.write(registry, '{"samples": [], "samples": []}\n')
        head = self.commit()
        code, report = self.archive(base, head, bugs, registry)
        self.assertEqual(code, 1)
        self.assertTrue(any("Bug headings" in issue for issue in report["issues"]))
        self.assertTrue(any("Duplicate JSON" in issue for issue in report["issues"]))

    def test_archive_malformed_nested_evidence_is_uncovered(self):
        self.repo()
        path = "knowledge/samples/registry.json"
        self.write(path, '{"samples": []}\n')
        base = self.commit()
        sample = {"id": "sample", "path": "sample.bin", "version": "1", "size": 1, "sha256": "a" * 64}
        cases = [
            (None, 2, "UNCOVERED", "verification must be an object"),
            ([], 2, "UNCOVERED", "verification must be an object"),
            ({"checks": None}, 2, "UNCOVERED", "verification.checks must be an object"),
            ({"checks": []}, 2, "UNCOVERED", "verification.checks must be an object"),
            ({"checks": {"sample": None}}, 2, "UNCOVERED", "verification.checks.sample must be an object"),
            ({"checks": {"sample": {}}}, 2, "UNCOVERED", "verification.checks.sample.status must be a string"),
            ({"checks": {"sample": {"status": "UNKNOWN"}}}, 1, "FAIL", "verification.checks.sample.status"),
            ({"checks": {"sample": {"status": "UNCOVERED"}}}, 0, "PASS", None),
        ]
        for verification, expected_code, status, message in cases:
            with self.subTest(verification=verification):
                row = dict(sample, verification=verification)
                self.write(path, json.dumps({"samples": [row]}) + "\n")
                code, report = self.archive(base, self.commit(), path)
                self.assertEqual((code, report["status"]), (expected_code, status))
                if message:
                    self.assertIn(f"{path}:", report["issues"][0])
                    self.assertIn(f"samples[sample].{message}", report["issues"][0])
                else:
                    self.assertEqual(report["issues"], [])


if __name__ == "__main__":
    unittest.main()

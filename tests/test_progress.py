"""Behavioral regressions for StudyVault v1 compatibility and mastery evidence."""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/socratic-studyvault/scripts"
sys.path.insert(0, str(SCRIPTS))
import mastery


def observation(identifier, case, score=4, **fields):
    event = {
        "event_id": identifier, "vault_id": "course-1", "date": "2026-09-08",
        "concept_id": "fifo", "case": case, "kind": "application", "score": score,
        "support": "none", "cold": True, "review": False,
        "evidence": "Predicted ordering and justified the first removal."
    }
    event.update(fields)
    return event


class MasteryTests(unittest.TestCase):
    def test_independence_and_teachback(self):
        first = observation("1", "two-jobs", 5, kind="teachback")
        duplicate_case = observation("2", "two-jobs", 5, kind="edge")
        other = observation("3", "printer-reentry", 5, kind="edge")
        self.assertTrue(mastery.concept_mastery([first, duplicate_case])["pending"])
        self.assertEqual(mastery.concept_mastery([first, other])["level"], 5)
        both_teach = [first, dict(other, kind="teachback")]
        self.assertEqual(mastery.concept_mastery(both_teach)["level"], 4)
        warm = [dict(event, cold=False) for event in [first, other]]
        self.assertIsNone(mastery.concept_mastery(warm)["level"])

    def test_review_reopens_and_requires_new_evidence(self):
        a, b = observation("1", "jobs"), observation("2", "customers")
        shown = observation("3", "customers", 2, support="shown", cold=False)
        fail = observation("4", "requeue", 2, review=True, date="2026-09-15")
        self.assertEqual(mastery.concept_mastery([a, b, shown])["next_review"], "2026-09-15")
        result = mastery.concept_mastery([a, b, shown, fail])
        self.assertEqual((result["level"], result["next_review"]), (2, "2026-09-17"))
        retry = observation("5", "overflow", date="2026-09-16")
        self.assertEqual(mastery.concept_mastery([a, b, fail, retry])["level"], 2)


class VaultTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.vault = self.root / "StudyVault"
        self.state = self.vault / "_studyvault/progress.json"
        self.state.parent.mkdir(parents=True)
        self.dashboard = self.vault / "00-Dashboard/Learning-Progress.md"
        self.dashboard.parent.mkdir()
        (self.dashboard.parent / "Practice-Log.md").write_text("Oral practice: 1/2.", encoding="utf-8")
        (self.dashboard.parent / "Learning-Plan.md").write_text("Next: enqueue again.", encoding="utf-8")
        (self.vault / "FIFO.md").write_text("# FIFO\nWeek 1, queue ordering.\n", encoding="utf-8")
        self.round = {"round_id": "old", "date": "2026-09-01", "mode": "diagnostic",
                      "entries": [{"concept_id": "fifo", "correct": True} for _ in range(4)]}
        self.old = {"schema_version": 1, "vault_id": "course-1", "language": "ko",
                    "concepts": {"fifo": {"title": "FIFO", "note": "FIFO.md"}},
                    "rounds": [self.round], "course_metadata": {"term": "fall"}}
        self.state.write_text(json.dumps(self.old), encoding="utf-8")

    def command(self, script, *args, success=True):
        result = subprocess.run([sys.executable, "-B", str(SCRIPTS / script), *map(str, args)],
                                capture_output=True, encoding="utf-8")
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
        return result.stdout

    def payload(self, label, content):
        path = self.root / (label + ".json")
        path.write_text(json.dumps(content), encoding="utf-8")
        return path

    def test_old_vault_round_trip_and_idempotency(self):
        old_bytes = self.state.read_bytes()
        summary = json.loads(self.command("progress.py", "show", self.vault))
        self.assertEqual(summary["total"]["rate"], 100)
        self.assertIsNone(summary["mastery"]["fifo"]["level"])
        self.assertEqual(old_bytes, self.state.read_bytes())
        event = observation("first", "two-jobs")
        payload = self.payload("first", event)
        self.command("progress.py", "observe", self.vault, payload)
        self.command("progress.py", "observe", self.vault, payload)
        self.assertIn("판정 보류", self.dashboard.read_text(encoding="utf-8"))
        snapshot = self.state.read_bytes()
        for label, invalid in [
            ("conflict", dict(event, score=3)), ("wrong-vault", dict(event, vault_id="another")),
            ("shown", dict(event, support="shown")), ("hint", dict(event, support="hint", cold=False)),
        ]:
            self.command("progress.py", "observe", self.vault, self.payload(label, invalid), success=False)
            self.assertEqual(snapshot, self.state.read_bytes())
        self.dashboard.unlink()
        self.command("progress.py", "render", self.vault)
        page = self.dashboard.read_text(encoding="utf-8")
        self.assertIn("표준 4지선다 정답률", page)
        self.assertIn("(Practice-Log.md)", page)
        self.assertIn("(Learning-Plan.md)", page)
        zip_path = self.root / "study.zip"
        self.command("vault_archive.py", "pack", self.vault, zip_path)
        with ZipFile(zip_path) as archive:
            self.assertIsNone(archive.testzip())
        target = self.root / "restored"
        self.command("vault_archive.py", "extract", zip_path, target)
        restored = (target / "StudyVault/_studyvault/progress.json").read_bytes()
        self.assertEqual(restored, snapshot)
        data = json.loads(restored)
        self.assertEqual(data["observations"], [event])
        self.assertEqual(data["rounds"], self.old["rounds"])
        self.assertEqual(data["course_metadata"], self.old["course_metadata"])

    def test_concurrent_modes_keep_both_results(self):
        event = self.payload("event", observation("other", "queue-tail"))
        batch = self.payload("round", dict(self.round, round_id="second"))
        with ThreadPoolExecutor(max_workers=2) as pool:
            coach = pool.submit(self.command, "progress.py", "observe", self.vault, event)
            quiz = pool.submit(self.command, "progress.py", "record", self.vault, batch)
            coach.result()
            quiz.result()
        summary = json.loads(self.command("progress.py", "show", self.vault))
        self.assertEqual(summary["total"]["attempts"], 8)
        self.assertEqual(summary["mastery"]["fifo"]["observations"], 1)
        self.assertIsNone(summary["mastery"]["fifo"]["level"])


if __name__ == "__main__":
    unittest.main()

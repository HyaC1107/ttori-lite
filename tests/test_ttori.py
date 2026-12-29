import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import ttori


class SetupTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dest = Path(tmp.name) / "내 또리"
        stdout = patch("sys.stdout", new=io.StringIO())
        stdout.start()
        self.addCleanup(stdout.stop)

    def test_questions(self):
        with patch("builtins.input", side_effect=["하늘님", "0", "2,3,2", "1,3", "1", "3"]):
            ttori.install(self.dest)
        config = (self.dest / "config/user.md").read_text(encoding="utf-8")
        for value in ["하늘님", "Codex, Gemini", "간결하게", "사용 안 함", "plan.md", "office.md"]:
            self.assertIn(value, config)
        self.assertEqual(config.count("plan.md"), 1)
        self.assertNotIn("dev.md", config)
        self.assertIn("작업 깊이는 자동", config)
        for key in ttori.managed():
            self.assertTrue((self.dest / key).is_file())

    def test_update_preserves_depth_and_legacy_profile(self):
        ttori.install(self.dest, defaults=True)
        path = self.dest / "config/user.md"
        initial = path.read_text(encoding="utf-8")
        self.assertIn("- 작업 깊이는 자동", initial)
        for depth in ("빠르게", "깊게", None):
            with self.subTest(depth=depth):
                line = f"- 작업 깊이는 {depth}\n" if depth else ""
                custom = initial.replace("- 작업 깊이는 자동\n", line)
                path.write_bytes(custom.encode())
                ttori.install(self.dest, update=True)
                self.assertEqual(path.read_bytes(), custom.encode())

    def test_existing_workspace(self):
        self.dest.mkdir()
        legacy = self.dest / "memory"
        legacy.write_bytes(b"private")
        for update in (True, False):
            with self.assertRaises(ValueError):
                ttori.install(self.dest, update=update, defaults=True)
        self.assertEqual(list(self.dest.iterdir()), [legacy])
        self.assertEqual(legacy.read_bytes(), b"private")

    def test_update(self):
        ttori.install(self.dest, defaults=True)
        personal = ["config/user.md", "memory/context.md", "memory/MEMORY.md", "memory/g-brain-map.md",
                    "projects/work.md", "skills/custom.md", "daily/261217.md", "modules/custom.md"]
        for key in personal:
            (self.dest / key).write_bytes(b"mine")
        files = ttori.managed()
        files["AGENTS.md"] = b"next release"
        with patch("ttori.managed", return_value=files):
            ttori.install(self.dest, update=True)
            ttori.install(self.dest, update=True)
        self.assertEqual((self.dest / "AGENTS.md").read_bytes(), b"next release")
        for key in personal:
            self.assertEqual((self.dest / key).read_bytes(), b"mine")

    def test_conflict_stops_before_any_write(self):
        ttori.install(self.dest, defaults=True)
        guide = self.dest / "modules/team.md"
        guide.write_bytes(b"custom")
        files = ttori.managed()
        original = files["AGENTS.md"]
        files["AGENTS.md"] = b"changed"
        with patch("ttori.managed", return_value=files), self.assertRaisesRegex(ValueError, "team.md"):
            ttori.install(self.dest, update=True)
        self.assertEqual((self.dest / "AGENTS.md").read_bytes(), original)
        self.assertEqual(guide.read_bytes(), b"custom")

    def test_no_nested_install(self):
        with self.assertRaises(ValueError):
            ttori.install(ttori.ROOT / "local", defaults=True)

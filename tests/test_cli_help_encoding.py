"""Verify tools/video_transcript.py prints valid UTF-8 --help under cp950."""

import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class CliHelpAndManifestTest(unittest.TestCase):
    def test_video_transcript_help_is_utf8_under_cp950(self):
        env = {**os.environ, "PYTHONIOENCODING": "cp950", "PYTHONUTF8": "0"}
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "video_transcript.py"), "--help"],
            capture_output=True,
            env=env,
            timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace")[-300:])
        text = proc.stdout.decode("utf-8")
        self.assertIn("usage", text)

    def test_dependency_freshness_manifests_parse_cleanly(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import check_dependency_freshness as cdf

        manifests, include_actions = cdf.load_config(ROOT)
        self.assertTrue(include_actions)
        entries = cdf.load_pypi(ROOT, manifests["pypi"])
        by_name = {entry["name"].lower(): entry for entry in entries}
        self.assertIn("yt-dlp", by_name)
        self.assertIn("faster-whisper", by_name)
        self.assertIn("av", by_name)
        self.assertIn("metadata_errors", by_name["av"]["hold"])
        self.assertIn("nvidia-cublas-cu12", by_name)
        self.assertIn("nvidia-cudnn-cu12", by_name)


if __name__ == "__main__":
    unittest.main()

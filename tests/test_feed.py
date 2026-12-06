import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PHOTO = {
    "location": "Landscape", "title": "Ridge", "author": "Example",
    "url_img": "https://example.org/ridge.jpg", "id": "ridge", "mood": "landscape",
    "season": "any", "time": "any", "added": "2026-10-27",
}


class FeedCheckTests(unittest.TestCase):
    def run_check(self, *args):
        return subprocess.run([sys.executable, str(ROOT / "scripts/check_feed.py"), *args],
                              cwd=ROOT, capture_output=True, text=True)

    def check_fixture(self, feed):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "feed.json"
            path.write_text(json.dumps(feed), encoding="utf-8")
            return self.run_check(path)

    def test_committed_feed_passes(self):
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_everyday_moods(self):
        for mood in ("warm-earth", "winter", "desert", "blue"):
            with self.subTest(mood=mood):
                result = self.check_fixture([dict(PHOTO, mood=mood)])
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_duplicate_id_and_unknown_mood(self):
        for feed, message in (([PHOTO, dict(PHOTO, title="Another ridge")], "duplicate id"),
                              ([dict(PHOTO, mood="ultraviolet")], "mood")):
            with self.subTest(message=message):
                result = self.check_fixture(feed)
                self.assertEqual(result.returncode, 1)
                self.assertIn(message, result.stderr)

    def test_season_and_team_variants(self):
        for season in ("any", "fall", ["winter", "spring"]):
            with self.subTest(season=season):
                result = self.check_fixture([dict(PHOTO, mood="team", team="raiders",
                                                  moment="pregame", season=season)])
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_invalid_fields(self):
        for key, value in (("id", "Not a slug"), ("season", []), ("season", ["fall", "any"]),
                           ("time", "dusk"), ("team", "other"), ("moment", "win"),
                           ("added", "2026-02-30"), ("added", "20261027"),
                           ("url_img", "http://example.org/image"), ("url_img", "https:///image")):
            with self.subTest(key=key, value=value):
                result = self.check_fixture([dict(PHOTO, **{key: value})])
                self.assertEqual(result.returncode, 1)
                self.assertIn(key, result.stderr)
        for key in ("location", "title", "author", "url_img", "id", "mood", "season", "time", "added"):
            with self.subTest(missing=key):
                result = self.check_fixture([{k: v for k, v in PHOTO.items() if k != key}])
                self.assertEqual(result.returncode, 1)
                self.assertIn(key, result.stderr)

    def test_array_shape_and_team_moment(self):
        for feed, message in (({"photos": [PHOTO]}, "array"), ([None], "object"),
                              ([dict(PHOTO, mood="team", team="dodgers")], "moment"),
                              ([dict(PHOTO, mood="team", team="lakers", moment="other")], "moment")):
            with self.subTest(message=message):
                result = self.check_fixture(feed)
                self.assertEqual(result.returncode, 1)
                self.assertIn(message, result.stderr)

    def test_placeholder_author_fails(self):
        for author in ("Unsplash contributor (verify source page)", "Please verify", "Contributor"):
            with self.subTest(author=author):
                result = self.check_fixture([dict(PHOTO, author=author)])
                self.assertEqual(result.returncode, 1)
                self.assertIn("author", result.stderr)

    def test_committed_feed_has_no_placeholder_author(self):
        for photo in json.loads((ROOT / "overflight.json").read_text(encoding="utf-8")):
            with self.subTest(id=photo.get("id")):
                self.assertNotRegex(photo["author"].lower(), "verify|contributor")

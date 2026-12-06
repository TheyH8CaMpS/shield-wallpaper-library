"""Validate the local Overflight feed without fetching images."""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

FEED = Path(__file__).resolve().parents[1] / "overflight.json"
SEASONS = ("winter", "spring", "summer", "fall")
MOODS = ("moody-green", "vibrant-green", "landscape", "la-culture", "team",
         "warm-earth", "winter", "desert", "blue")


def check_photo(photo, seen):
    if not isinstance(photo, dict):
        raise ValueError("expected a photo object")
    for key in ("location", "title", "author", "url_img", "id", "added"):
        if not isinstance(photo.get(key), str) or not photo[key].strip():
            raise ValueError(f"expected a nonempty {key}")
    if re.search(r"verify|contributor", photo["author"], re.IGNORECASE):
        raise ValueError("author must be the photographer's real name, not a placeholder")

    try:
        image = urlsplit(photo["url_img"])
        https_image = image.scheme == "https" and image.hostname
    except ValueError:
        https_image = False
    if not https_image or any(c.isspace() for c in photo["url_img"]):
        raise ValueError("url_img must be an HTTPS image link")

    slug = photo["id"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("id must be a lowercase slug")
    if slug in seen:
        raise ValueError("duplicate id")
    seen.add(slug)

    if photo.get("mood") not in MOODS:
        raise ValueError("unknown or missing mood")
    if photo.get("time") not in ("any", "day", "night"):
        raise ValueError("unknown or missing time")
    season = photo.get("season")
    if isinstance(season, list):
        if not season or any(s not in SEASONS for s in season) or len(set(season)) != len(season):
            raise ValueError("season must name one or more distinct seasons")
    elif season not in ("any", *SEASONS):
        raise ValueError("unknown or missing season")

    if "team" in photo:
        if photo["team"] not in ("dodgers", "lakers", "raiders"):
            raise ValueError("unknown team")
        if photo.get("moment") not in ("any", "pregame", "game", "win"):
            raise ValueError("unknown or missing team moment")
    elif "moment" in photo:
        raise ValueError("only team photos can have a moment")

    try:
        added = date.fromisoformat(photo["added"])
    except ValueError:
        added = None
    if added is None or added.isoformat() != photo["added"]:
        raise ValueError("added must be a valid date in YYYY-MM-DD format")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("feed", type=Path, default=FEED, nargs="?")
    args = parser.parse_args()
    try:
        photos = json.loads(args.feed.read_text(encoding="utf-8"))
        if not isinstance(photos, list):
            raise ValueError("feed must be a JSON array")
        seen = set()
        for index, photo in enumerate(photos, 1):
            try:
                check_photo(photo, seen)
            except ValueError as error:
                raise ValueError(f"entry {index}: {error}") from error
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"Validated {len(photos)} photos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

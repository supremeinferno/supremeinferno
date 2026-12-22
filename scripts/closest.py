"""Puts today's closest satellite pass into README.md.

orbitscreen publishes closest.json every few hours. This picks the closest pass
that has not happened yet and rewrites the text between the two markers in the
README. If the data can't be read, the README stays as it is.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

URL = os.environ.get("CLOSEST_URL", "https://supremeinferno.github.io/orbitscreen/closest.json")
README = os.environ.get("README", "README.md")
START, END = "<!-- closest:start -->", "<!-- closest:end -->"


def clean(name):
    """Keep only plain characters, so a catalog name can't add Markdown or HTML."""
    return re.sub(r"[^A-Za-z0-9 ()/.+-]", "", str(name)).strip()[:30]


def when(text):
    # "2026-12-23T00:03:22.342Z" -> a time in UTC, seconds are enough here
    return datetime.strptime(text[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)


def distance(km):
    return f"{km * 1000:.0f} m" if km < 1 else f"{km:.1f} km"


def line(data, now):
    upcoming = [a for a in data["approaches"] if when(a["tca"]) > now]
    if not upcoming:
        return None
    a = min(upcoming, key=lambda x: x["km"])
    t = when(a["tca"])
    thousands = int(data["objects"]) // 1000
    return (
        f"**Overhead today:** {clean(a['a']['name'])} and {clean(a['b']['name'])} are predicted to pass "
        f"{distance(a['km'])} apart (give or take a kilometre) at {a['kms']:.1f} km/s, "
        f"{t.day} {t:%b} {t:%H:%M} UTC. My [satellite tracker](https://supremeinferno.github.io/orbitscreen/) "
        f"picks this daily from {thousands},000+ objects."
    )


def main():
    try:
        with urllib.request.urlopen(URL, timeout=30) as r:
            text = line(json.load(r), datetime.now(timezone.utc))
    except Exception as e:  # network trouble or a changed format: keep yesterday's line
        print(f"::warning::could not read {URL}: {e!r}")
        return
    if text is None:
        print("no upcoming pass in the data, README unchanged")
        return

    with open(README, encoding="utf-8") as f:
        old = f.read()
    if old.count(START) != 1 or old.count(END) != 1:
        sys.exit(f"{README} needs one {START} and one {END}")
    head, rest = old.split(START)
    tail = rest.split(END)[1]
    new = f"{head}{START}\n{text}\n{END}{tail}"
    if new == old:
        print("already up to date")
        return
    with open(README, "w", encoding="utf-8") as f:
        f.write(new)
    print(text)


if __name__ == "__main__":
    main()

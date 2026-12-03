"""Get the text of Jonah for the NLI step and save it in data/ (git ignores data/).

- NJPS (1985): downloaded from Sefaria.
- Alter: NJPS text with Alter's wording swapped in at the verses from the
  translation notes. This isolates the translation differences we care about
  without copying Alter's whole translation.

Run once:  python3 jonah_text.py
"""
import html
import json
import re
import sys
import urllib.parse
import urllib.request

VERSES_PER_CHAPTER = {1: 16, 2: 11, 3: 10, 4: 11}   # Hebrew numbering (fish = 2:1)
URL = ("https://www.sefaria.org/api/v3/texts/Jonah.1-4?version="
       + urllib.parse.quote("english|Tanakh: The Holy Scriptures, published by JPS"))

# (verse, NJPS wording, Alter wording), from claude/jonah-translation-notes.md
ALTER_SWAPS = [
    ("1:3", "from the LORD's service", "from before the LORD"),
    ("1:3", "went aboard", "went down into it"),
    ("2:10", "will sacrifice", "let me sacrifice"),
    ("2:10", "will perform", "let me pay"),
    ("3:3", "an enormously large city", "a great city of God's"),
    ("3:5", "believed", "trusted"),
    ("4:1", "displeased Jonah greatly", "was very evil for Jonah"),
    ("4:1", "grieved", "incensed"),
    ("4:4", "Are you that deeply grieved?", "Are you good and angry?"),
    ("4:9", "grieved", "angry"),
    ("4:9", "so deeply that I want to die", "good and angry, to the point of death"),
    ("4:6", "ricinus", "qiqayon"), ("4:7", "ricinus", "qiqayon"),
    ("4:9", "ricinus", "qiqayon"), ("4:10", "ricinus", "qiqayon"),
    ("4:10", "cared about", "had pity on"),
    ("4:11", "care about", "have pity on"),
]


def clean(s):
    s = re.sub(r"<sup[^>]*>.*?</sup>", "", s, flags=re.S)
    s = re.sub(r'<i class="footnote">.*?</i>', "", s, flags=re.S)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", s).strip()


def fetch_njps():
    req = urllib.request.Request(URL, headers={"User-Agent": "jonah-monte-carlo (student project)"})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    chapters = data["versions"][0]["text"]
    verses = {}
    for c, chapter in enumerate(chapters, start=1):
        for v, text in enumerate(chapter, start=1):
            verses[f"{c}:{v}"] = clean(text)
    return verses


def fake_text():
    return {f"{c}:{v}": f"Placeholder text for Jonah {c}:{v}." for c, n in VERSES_PER_CHAPTER.items()
            for v in range(1, n + 1)}


def make_alter(njps):
    alter, missed = dict(njps), []
    for ref, old, new in ALTER_SWAPS:
        if old.lower() in alter[ref].lower():
            alter[ref] = re.sub(re.escape(old), new, alter[ref], count=1, flags=re.I)
        else:
            missed.append((ref, old))
    return alter, missed


if __name__ == "__main__":
    njps = fake_text() if "--fake" in sys.argv else fetch_njps()
    counts = {c: sum(1 for r in njps if r.startswith(f"{c}:")) for c in VERSES_PER_CHAPTER}
    assert counts == VERSES_PER_CHAPTER, f"verse counts look wrong: {counts}"
    alter, missed = make_alter(njps)
    json.dump(njps, open("data/jonah_njps.json", "w"), indent=1, ensure_ascii=False)
    json.dump(alter, open("data/jonah_alter.json", "w"), indent=1, ensure_ascii=False)
    print(f"Saved 48 verses for NJPS and Alter in data/. Alter swaps applied: "
          f"{len(ALTER_SWAPS) - len(missed)}/{len(ALTER_SWAPS)}")
    for ref, old in missed:
        print(f"  Not found in NJPS {ref}: '{old}'. Check the wording in data/jonah_njps.json "
              f"and fix ALTER_SWAPS.")

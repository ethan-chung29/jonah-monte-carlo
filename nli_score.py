"""Score every option with an NLI model, using leave-one-out.

For each decision:
  1. Hide that decision's own verses.
  2. Split the rest of Jonah into short overlapping windows (4 verses each).
  3. Ask the NLI model whether each window SUPPORTS or CONTRADICTS the option
     (written as a plain-English claim in HYPOTHESES below).
  4. Average (support - contradiction) over the windows within 4 verses of the
     hidden decision (the nearby context). This is the "local" method.
  5. NLI text score = 3 + 2 x that average, so 1 = contradicted, 3 = neutral, 5 = supported.
  Also saves every window's result (data/nli_windows.csv) and a sanity check where the
  model DOES see the decision's own verses (data/nli_own_verse.csv).

Re-combine without rerunning the model:
      python3 nli_score.py --from-cache --method local   (or mean, or max)

Output: nli_scores.csv (used by:  python3 jonah_sim.py --text nli  or  --text blend)

Run:  pip install sentence-transformers     (one time)
      python3 jonah_text.py                   (one time; gets the text)
      python3 nli_score.py                    (about 2-5 minutes on a laptop)
"""
import csv
import json
import re
import sys
from trees import TREE_ALTER


MODEL = "cross-encoder/nli-deberta-v3-base"
WINDOW, STRIDE = 4, 2

# Each option as a plain-English claim the model can test against the text.
HYPOTHESES = {
    "call": {"Flee": "Jonah runs away from the task God gave him.",
             "Obey at once": "Jonah obeys God immediately and goes to Nineveh.",
             "Argue, then go": "Jonah argues with God about the task.",
             "Refuse, stay home": "Jonah refuses and stays at home.",
             "Ask to die / quit": "Jonah would rather die than be God's prophet."},
    "destination": {"Ship to Tarshish": "Jonah escapes by ship to a faraway place.",
                    "Hide inland": "Jonah hides on land instead of going to sea."},
    "sleep": {"Sleeps in the hold": "Jonah sleeps through the danger.",
              "Prays with the sailors": "Jonah prays to God during the storm."},
    "sailors_pray": {"Pray to own gods, lighten the ship": "The sailors pray to their own gods.",
                     "Suspect a passenger right away": "The sailors immediately blame a passenger for the storm."},
    "captain": {"Does not pray (text silent)": "Jonah does not pray to God when he is asked to.",
                "Prays to God": "Jonah prays to God when the captain asks him to."},
    "lots": {"Lot falls on Jonah": "The lots show that Jonah is to blame.",
             "Lot falls on a sailor": "The lots blame an innocent sailor."},
    "identity": {"Admits he's a Hebrew who fears the LORD": "Jonah tells the truth about who he is and which God he serves.",
                 "Lies about who he is": "Jonah lies about who he is."},
    "confess": {"Tells them to throw him in": "Jonah tells the sailors to throw him into the sea.",
                "Says nothing more": "Jonah stays silent and lets the sailors decide what to do with him.",
                "Jumps in himself": "Jonah throws himself into the sea."},
    "rowing": {"Row, fail, then throw him": "The sailors try to save Jonah before throwing him overboard.",
               "Throw him in right away": "The sailors throw Jonah overboard without hesitating.",
               "Rowing succeeds": "The sailors row safely back to land.",
               "Refuse to throw him": "The sailors refuse to throw Jonah overboard."},
    "sailors_after": {"Fear the LORD, sacrifice, vow": "The sailors come to worship the LORD.",
                      "Relieved but unchanged": "The sailors do not turn to the LORD."},
    "fish": {"Fish swallows Jonah": "God rescues Jonah from drowning."},
    "prayer": {"Prays": "Jonah prays to God from inside the fish.",
               "Stays silent": "Jonah does not pray while inside the fish.",
               "Despairs": "Jonah gives up and wants to die inside the fish."},
    "vow": {"Half-hearted (wish)": "Jonah's commitment to God is half-hearted.",
            "Committed (promise)": "Jonah firmly commits himself to God."},
    "release": {"Spat onto dry land": "God brings Jonah back to dry land."},
    "second_call": {"Goes to Nineveh": "Jonah obeys God's second command and goes to Nineveh.",
                    "Refuses again, second storm": "Jonah refuses God's command a second time.",
                    "Refuses again, replaced": "God gives up on Jonah and sends someone else.",
                    "Never goes, no one sent": "Nobody ever warns Nineveh."},
    "sermon": {"Five-word warning": "Jonah gives Nineveh only a short warning of doom.",
               "Full call to repent": "Jonah urges the people of Nineveh to repent.",
               "Says nothing": "Jonah says nothing to the people of Nineveh."},
    "people": {"Trust God, fast, wear sackcloth": "The people of Nineveh believe the warning and repent.",
               "Some repent": "Only some of the people of Nineveh repent.",
               "Ignore the warning": "The people of Nineveh ignore the warning."},
    "king": {"Full decree, animals included": "The king orders everyone, even the animals, to repent.",
             "King ignores it": "The king ignores the warning.",
             "King punishes Jonah": "The king punishes the prophet."},
    "relent": {"Relents": "God spares Nineveh.",
               "Destroys anyway": "God destroys Nineveh.",
               "Delays judgment": "God only delays Nineveh's punishment."},
    "reaction": {"Angry, asks to die": "Jonah is angry that Nineveh is spared.",
                 "Rejoices": "Jonah is happy that Nineveh is spared.",
                 "Leaves quietly": "Jonah quietly goes home after Nineveh is spared."},
    "wait": {"Waits on the hill": "Jonah waits outside the city to see what will happen to it.",
             "Goes home": "Jonah goes home without waiting to see what happens."},
    "lesson": {"Lesson happens": "God uses a plant to teach Jonah a lesson."},
    "reply": {"Insists he's angry / grieved": "Jonah insists he is right to be upset.",
              "Admits he's wrong": "Jonah admits that he was wrong.",
              "Silent": "Jonah does not answer God."},
    "final": {"Accepts God's point": "Jonah accepts that God is right to have pity on Nineveh.",
              "Stays bitter": "Jonah stays bitter about God's mercy.",
              "Silent": "Jonah never answers God's final question.",
              "Walks away": "Jonah walks away from God."},
}


def verse_range(spec):
    """'1:14–16' -> {'1:14','1:15','1:16'}; '2:2–10' -> 2:2..2:10."""
    spec = spec.replace("–", "-")
    c, rest = spec.split(":")
    a, b = (rest.split("-") + [rest])[:2]
    return {f"{c}:{v}" for v in range(int(a), int(b) + 1)}


def windows(verses, hidden):
    """Overlapping 4-verse windows from the verses that are NOT hidden.
    Returns (first_ref, last_ref, text) for each window."""
    keep = [(r, t) for r, t in verses.items() if r not in hidden]
    out = []
    for i in range(0, len(keep), STRIDE):
        chunk = keep[i:i + WINDOW]
        out.append((chunk[0][0], chunk[-1][0], " ".join(t for _, t in chunk)))
        if i + WINDOW >= len(keep):
            break
    return out


ORDER = None  # verse order, filled in by score()


def distance(win_first, win_last, hidden):
    """How many verses away a window is from the hidden decision (0 = right next to it)."""
    pos = {r: i for i, r in enumerate(ORDER)}
    h = [pos[r] for r in hidden if r in pos]
    lo, hi = min(h), max(h)
    a, b = pos[win_first], pos[win_last]
    return 0 if (b >= lo - 1 and a <= hi + 1) else min(abs(a - hi), abs(b - lo))


class FakeModel:
    """For testing the pipeline without downloading the real model."""
    labels = ["contradiction", "entailment", "neutral"]
    def predict(self, pairs, **_):
        import numpy as np
        rng = np.random.default_rng(len(pairs))
        return rng.dirichlet([1, 1, 2], size=len(pairs))


def load_model():
    from sentence_transformers import CrossEncoder
    m = CrossEncoder(MODEL)
    m.labels = [m.model.config.id2label[i].lower() for i in range(len(m.model.config.id2label))]
    return m


def score(model, verses, version):
    """Run the model on every (window, option) pair and keep every result."""
    global ORDER
    ORDER = list(verses)
    ent_i, con_i = model.labels.index("entailment"), model.labels.index("contradiction")
    win_rows, own_rows = [], []
    for node, d in TREE_ALTER.items():
        hidden = verse_range(d["verse"])
        wins = windows(verses, hidden)
        own = " ".join(verses[r] for r in ORDER if r in hidden)
        for opt in d["options"]:
            hyp = HYPOTHESES[node][opt]
            probs = model.predict([(w[2], hyp) for w in wins] + [(own, hyp)], apply_softmax=True)
            for (first, last, _), p in zip(wins, probs[:-1]):
                win_rows.append({"version": version, "node": node, "option": opt, "first": first, "last": last,
                                 "dist": distance(first, last, hidden), "entail": round(float(p[ent_i]), 4),
                                 "contra": round(float(p[con_i]), 4)})
            p = probs[-1]
            own_rows.append({"version": version, "node": node, "option": opt,
                             "real": opt == d["real"] or (node == "vow" and opt == "Half-hearted (wish)"),
                             "entail": round(float(p[ent_i]), 4), "contra": round(float(p[con_i]), 4)})
        print(f"  {node}", flush=True)
    return win_rows, own_rows


def aggregate(win_rows, method="local"):
    """Turn per-window results into one text score per option.
    max:   strongest support minus strongest contradiction (original; saturates)
    mean:  average (support - contradiction) over all windows
    local: average over windows within 4 verses of the hidden decision (default)"""
    from collections import defaultdict
    groups = defaultdict(list)
    for r in win_rows:
        groups[(r["version"], r["node"], r["option"])].append(r)
    out = []
    for (version, node, opt), rs in groups.items():
        if method == "local":
            near = [r for r in rs if int(r["dist"]) <= 4] or rs
            s = sum(float(r["entail"]) - float(r["contra"]) for r in near) / len(near)
        elif method == "mean":
            s = sum(float(r["entail"]) - float(r["contra"]) for r in rs) / len(rs)
        else:
            s = max(float(r["entail"]) for r in rs) - max(float(r["contra"]) for r in rs)
        out.append({"version": version, "node": node, "option": opt, "signal": round(s, 3),
                    "nli_text": round(min(5.0, max(1.0, 3 + 2 * s)), 2)})
    return out


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    method = sys.argv[sys.argv.index("--method") + 1] if "--method" in sys.argv else "local"
    if "--from-cache" not in sys.argv:
        model = FakeModel() if "--fake" in sys.argv else load_model()
        win_all, own_all = [], []
        for version in ("Alter", "NJPS"):
            print(f"Scoring {version}...")
            verses = json.load(open(f"data/jonah_{version.lower()}.json"))
            w, o = score(model, verses, version)
            win_all += w; own_all += o
        write_csv("data/nli_windows.csv", win_all)
        write_csv("data/nli_own_verse.csv", own_all)
    win_all = list(csv.DictReader(open("data/nli_windows.csv")))
    write_csv("nli_scores.csv", aggregate(win_all, method))
    print(f"Wrote nli_scores.csv (method: {method})" + ("  [FAKE MODEL: test only]" if "--fake" in sys.argv else ""))

"""Monte Carlo simulation of Jonah's decisions and alternate realities.

How it works:
1. trees.py holds the story as a decision tree (built from scoring.md by build_trees.py).
2. At each decision, the weights become probabilities (weight / total).
3. tell_story() walks the tree, picking randomly at each step, until it hits an ending.
4. We tell the story 20,000 times per translation and count the endings.
5. Extra analysis: uncertainty intervals, sensitivity ("which decision matters most"),
   and where stories first break away from the biblical path.

Run:  python3 jonah_sim.py                 your rubric scores      -> results/
      python3 jonah_sim.py --text nli      NLI model's text scores -> results/nli/
      python3 jonah_sim.py --text blend    average of the two      -> results/blend/
"""
import os
import numpy as np
from collections import Counter
from trees import START, TREE_ALTER, TREE_NJPS

N_STORIES = 20000      # stories per translation
N_BATCHES = 500        # uncertainty: how many "possible sets of probabilities" to try
SEED = 34              # fixed seed so results are reproducible (MELC 34)
TREES = {"Alter": TREE_ALTER, "NJPS": TREE_NJPS}


# ---------- turning weights into probabilities ----------

def mean_probs(tree):
    """Best-guess probabilities: weight / total at each decision."""
    probs = {}
    for node, d in tree.items():
        names = list(d["options"])
        w = np.array([d["options"][n]["weight"] for n in names], dtype=float)
        probs[node] = (names, w / w.sum())
    return probs


def sample_probs(tree, rng):
    """One random 'possible world' of probabilities, drawn from a Dirichlet.
    Bigger weights = more evidence = less wobble around the best guess."""
    probs = {}
    for node, d in tree.items():
        names = list(d["options"])
        w = [d["options"][n]["weight"] for n in names]
        probs[node] = (names, rng.dirichlet(w))
    return probs


# ---------- telling stories ----------

def tell_story(tree, probs, rng):
    """Walk the tree from the start until an ending. Returns (path, ending)."""
    node, path = START, []
    while not node.startswith("END:"):
        names, p = probs[node]
        choice = names[rng.choice(len(names), p=p)]
        path.append((node, choice))
        node = tree[node]["options"][choice]["next"]
    return path, node


def first_break(tree, path):
    """The first decision where the story leaves the biblical path (None = never)."""
    for node, choice in path:
        real = tree[node]["real"]
        if real is not None and choice != real:
            return node
    return None


def run(tree, probs, n, rng):
    """Tell n stories and count endings, full paths, and break points."""
    endings, paths, breaks = Counter(), Counter(), Counter()
    for _ in range(n):
        path, end = tell_story(tree, probs, rng)
        endings[end] += 1
        paths[" → ".join(c for _, c in path)] += 1
        breaks[first_break(tree, path)] += 1
    return endings, paths, breaks


# ---------- exact answer (used to check the simulation and for fast analysis) ----------

def exact_endings(tree, probs):
    """Exact ending probabilities by adding up every branch of the tree."""
    memo = {}
    def from_node(node):
        if node.startswith("END:"):
            return {node: 1.0}
        if node not in memo:
            out = Counter()
            names, p = probs[node]
            for name, pr in zip(names, p):
                for end, q in from_node(tree[node]["options"][name]["next"]).items():
                    out[end] += pr * q
            memo[node] = out
        return memo[node]
    return dict(from_node(START))


def headline(endings):
    """The three numbers the write-up focuses on."""
    saved = sum(v for k, v in endings.items() if "Nineveh saved" in k)
    accepts = endings.get("END: Nineveh saved, Jonah accepts", 0.0)
    return {
        "Nineveh saved": saved,
        "Jonah accepts God's point": accepts,
        "Jonah accepts, if Nineveh is saved": accepts / saved if saved else 0.0,
    }


# ---------- uncertainty ----------

def uncertainty(seed=SEED):
    """Draw N_BATCHES possible worlds of probabilities. The same random seed is used
    for Alter and NJPS in each batch, so the comparison is paired (fair)."""
    out = {v: {e: [] for e in ALL_ENDINGS} | {h: [] for h in HEADLINES} for v in TREES}
    out["diff"] = {h: [] for h in HEADLINES}
    for b in range(N_BATCHES):
        hs = {}
        for version, tree in TREES.items():
            ends = exact_endings(tree, sample_probs(tree, np.random.default_rng(seed * 1000 + b)))
            for e in ALL_ENDINGS:
                out[version][e].append(ends.get(e, 0.0))
            hs[version] = headline(ends)
            for h, v in hs[version].items():
                out[version][h].append(v)
        for h in HEADLINES:
            out["diff"][h].append(hs["NJPS"][h] - hs["Alter"][h])
    return {v: {k: np.array(x) for k, x in d.items()} for v, d in out.items()}


def interval(x):
    lo, hi = np.percentile(x, [2.5, 97.5])
    return lo, hi


# ---------- sensitivity ----------

def sensitivity(tree, metric):
    """For each decision, make its key option half as likely and 1.5x as likely,
    and see how much the metric moves. Bigger swing = that decision matters more."""
    base = headline(exact_endings(tree, mean_probs(tree)))[metric]
    rows = []
    for node, d in tree.items():
        if len(d["options"]) < 2:
            continue                       # fixed decisions can't swing
        key = d["real"] or "Accepts God's point"
        vals = []
        for factor in (0.5, 1.5):
            t2 = {n: {**dd, "options": {o: dict(v) for o, v in dd["options"].items()}}
                  for n, dd in tree.items()}
            t2[node]["options"][key]["weight"] *= factor
            vals.append(headline(exact_endings(t2, mean_probs(t2)))[metric])
        rows.append((node, d["verse"], key, min(vals), max(vals)))
    rows.sort(key=lambda r: r[4] - r[3], reverse=True)
    return base, rows


# ---------- where the Text score comes from ----------

def apply_text_mode(mode, trees=None):
    """human = your rubric. nli = NLI model's text score. blend = average of the two.
    Character, Parallels and God scores always stay yours."""
    trees = trees or TREES
    if mode == "human":
        for tree in trees.values():
            for d in tree.values():
                for o in d["options"].values():
                    o["weight"] = sum(o["scores"].values())
        return
    import csv
    nli = {(r["version"], r["node"], r["option"]): float(r["nli_text"])
           for r in csv.DictReader(open("nli_scores.csv"))}
    for version, tree in trees.items():
        for node, d in tree.items():
            for opt, o in d["options"].items():
                s, n = o["scores"], nli[(version, node, opt)]
                text = n if mode == "nli" else (s["text"] + n) / 2
                o["weight"] = text + s["char"] + s["par"] + s["god"]


ALL_ENDINGS = sorted({o["next"] for t in TREES.values() for d in t.values()
                      for o in d["options"].values() if o["next"].startswith("END:")})
HEADLINES = list(headline({}).keys())


if __name__ == "__main__":
    import sys
    import report
    mode = sys.argv[sys.argv.index("--text") + 1] if "--text" in sys.argv else "human"
    assert mode in ("human", "nli", "blend"), "use --text human, nli, or blend"
    apply_text_mode(mode)
    report.OUT = "results" if mode == "human" else f"results/{mode}"
    print(f"Text scores from: {mode}")
    rng = np.random.default_rng(SEED)
    sims, exact = {}, {}
    for version, tree in TREES.items():
        probs = mean_probs(tree)
        sims[version] = run(tree, probs, N_STORIES, rng)
        exact[version] = exact_endings(tree, probs)
        endings = sims[version][0]
        print(f"\n=== {version}: {N_STORIES:,} stories ===")
        for end in sorted(ALL_ENDINGS, key=lambda e: -endings[e]):
            print(f"  {end:40s} simulated {endings[end]/N_STORIES:6.1%}   exact {exact[version].get(end, 0):6.1%}")
    unc = uncertainty()
    sens = {v: {m: sensitivity(t, m) for m in ("Nineveh saved", "Jonah accepts, if Nineveh is saved")}
            for v, t in TREES.items()}
    os.makedirs(report.OUT, exist_ok=True)
    report.write_report(sims, exact, unc, sens)
    print(f"\nWrote {report.OUT}/summary.md and charts")

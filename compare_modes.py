"""Compare your rubric (human) with the NLI model and a 50/50 blend.

Writes results/nli_comparison.md:
  1. How well the NLI text scores agree with yours (correlation)
  2. The options where you and the model disagree most
  3. Headline results under each mode, for both translations

Run after nli_score.py:  python3 compare_modes.py
"""
import copy
import csv
import os
import numpy as np
from jonah_sim import TREES, apply_text_mode, exact_endings, mean_probs, headline, HEADLINES

rows = list(csv.DictReader(open("nli_scores.csv")))
L = ["# NLI vs your scores", "",
     "NLI text score: 1 = the rest of Jonah contradicts the option, 3 = neutral, 5 = supports it "
     "(leave-one-out: the decision's own verses are hidden).", ""]

L += ["## 1. Agreement on the Text column", "", "| Translation | Correlation (Pearson r) | Rank correlation (Spearman) |",
      "|---|---|---|"]
for version, tree in TREES.items():
    h = np.array([tree[r["node"]]["options"][r["option"]]["scores"]["text"] for r in rows if r["version"] == version], float)
    n = np.array([float(r["nli_text"]) for r in rows if r["version"] == version])
    rank = lambda x: np.argsort(np.argsort(x))
    L.append(f"| {version} | {np.corrcoef(h, n)[0, 1]:.2f} | {np.corrcoef(rank(h), rank(n))[0, 1]:.2f} |")
L += ["", "Near 1 = the model agrees with you; near 0 = no relationship; negative = it disagrees.", ""]

# 1b. same agreement check for every way of combining windows
from nli_score import aggregate
wins = list(csv.DictReader(open("data/nli_windows.csv")))
L += ["**By combining method** (Spearman rank correlation with your Text scores):", "",
      "| Method | Alter | NJPS |", "|---|---|---|"]
for method in ("max", "mean", "local"):
    agg = aggregate(wins, method)
    cells = []
    for version, tree in TREES.items():
        rs = [r for r in agg if r["version"] == version]
        h = np.array([tree[r["node"]]["options"][r["option"]]["scores"]["text"] for r in rs], float)
        n = np.array([r["nli_text"] for r in rs])
        rank = lambda x: np.argsort(np.argsort(x, kind="stable"), kind="stable")
        cells.append(f"{np.corrcoef(rank(h), rank(n))[0, 1]:.2f}")
    L.append(f"| {method} | " + " | ".join(cells) + " |")
L.append("")

# 1c. sanity check: with the decision's own verses visible, does the model recognize the real choice?
own = list(csv.DictReader(open("data/nli_own_verse.csv")))
L += ["## Sanity check: model can see the verse", "",
      "If the model works on this text, it should say the verse SUPPORTS the real choice "
      "and CONTRADICTS most alternate choices.", "",
      "| Translation | Real choice supported | Alternates contradicted |", "|---|---|---|"]
for version in TREES:
    real = [r for r in own if r["version"] == version and r["real"] == "True"]
    alt = [r for r in own if r["version"] == version and r["real"] == "False"]
    ok_real = sum(float(r["entail"]) > float(r["contra"]) for r in real)
    ok_alt = sum(float(r["contra"]) > float(r["entail"]) for r in alt)
    L.append(f"| {version} | {ok_real}/{len(real)} | {ok_alt}/{len(alt)} |")
L.append("")

L += ["## 2. Biggest disagreements (Alter)", "", "| Decision | Option | Your Text | NLI Text | Signal (support − contradiction) |",
      "|---|---|---|---|---|"]
alter = [r for r in rows if r["version"] == "Alter"]
gap = lambda r: float(r["nli_text"]) - TREES["Alter"][r["node"]]["options"][r["option"]]["scores"]["text"]
for r in sorted(alter, key=lambda r: -abs(gap(r)))[:12]:
    d = TREES["Alter"][r["node"]]
    L.append(f"| {r['node']} ({d['verse']}) | {r['option']} | {d['options'][r['option']]['scores']['text']} "
             f"| {float(r['nli_text']):.1f} | {float(r['signal']):+.2f} |")

L += ["", "## 3. Results under each mode (best-guess values)", "",
      "| Mode | Translation | " + " | ".join(HEADLINES) + " |", "|---|---|" + "---|" * len(HEADLINES)]
for mode in ("human", "nli", "blend"):
    trees = copy.deepcopy(TREES)
    apply_text_mode(mode, trees)
    for version, tree in trees.items():
        h = headline(exact_endings(tree, mean_probs(tree)))
        L.append(f"| {mode} | {version} | " + " | ".join(f"{h[k]:.1%}" for k in HEADLINES) + " |")
L.append("")
os.makedirs("results", exist_ok=True)
open("results/nli_comparison.md", "w").write("\n".join(L))
print("\n".join(L))

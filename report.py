"""Writes results/summary.md and the charts. Called by jonah_sim.py."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from jonah_sim import TREES, N_STORIES, N_BATCHES, ALL_ENDINGS, HEADLINES, interval

OUT = "results"          # jonah_sim.py changes this for NLI / blend runs
BLUE, ORANGE = "#257de0", "#f47230"          # Alter, NJPS
INK, MUTED, GRID = "#1a1a1a", "#6b6b6b", "#e6e6e6"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": INK, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.spines.left": False})


def pct(x):
    return f"{x:.1%}"


def short(end):
    return end.replace("END: ", "")


def chart_endings(sims, unc):
    order = sorted(ALL_ENDINGS, key=lambda e: sims["Alter"][0][e])
    y = np.arange(len(order))
    fig, ax = plt.subplots(figsize=(8, 5.2))
    for i, (v, c) in enumerate((("Alter", BLUE), ("NJPS", ORANGE))):
        vals = np.array([sims[v][0][e] / N_STORIES for e in order])
        los = np.array([interval(unc[v][e])[0] for e in order])
        his = np.array([interval(unc[v][e])[1] for e in order])
        off = 0.19 if i == 0 else -0.19
        ax.barh(y + off, vals, height=0.34, color=c, label=v)
        ax.errorbar(vals, y + off, xerr=[np.clip(vals - los, 0, None), np.clip(his - vals, 0, None)],
                    fmt="none", ecolor=MUTED, elinewidth=1, capsize=2)
    ax.set_yticks(y, [short(e) for e in order])
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel(f"Share of {N_STORIES:,} simulated stories (lines = 95% uncertainty interval)")
    ax.set_title("How Jonah's story ends: Alter vs NJPS", loc="left", color=INK, fontsize=12)
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout(); fig.savefig(OUT + "/endings_compare.png", dpi=200); plt.close(fig)


def chart_sensitivity(sens):
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
    for ax, metric in zip(axes, ("Nineveh saved", "Jonah accepts, if Nineveh is saved")):
        base, rows = sens["Alter"][metric]
        rows = [r for r in rows if r[4] - r[3] > 0.0005][:8][::-1]
        y = np.arange(len(rows))
        ax.barh(y, [r[4] - r[3] for r in rows], left=[r[3] for r in rows], height=0.55, color=BLUE)
        ax.axvline(base, color=INK, linewidth=1)
        ax.set_yticks(y, [f"{r[0]} ({r[1]})" for r in rows])
        ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
        ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        ax.set_title(f"{metric.replace(', if Nineveh is saved', ' (if saved)')}: baseline {base:.0%}", loc="left", color=INK, fontsize=11)
    fig.suptitle("Which decisions matter most? (Alter; key option weight x0.5 to x1.5)",
                 x=0.01, ha="left", color=INK, fontsize=12)
    fig.tight_layout(); fig.savefig(OUT + "/sensitivity.png", dpi=200); plt.close(fig)


def chart_breaks(sims):
    breaks = sims["Alter"][2]
    tree = TREES["Alter"]
    items = sorted(((k, v) for k, v in breaks.items() if k), key=lambda kv: kv[1])[-10:]
    y = np.arange(len(items))
    fig, ax = plt.subplots(figsize=(8, 4.4))
    ax.barh(y, [v / N_STORIES for _, v in items], height=0.55, color=BLUE)
    ax.set_yticks(y, [f"{k} ({tree[k]['verse']})" for k, _ in items])
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.set_title("Where alternate realities split off from the biblical story (Alter)",
                 loc="left", color=INK, fontsize=12)
    ax.set_xlabel("Share of stories whose first departure from the Bible is here")
    fig.tight_layout(); fig.savefig(OUT + "/breakpoints.png", dpi=200); plt.close(fig)


def write_report(sims, exact, unc, sens):
    chart_endings(sims, unc); chart_sensitivity(sens); chart_breaks(sims)
    L = ["# Results", "",
         f"{N_STORIES:,} simulated stories per translation. Uncertainty intervals come from "
         f"{N_BATCHES} Dirichlet draws of the probabilities (paired between translations).", "",
         "## Headline numbers", "",
         "| Measure | Alter | NJPS | NJPS − Alter |", "|---|---|---|---|"]
    for h in HEADLINES:
        a, n, d = unc["Alter"][h], unc["NJPS"][h], unc["diff"][h]
        ea = {"Alter": exact["Alter"], "NJPS": exact["NJPS"]}
        from jonah_sim import headline
        ha, hn = headline(ea["Alter"]), headline(ea["NJPS"])
        lo_a, hi_a = interval(a); lo_n, hi_n = interval(n); lo_d, hi_d = interval(d)
        L.append(f"| {h} | {pct(ha[h])} ({pct(lo_a)}–{pct(hi_a)}) | {pct(hn[h])} ({pct(lo_n)}–{pct(hi_n)}) "
                 f"| {hn[h]-ha[h]:+.1%} ({lo_d:+.1%} to {hi_d:+.1%}) |")
    L += ["", "Numbers are best-guess values; brackets are 95% uncertainty intervals.", "",
          "## Every ending", "", "| Ending | Alter (simulated) | Alter (exact) | NJPS (simulated) | NJPS (exact) |",
          "|---|---|---|---|---|"]
    for e in sorted(ALL_ENDINGS, key=lambda e: -sims["Alter"][0][e]):
        L.append(f"| {short(e)} | {pct(sims['Alter'][0][e]/N_STORIES)} | {pct(exact['Alter'].get(e,0))} "
                 f"| {pct(sims['NJPS'][0][e]/N_STORIES)} | {pct(exact['NJPS'].get(e,0))} |")
    L += ["", "Simulated and exact should agree within about 0.5 points. That checks the code.", "",
          "## Most common full storylines (Alter)", ""]
    for p, c in sims["Alter"][1].most_common(5):
        L.append(f"- {pct(c/N_STORIES)}: {p}")
    br = sims["Alter"][2]
    tree = TREES["Alter"]
    L += ["", "## Where stories break from the biblical path (Alter)", "",
          f"Stories that follow the Bible exactly up to God's final question: {pct(br[None]/N_STORIES)}", ""]
    for k, v in sorted(((k, v) for k, v in br.items() if k), key=lambda kv: -kv[1])[:6]:
        L.append(f"- {k} ({tree[k]['verse']}): {pct(v/N_STORIES)}")
    for metric in ("Nineveh saved", "Jonah accepts, if Nineveh is saved"):
        base, rows = sens["Alter"][metric]
        L += ["", f"## Sensitivity: {metric} (Alter, baseline {pct(base)})", "",
              "| Decision | Option changed | Range when weight x0.5 to x1.5 | Swing |", "|---|---|---|---|"]
        for node, verse, key, lo, hi in rows[:6]:
            L.append(f"| {node} ({verse}) | {key} | {pct(lo)} – {pct(hi)} | {hi-lo:.1%} |")
    L += ["", "## Charts", "", "- `endings_compare.png`", "- `sensitivity.png`", "- `breakpoints.png`", ""]
    open(OUT + "/summary.md", "w").write("\n".join(L))

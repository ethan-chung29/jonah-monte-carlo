"""Try your own reading of Jonah without editing any files.

Change how likely one option is, and see how the main results move.
Results are exact (calculated from every branch of the tree), so they appear instantly.

Examples:
    python3 try_reading.py --list                       # every decision and option, with its weight
    python3 try_reading.py --list relent                # just one decision
    python3 try_reading.py relent "Relents" 8           # a less merciful God (weight 20 -> 8)
    python3 try_reading.py final "Accepts God's point" 18   # a Jonah who learns
    python3 try_reading.py call "Flee" 30 --version NJPS

A weight is the option's total score (four 1-5 scores, so 4 to 20). Higher = more likely.
Probability = weight / sum of the weights for that decision.
"""
import argparse
import copy
import sys
from jonah_sim import TREES, exact_endings, mean_probs, headline


def show(tree, only=None):
    for node, d in tree.items():
        if only and node != only:
            continue
        total = sum(o["weight"] for o in d["options"].values())
        print(f"\n{node}  ({d['title']})")
        for opt, o in d["options"].items():
            real = "  <- what the Bible says" if opt == d["real"] else ""
            print(f"   {o['weight']:>5g}  {o['weight'] / total:5.0%}  \"{opt}\"{real}")


def results(tree):
    return headline(exact_endings(tree, mean_probs(tree)))


def main():
    ap = argparse.ArgumentParser(description="Try your own reading of Jonah.")
    ap.add_argument("decision", nargs="?", help="decision name, e.g. relent (see --list)")
    ap.add_argument("option", nargs="?", help='option name in quotes, e.g. "Relents"')
    ap.add_argument("weight", nargs="?", type=float, help="new weight (4 to 20 on the rubric scale)")
    ap.add_argument("--version", default="Alter", choices=list(TREES), help="translation (default Alter)")
    ap.add_argument("--list", nargs="?", const="", metavar="DECISION", help="list decisions and options")
    a = ap.parse_args()
    tree = TREES[a.version]

    if a.list is not None:
        show(tree, a.list or None)
        return
    if a.decision is None or a.option is None or a.weight is None:
        ap.print_help()
        return
    if a.decision not in tree:
        sys.exit(f"No decision called '{a.decision}'. Run: python3 try_reading.py --list")
    if a.option not in tree[a.decision]["options"]:
        names = ", ".join(f'"{o}"' for o in tree[a.decision]["options"])
        sys.exit(f"No option called \"{a.option}\" in {a.decision}. Options: {names}")
    if a.weight <= 0:
        sys.exit("The weight must be above 0.")

    before = results(tree)
    old = tree[a.decision]["options"][a.option]["weight"]
    new_tree = copy.deepcopy(tree)
    new_tree[a.decision]["options"][a.option]["weight"] = a.weight
    after = results(new_tree)

    print(f"\n{a.version}: {a.decision} -> \"{a.option}\" weight {old:g} -> {a.weight:g}")
    show(new_tree, a.decision)
    print(f"\n{'Result':40s} {'Before':>8} {'After':>8} {'Change':>9}")
    for k in before:
        print(f"{k:40s} {before[k]:8.1%} {after[k]:8.1%} {after[k] - before[k]:+8.1%}")
    print("\nNothing was saved. To make a change permanent, edit scoring.md, then run build_trees.py and jonah_sim.py.")


if __name__ == "__main__":
    main()

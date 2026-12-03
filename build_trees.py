"""Read scoring.md and write trees.py (TREE_ALTER and TREE_NJPS).

Run this every time you change a score in scoring.md:
    python3 build_trees.py
"""
import re
import pprint

text = open("scoring.md").read()
sections = re.split(r"^### \d+\. ", text, flags=re.M)[1:]

def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]

alter, njps = {}, {}
for sec in sections:
    head = sec.split("\n", 1)[0]
    node = head.split(":")[0]
    title = head.split(":", 1)[1].split("**")[0].strip()
    verse = re.search(r"\(([^)]*)\)", title).group(1)
    rows = [cells(r) for r in sec.split("\n")
            if r.startswith("|") and not r.startswith("|---") and not r.startswith("| Option")]
    main = [r for r in rows if len(r) == 10]
    nj = {r[0]: r for r in rows if len(r) == 6}

    for tree, version in ((alter, "Alter"), (njps, "NJPS")):
        options, real = {}, None
        for opt, is_real, typ, nxt, reality, *_s, total in main:
            if total == "excluded":
                continue
            src = nj[opt][1:5] if (version == "NJPS" and opt in nj) else _s
            scores = dict(zip(("text", "char", "par", "god"), map(int, src)))
            weight = sum(scores.values())
            options[opt] = {"weight": weight, "next": nxt, "type": typ, "reality": reality, "scores": scores}
            if is_real == "yes" or is_real == version:
                real = opt
        tree[node] = {"title": title, "verse": verse, "real": real, "options": options}

with open("trees.py", "w") as f:
    f.write('"""Made by build_trees.py from scoring.md. Do not edit by hand; edit scoring.md and rebuild."""\n\n')
    f.write('START = "call"\n\n')
    f.write("TREE_ALTER = " + pprint.pformat(alter, width=110, sort_dicts=False) + "\n\n")
    f.write("TREE_NJPS = " + pprint.pformat(njps, width=110, sort_dicts=False) + "\n")

# checks
for name, tree in (("Alter", alter), ("NJPS", njps)):
    for node, d in tree.items():
        for opt, o in d["options"].items():
            assert o["next"] in tree or o["next"].startswith("END:"), (node, opt, o["next"])
    print(f"{name}: {len(tree)} decisions, {sum(len(d['options']) for d in tree.values())} options, all links OK")
diff = [(n, o) for n in alter for o in alter[n]["options"]
        if alter[n]["options"][o]["weight"] != njps[n]["options"][o]["weight"]]
print("Options with different weights in NJPS:", len(diff))
for n, o in diff:
    print(f"  {n:12s} {o:32s} Alter {alter[n]['options'][o]['weight']:2d}  NJPS {njps[n]['options'][o]['weight']:2d}")

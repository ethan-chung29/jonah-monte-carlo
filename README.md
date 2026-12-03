# jonah-monte-carlo
Monte Carlo simulation of Jonah's decisions and alternate realities (MELC 34, Hebrew Bible).

The Book of Jonah is modeled as a tree of 24 decisions. Each option gets a weight from a 1–5 scoring rubric (text, character, biblical parallels, God's behavior), scored separately for Alter (2018) and NJPS (1985) where the translations differ. The story is simulated 20,000 times per translation.

## Files
- `scoring.md`: every decision, option, alternate reality, and score (the source of truth)
- `build_trees.py`: turns `scoring.md` into `trees.py`
- `jonah_sim.py`: the simulation, uncertainty intervals, and sensitivity analysis
- `report.py`: writes `results/summary.md` and the charts
- `results/`: output

## Run
```
source .venv/bin/activate
python3 build_trees.py     # only after changing scoring.md
python3 jonah_sim.py
```

## NLI check (optional)
A natural language inference model scores how well the *rest* of Jonah supports each option, with that decision's own verses hidden (leave-one-out). It replaces or blends with the rubric's Text column; Character, Parallels and God stay human-scored.
```
pip install sentence-transformers   # one time
python3 jonah_text.py               # one time: NJPS from Sefaria + Alter wording swaps -> data/ (not committed)
python3 nli_score.py                # writes nli_scores.csv
python3 compare_modes.py            # results/nli_comparison.md
python3 jonah_sim.py --text nli     # or --text blend
```

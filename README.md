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

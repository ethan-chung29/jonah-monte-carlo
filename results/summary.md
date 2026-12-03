# Results

20,000 simulated stories per translation. Uncertainty intervals come from 500 Dirichlet draws of the probabilities (paired between translations).

## Headline numbers

| Measure | Alter | NJPS | NJPS − Alter |
|---|---|---|---|
| Nineveh saved | 13.0% (7.4%–20.1%) | 12.3% (6.9%–19.1%) | -0.6% (-1.0% to -0.4%) |
| Jonah accepts God's point | 1.1% (0.4%–2.0%) | 1.0% (0.4%–1.9%) | -0.0% (-0.1% to +0.0%) |
| Jonah accepts, if Nineveh is saved | 8.1% (3.9%–14.3%) | 8.3% (4.0%–14.3%) | +0.1% (-0.3% to +0.5%) |

Numbers are best-guess values; brackets are 95% uncertainty intervals.

## Every ending

| Ending | Alter (simulated) | Alter (exact) | NJPS (simulated) | NJPS (exact) |
|---|---|---|---|---|
| Nineveh destroyed | 30.3% | 30.3% | 30.7% | 30.9% |
| Jonah replaced | 21.3% | 21.0% | 21.0% | 21.0% |
| Nineveh never warned | 16.4% | 16.9% | 17.2% | 16.9% |
| Nineveh spared for now | 9.3% | 9.1% | 9.0% | 9.1% |
| Ship lost | 8.0% | 7.9% | 7.8% | 7.9% |
| Nineveh saved, Jonah bitter | 3.9% | 4.0% | 3.5% | 3.4% |
| Nineveh saved, Jonah leaves | 3.7% | 3.8% | 3.8% | 3.8% |
| Nineveh saved, Jonah rejoices | 3.0% | 3.0% | 3.1% | 3.1% |
| Jonah dies in the sea | 1.7% | 1.8% | 1.8% | 1.8% |
| Nineveh saved, Jonah silent | 1.2% | 1.2% | 1.1% | 1.0% |
| Nineveh saved, Jonah accepts | 1.1% | 1.1% | 1.0% | 1.0% |

Simulated and exact should agree within about 0.5 points. That checks the code.

## Most common full storylines (Alter)

- 15.3%: Ask to die / quit
- 4.9%: Argue, then go → Says nothing
- 3.5%: Argue, then go → Five-word warning → Ignore the warning
- 3.4%: Obey at once → Says nothing
- 2.7%: Obey at once → Five-word warning → Ignore the warning

## Where stories break from the biblical path (Alter)

Stories that follow the Bible exactly up to God's final question: 0.0%

- call (1:3): 72.4%
- destination (1:3): 10.7%
- sleep (1:5): 6.5%
- sailors_pray (1:5): 3.4%
- captain (1:6): 3.1%
- identity (1:9): 1.1%

## Sensitivity: Nineveh saved (Alter, baseline 13.0%)

| Decision | Option changed | Range when weight x0.5 to x1.5 | Swing |
|---|---|---|---|
| relent (3:10) | Relents | 8.7% – 15.6% | 6.9% |
| king (3:6–9) | Full decree, animals included | 11.6% – 13.9% | 2.3% |
| people (3:5) | Trust God, fast, wear sackcloth | 11.7% – 13.9% | 2.2% |
| sermon (3:4) | Five-word warning | 12.0% – 13.6% | 1.6% |
| call (1:3) | Flee | 12.5% – 13.7% | 1.2% |
| second_call (3:1–3) | Goes to Nineveh | 12.5% – 13.3% | 0.8% |

## Sensitivity: Jonah accepts, if Nineveh is saved (Alter, baseline 8.1%)

| Decision | Option changed | Range when weight x0.5 to x1.5 | Swing |
|---|---|---|---|
| final (4:10–11) | Accepts God's point | 4.6% – 10.9% | 6.3% |
| reaction (4:1–3) | Angry, asks to die | 5.6% – 9.6% | 4.0% |
| wait (4:5) | Waits on the hill | 5.9% – 9.3% | 3.5% |
| sleep (1:5) | Sleeps in the hold | 8.1% – 8.1% | 0.0% |
| lots (1:7) | Lot falls on Jonah | 8.1% – 8.1% | 0.0% |
| prayer (2:2–10) | Prays | 8.1% – 8.1% | 0.0% |

## Charts

- `endings_compare.png`
- `sensitivity.png`
- `breakpoints.png`

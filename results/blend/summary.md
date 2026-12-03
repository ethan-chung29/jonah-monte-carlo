# Results

20,000 simulated stories per translation. Uncertainty intervals come from 500 Dirichlet draws of the probabilities (paired between translations).

## Headline numbers

| Measure | Alter | NJPS | NJPS − Alter |
|---|---|---|---|
| Nineveh saved | 11.9% (6.6%–18.8%) | 11.3% (6.1%–17.8%) | -0.6% (-1.0% to -0.4%) |
| Jonah accepts God's point | 0.9% (0.3%–1.7%) | 0.8% (0.3%–1.6%) | -0.0% (-0.1% to +0.0%) |
| Jonah accepts, if Nineveh is saved | 7.4% (3.4%–13.4%) | 7.5% (3.5%–13.3%) | +0.0% (-0.4% to +0.4%) |

Numbers are best-guess values; brackets are 95% uncertainty intervals.

## Every ending

| Ending | Alter (simulated) | Alter (exact) | NJPS (simulated) | NJPS (exact) |
|---|---|---|---|---|
| Nineveh destroyed | 30.9% | 31.0% | 31.5% | 31.8% |
| Jonah replaced | 21.5% | 21.1% | 21.2% | 21.1% |
| Nineveh never warned | 17.4% | 17.9% | 17.9% | 17.9% |
| Nineveh spared for now | 9.0% | 9.1% | 9.2% | 9.0% |
| Ship lost | 7.7% | 7.4% | 7.1% | 7.3% |
| Nineveh saved, Jonah leaves | 3.7% | 3.7% | 3.7% | 3.7% |
| Nineveh saved, Jonah bitter | 3.5% | 3.6% | 3.1% | 3.0% |
| Nineveh saved, Jonah rejoices | 2.9% | 2.9% | 3.2% | 3.0% |
| Jonah dies in the sea | 1.6% | 1.6% | 1.6% | 1.6% |
| Nineveh saved, Jonah silent | 1.0% | 0.9% | 0.7% | 0.8% |
| Nineveh saved, Jonah accepts | 0.9% | 0.9% | 0.8% | 0.8% |

Simulated and exact should agree within about 0.5 points. That checks the code.

## Most common full storylines (Alter)

- 15.4%: Ask to die / quit
- 5.2%: Argue, then go → Says nothing
- 4.0%: Obey at once → Says nothing
- 3.3%: Argue, then go → Five-word warning → Ignore the warning
- 2.8%: Obey at once → Five-word warning → Ignore the warning

## Where stories break from the biblical path (Alter)

Stories that follow the Bible exactly up to God's final question: 0.0%

- call (1:3): 74.0%
- destination (1:3): 10.8%
- sleep (1:5): 7.1%
- sailors_pray (1:5): 2.8%
- captain (1:6): 2.6%
- identity (1:9): 0.8%

## Sensitivity: Nineveh saved (Alter, baseline 11.9%)

| Decision | Option changed | Range when weight x0.5 to x1.5 | Swing |
|---|---|---|---|
| relent (3:10) | Relents | 7.8% – 14.4% | 6.6% |
| king (3:6–9) | Full decree, animals included | 10.7% – 12.8% | 2.1% |
| people (3:5) | Trust God, fast, wear sackcloth | 10.8% – 12.7% | 1.9% |
| sermon (3:4) | Five-word warning | 11.0% – 12.5% | 1.5% |
| call (1:3) | Flee | 11.4% – 12.5% | 1.1% |
| second_call (3:1–3) | Goes to Nineveh | 11.5% – 12.2% | 0.7% |

## Sensitivity: Jonah accepts, if Nineveh is saved (Alter, baseline 7.4%)

| Decision | Option changed | Range when weight x0.5 to x1.5 | Swing |
|---|---|---|---|
| final (4:10–11) | Accepts God's point | 4.2% – 9.9% | 5.7% |
| reaction (4:1–3) | Angry, asks to die | 5.0% – 8.9% | 3.9% |
| wait (4:5) | Waits on the hill | 5.2% – 8.6% | 3.4% |
| king (3:6–9) | Full decree, animals included | 7.4% – 7.4% | 0.0% |
| people (3:5) | Trust God, fast, wear sackcloth | 7.4% – 7.4% | 0.0% |
| call (1:3) | Flee | 7.4% – 7.4% | 0.0% |

## Charts

- `endings_compare.png`
- `sensitivity.png`
- `breakpoints.png`

# Results

20,000 simulated stories per translation. Uncertainty intervals come from 500 Dirichlet draws of the probabilities (paired between translations).

## Headline numbers

| Measure | Alter | NJPS | NJPS − Alter |
|---|---|---|---|
| Nineveh saved | 13.4% (7.5%–20.6%) | 12.7% (7.0%–19.6%) | -0.7% (-1.1% to -0.4%) |
| Jonah accepts God's point | 1.1% (0.4%–2.0%) | 1.0% (0.4%–1.9%) | -0.0% (-0.1% to +0.0%) |
| Jonah accepts, if Nineveh is saved | 7.9% (3.8%–14.0%) | 8.0% (3.9%–14.0%) | +0.1% (-0.3% to +0.4%) |

Numbers are best-guess values; brackets are 95% uncertainty intervals.

## Every ending

| Ending | Alter (simulated) | Alter (exact) | NJPS (simulated) | NJPS (exact) |
|---|---|---|---|---|
| Nineveh destroyed | 30.7% | 30.7% | 31.2% | 31.4% |
| Jonah replaced | 21.4% | 21.1% | 21.0% | 21.1% |
| Nineveh never warned | 16.5% | 17.0% | 17.3% | 17.0% |
| Nineveh spared for now | 8.6% | 8.4% | 8.5% | 8.4% |
| Ship lost | 7.7% | 7.7% | 7.6% | 7.7% |
| Nineveh saved, Jonah leaves | 4.0% | 4.0% | 4.0% | 4.0% |
| Nineveh saved, Jonah bitter | 3.9% | 4.0% | 3.5% | 3.4% |
| Nineveh saved, Jonah rejoices | 3.2% | 3.1% | 3.3% | 3.3% |
| Jonah dies in the sea | 1.7% | 1.7% | 1.7% | 1.7% |
| Nineveh saved, Jonah silent | 1.2% | 1.2% | 1.0% | 1.0% |
| Nineveh saved, Jonah accepts | 1.1% | 1.1% | 1.0% | 1.0% |

Simulated and exact should agree within about 0.5 points. That checks the code.

## Most common full storylines (Alter)

- 15.4%: Ask to die / quit
- 4.9%: Argue, then go → Says nothing
- 3.5%: Argue, then go → Five-word warning → Ignore the warning
- 3.4%: Obey at once → Says nothing
- 2.7%: Obey at once → Five-word warning → Ignore the warning

## Where stories break from the biblical path (Alter)

Stories that follow the Bible exactly up to God's final question: 0.0%

- call (1:3): 72.5%
- destination (1:3): 11.1%
- sleep (1:5): 6.3%
- sailors_pray (1:5): 3.3%
- captain (1:6): 3.0%
- confess (1:12): 1.1%

## Sensitivity: Nineveh saved (Alter, baseline 13.4%)

| Decision | Option changed | Range when weight x0.5 to x1.5 | Swing |
|---|---|---|---|
| relent (3:10) | Relents | 9.0% – 16.0% | 7.0% |
| king (3:6–9) | Full decree, animals included | 11.9% – 14.3% | 2.4% |
| people (3:5) | Trust God, fast, wear sackcloth | 12.1% – 14.3% | 2.2% |
| sermon (3:4) | Five-word warning | 12.4% – 14.0% | 1.7% |
| call (1:3) | Flee | 12.9% – 14.1% | 1.2% |
| second_call (3:1–3) | Goes to Nineveh | 12.9% – 13.7% | 0.9% |

## Sensitivity: Jonah accepts, if Nineveh is saved (Alter, baseline 7.9%)

| Decision | Option changed | Range when weight x0.5 to x1.5 | Swing |
|---|---|---|---|
| final (4:10–11) | Accepts God's point | 4.5% – 10.6% | 6.1% |
| reaction (4:1–3) | Angry, asks to die | 5.4% – 9.4% | 4.0% |
| wait (4:5) | Waits on the hill | 5.7% – 9.1% | 3.4% |
| call (1:3) | Flee | 7.9% – 7.9% | 0.0% |
| king (3:6–9) | Full decree, animals included | 7.9% – 7.9% | 0.0% |
| sleep (1:5) | Sleeps in the hold | 7.9% – 7.9% | 0.0% |

## Charts

- `endings_compare.png`
- `sensitivity.png`
- `breakpoints.png`

# NLI vs your scores

NLI text score: 1 = the rest of Jonah contradicts the option, 3 = neutral, 5 = supports it (leave-one-out: the decision's own verses are hidden).

## 1. Agreement on the Text column

| Translation | Correlation (Pearson r) | Rank correlation (Spearman) |
|---|---|---|
| Alter | 0.11 | 0.16 |
| NJPS | 0.12 | 0.13 |

Near 1 = the model agrees with you; near 0 = no relationship; negative = it disagrees.

**By combining method** (Spearman rank correlation with your Text scores):

| Method | Alter | NJPS |
|---|---|---|
| max | 0.07 | 0.06 |
| mean | 0.09 | 0.08 |
| local | 0.07 | 0.09 |

## Sanity check: model can see the verse

If the model works on this text, it should say the verse SUPPORTS the real choice and CONTRADICTS most alternate choices.

| Translation | Real choice supported | Alternates contradicted |
|---|---|---|
| Alter | 17/23 | 35/39 |
| NJPS | 18/23 | 35/39 |

## 2. Biggest disagreements (Alter)

| Decision | Option | Your Text | NLI Text | Signal (support − contradiction) |
|---|---|---|---|---|
| call (1:3) | Flee | 5 | 1.0 | -1.00 |
| confess (1:12) | Tells them to throw him in | 5 | 1.3 | -0.83 |
| prayer (2:2–10) | Prays | 5 | 1.3 | -0.83 |
| reply (4:9) | Insists he's angry / grieved | 5 | 1.8 | -0.60 |
| release (2:11) | Spat onto dry land | 5 | 1.9 | -0.57 |
| captain (1:6) | Does not pray (text silent) | 4 | 1.0 | -0.99 |
| king (3:6–9) | Full decree, animals included | 5 | 2.1 | -0.44 |
| relent (3:10) | Relents | 5 | 2.2 | -0.42 |
| fish (2:1) | Fish swallows Jonah | 5 | 2.2 | -0.40 |
| rowing (1:13) | Row, fail, then throw him | 5 | 2.2 | -0.37 |
| reaction (4:1–3) | Angry, asks to die | 5 | 2.3 | -0.34 |
| destination (1:3) | Ship to Tarshish | 5 | 2.3 | -0.33 |

## 3. Results under each mode (best-guess values)

| Mode | Translation | Nineveh saved | Jonah accepts God's point | Jonah accepts, if Nineveh is saved |
|---|---|---|---|---|
| human | Alter | 13.0% | 1.1% | 8.1% |
| human | NJPS | 12.3% | 1.0% | 8.3% |
| nli | Alter | 9.6% | 0.7% | 7.6% |
| nli | NJPS | 9.0% | 0.7% | 7.7% |
| blend | Alter | 11.2% | 0.9% | 7.9% |
| blend | NJPS | 10.5% | 0.8% | 8.0% |

# Replaying Jonah: A Monte Carlo Study of Choice, Mercy, and Translation

**Ethan Chung** · MELC 34: Hebrew Bible in Translation · UC Berkeley, Fall 2026

What happens if the Book of Jonah is replayed 20,000 times and every character's choice is allowed to go differently? This repository holds the full write-up (below), the scored decision tree behind it, and the code, which you can run yourself in about ten minutes.

**Contents**
1. [Run it yourself: a guided walkthrough](#run-it-yourself-a-guided-walkthrough)
2. [What's in this repository](#whats-in-this-repository)
3. [The write-up](#introduction)

---

## Run it yourself: a guided walkthrough

No programming experience is needed. Each step is one command to copy and paste. The commands are for a Mac; Windows differences are noted.

### Step 0: What you need

- **Python 3.10 or newer.** To check, open **Terminal** (press Cmd + Space, type "Terminal", press Enter), then type `python3 --version` and press Enter. If it prints `Python 3.10` or higher, you're set. If not, install Python from [python.org/downloads](https://www.python.org/downloads/).
  - *Windows:* use the **Command Prompt**, and type `python` wherever these steps say `python3`.

### Step 1: Download the project

On this page, click the green **Code** button, then **Download ZIP**. Unzip it, which gives you a folder called `jonah-monte-carlo-main`. Then move into that folder in Terminal. Type `cd ` (with a space after it), drag the folder onto the Terminal window, and press Enter.

*If you use git:* `git clone https://github.com/ethan-chung29/jonah-monte-carlo.git` and then `cd jonah-monte-carlo`.

### Step 2: Install the two libraries the code uses (one time)

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

This creates a private Python setup inside the folder and installs NumPy and Matplotlib. It takes about a minute.
*Windows:* the second line is `.venv\Scripts\activate`.

If you close Terminal and come back later, run `source .venv/bin/activate` again from inside the folder before the next steps.

### Step 3: Run the simulation

```
python3 jonah_sim.py
```

It tells the story 20,000 times for each translation (Alter and NJPS), then prints how often each ending happened. For every ending it shows two numbers side by side: the simulated share and the exact probability. Their match checks the code. It takes about 10–30 seconds.

### Step 4: Look at the results

```
open results
```

*Windows:* `start results`

- `summary.md`: every number in the write-up, with 95% uncertainty intervals
- `endings_compare.png`: how often each ending happens, Alter vs NJPS
- `sensitivity.png`: which decisions the story depends on most
- `breakpoints.png`: where the simulated stories first leave the biblical path

### Step 5: Try your own reading of Jonah

This is the interesting part. Each option in the story has a **weight**, which is its total score on four questions (each 1–5). A higher weight makes it more likely. `try_reading.py` lets you change any weight and see the results move instantly. Nothing is saved.

See every decision and its options:

```
python3 try_reading.py --list
```

A few readings to try:

| If you think... | Run this |
|---|---|
| God is less merciful | `python3 try_reading.py relent "Relents" 8` |
| Jonah learns his lesson at the end | `python3 try_reading.py final "Accepts God's point" 18` |
| Nineveh's repentance is half-hearted | `python3 try_reading.py people "Some repent" 18` |
| Jonah is even more likely to run | `python3 try_reading.py call "Flee" 30` |
| ...and in the NJPS model instead | add `--version NJPS` to the end of any line |

Each run prints the decision's new probabilities, then the main results before and after the change. You'll see one of the project's findings for yourself. Changing almost any decision before chapter 4 leaves "Jonah accepts, if Nineveh is saved" exactly where it was. Only the chapter 4 decisions (`reaction`, `wait`, `final`) move it.

### Step 6 (optional): Change a score permanently

Every score, with a one-line reason for it, is in **`scoring.md`**. You can open it in any text editor. To change one:

1. Edit a number in that option's row, and update the **Total** column to match.
2. Rebuild the tree with `python3 build_trees.py`. It checks that every link in the story still works.
3. Rerun everything with `python3 jonah_sim.py`. The files in `results/` are replaced with your version.

To get the original results back, download the project again.

### Step 7 (optional): The AI language-model check

The write-up's "Robustness check" section re-scores the text evidence with an AI model. To reproduce it (this needs a roughly 700 MB model download):

```
pip install -r requirements-nli.txt
python3 jonah_text.py
python3 nli_score.py
python3 compare_modes.py
python3 jonah_sim.py --text blend
```

`jonah_text.py` downloads the NJPS text of Jonah from Sefaria into a local `data/` folder. That folder is not included in the repository because the translations are copyrighted. The results this step produced are already included in `results/nli_comparison.md` and `results/blend/`, so you can read them without running anything.

---

## What's in this repository

| File | What it is |
|---|---|
| `README.md` | This guide and the full write-up |
| `scoring.md` | **The source of everything:** all 24 decisions with verses, every option and its alternate reality, the 1–5 scores with reasons, NJPS scores where the translations differ, and a change log |
| `jonah_sim.py` | The main simulation: 20,000 stories per translation, exact check, uncertainty intervals, sensitivity analysis |
| `try_reading.py` | Change one option's weight and see the results move (Step 5) |
| `build_trees.py` | Turns `scoring.md` into `trees.py`, and checks every link in the story |
| `trees.py` | The decision tree as Python data (generated; don't edit by hand) |
| `report.py` | Writes `results/summary.md` and draws the charts (used by `jonah_sim.py`) |
| `jonah_text.py`, `nli_score.py`, `compare_modes.py`, `nli_scores.csv` | The optional AI language-model check (Step 7) |
| `results/` | All outputs: `summary.md`, the three charts, and `nli_comparison.md`; `results/blend/` holds the same outputs using the blended scores |
| `requirements.txt`, `requirements-nli.txt` | The Python libraries to install |

---

## Introduction

The Book of Jonah tells one version of events, but at almost every turn someone could have chosen differently. Jonah could have obeyed, the sailors could have refused to throw him overboard, Nineveh could have ignored the warning, and God could have destroyed the city anyway. The book itself invites this kind of thinking: the king of Nineveh says “who knows” whether God will relent (3:9), and the story ends on a question to Jonah that is never answered (4:11).

This project asks what happens if Jonah’s story is replayed thousands of times and every choice is allowed to vary. Which outcomes stay stable, which ones fall apart, and does it matter whether the story is read in Robert Alter’s translation or the NJPS?

To answer this, I turned the book into a decision tree with 24 choice points and about 60 alternate realities. I gave each option a probability based on textual evidence, and ran the story 20,000 times per translation with a Monte Carlo simulation.

**Claim:** the book’s real uncertainty lies in God’s mercy (3:10) and in Jonah’s final response (chapter 4), not in Jonah’s earlier actions or in the wording of a particular translation. Under every version of the model, Jonah’s own ending depends only on chapter 4, and the Alter and NJPS models differ by less than one percentage point. The simulation also shows that the biblical outcome is deliberately improbable, which supports reading Jonah as a satire about a prophet who cannot accept mercy for his enemies.

## The text and the two translations

I compared Robert Alter’s *The Hebrew Bible* (2018), Jonah on pp. 1289–1298, with the NJPS *Tanakh* (1985), Jonah on pp. 825–828. Both use Hebrew verse numbering, so the fish swallows Jonah at 2:1 and spits him out at 2:11. The table lists the wording differences that change how a choice can be read.

| Verse | Alter | NJPS | Why it matters for the model |
| --- | --- | --- | --- |
| 1:3 | flees “from before the LORD” | flees “from the LORD’s service” | Running from God’s presence vs quitting a job |
| 1:3–5 | Jonah “goes down” three times | the chain is broken (“went aboard”) | In Alter, fleeing is a pattern, not one slip |
| 2:10 | “let me sacrifice… let me pay” | “will sacrifice… will perform” | A wish vs a promise: is Jonah changed after the fish? |
| 3:3 | “a great city of God’s” | “an enormously large city” | Alter hints that God cares about Nineveh |
| 3:5 | Nineveh “trusted” God | Nineveh “believed” God | Taking the threat seriously vs converting |
| 4:1, 4:4, 4:9 | “incensed”, “good and angry” | “grieved”, “that deeply grieved” | An angry Jonah vs a grieving Jonah |
| 4:10–11 | God “had pity” | God “cared about” | How strongly God’s final argument lands |

The most important difference is Jonah’s emotion in chapter 4. Alter’s Jonah is angry and throws God’s words back at him, adding “to the point of death” (4:9). NJPS’s Jonah is grieved, which makes him seem hurt rather than defiant. I expected this difference to change how likely Jonah is to accept God’s point at the end, so I scored those decisions separately for each translation.

## Method

**1. Decision points.** I read Jonah closely and listed 24 moments where a character could have acted differently, from Jonah’s response to the call (1:3) to his unanswered reply to God (4:11). Three of them are God’s actions that the book presents as certain: sending the fish (2:1), releasing Jonah (2:11), and the lesson of the plant (4:6–8). I kept those as fixed steps.

**2. Alternate realities.** For each decision I wrote the real choice plus one to four alternatives, about 60 options in all. Each alternative does one of three things:

- **Rejoins** the real story after a small change. Example: Jonah argues with God like Moses (Exod 3–4), then goes anyway.
- **Skips ahead**, so some events never happen. Example: Jonah obeys at once, so there is no storm and no sailors.
- **Ends the story** in a new way. Example: the sailors refuse to throw Jonah overboard and the ship sinks.

This gives 11 possible endings, from “Nineveh destroyed” to “Nineveh saved, Jonah accepts God’s point.”

**3. Scoring.** I scored every option from 1 to 5 on four questions:

- **Text:** does the book show or hint at it?
- **Character:** does it fit how this character acts elsewhere in the book?
- **Parallels:** do other biblical figures do this (Moses, Elijah, David, kings who punish prophets)?
- **God:** does God’s behavior in the book allow it?

The four scores add up to a weight, and each option’s probability is its weight divided by the total for that decision. For example, Jonah’s response to the call scored 16 for fleeing, 15 for arguing, 11 for obeying, 9 for quitting and 8 for staying home, so fleeing gets 16/59, about 27%. I drew the evidence from the text, Alter’s commentary, and outside scholarship (see the Works cited). Where the translations differ, I scored the options twice.

**4. Monte Carlo simulation.** A Python program starts at 1:3 and picks one option at each decision according to its probability, until it reaches an ending. It tells the story 20,000 times for each translation and counts how often each ending happens. To check the code, I also calculated the exact probability of every ending by adding up all the branches; the simulation matched within half a percentage point.

**5. Uncertainty.** The scores are estimates, so I treated each decision’s weights as a Dirichlet distribution: larger weights mean more evidence and less wobble. The program drew 500 alternative sets of probabilities and reported the middle 95% of the results as an uncertainty interval. Alter and NJPS used the same random draws, so the comparison between them is fair.

**6. Sensitivity analysis.** For each decision, I made the key option half as likely and then 1.5 times as likely, and measured how much the main results moved. A large swing means the story depends heavily on that decision.

## Results

Nineveh is saved in only about 13% of simulated stories, and when it is saved, Jonah accepts God’s point only about 8% of the time. The Alter and NJPS models give almost the same results.

| Measure | Alter | NJPS | NJPS − Alter |
| --- | --- | --- | --- |
| Nineveh saved | 13.0% (7.4–20.1%) | 12.3% (6.9–19.1%) | −0.6 points (−1.0 to −0.4) |
| Jonah accepts God’s point, if Nineveh is saved | 8.1% (3.9–14.3%) | 8.3% (4.0–14.3%) | +0.1 points (−0.3 to +0.5) |

Brackets are 95% uncertainty intervals from 500 draws of the probabilities.

### 1. The biblical outcome is unlikely

The most common endings are ones the Bible never tells: Nineveh destroyed (about 30%), Jonah replaced by another prophet (21%), and Nineveh never warned (17%). The story usually leaves the biblical path right away: 72% of simulated stories depart at the very first decision (1:3), because fleeing, arguing, obeying and quitting are all plausible responses to the call. The single most common storyline (15%) is Jonah quitting on the spot, as Elijah tries to in 1 Kgs 19.

![How Jonah's story ends, Alter vs NJPS](results/endings_compare.png)

*Share of 20,000 simulated stories ending each way, with 95% uncertainty intervals. The five "Nineveh saved" endings add up to about 13%, and NJPS lands almost exactly where Alter does.*

### 2. Translation barely matters

The gap between Alter and NJPS is under one percentage point for every ending, much smaller than the uncertainty in either model. The angry-versus-grieved difference in chapter 4 shifts Jonah’s ending slightly, but not enough to change any conclusion.

### 3. Jonah’s ending depends only on chapter 4

The sensitivity analysis separates the two halves of the story. Nineveh’s fate depends most on whether God relents (3:10): changing that one decision moves “Nineveh saved” from 8.7% to 15.6%. Whether Jonah accepts God’s point depends only on three decisions in chapter 4: his reaction (4:1–3), whether he waits on the hill (4:5), and his final answer (4:11). Changing any decision in chapters 1–3 moves it by 0.0 points, including whether he prays inside the fish.

![Which decisions matter most](results/sensitivity.png)

*Range of each result when one decision's key option is made half as likely, then 1.5 times as likely (Alter). God's decision at 3:10 swings Nineveh's fate the most, while only chapter 4 moves Jonah's. Every decision in chapters 1–3 moves Jonah's ending by 0.0 points.*

## Robustness check: a language model as a second reader

The main conclusions hold when an AI language model replaces my Text scores, even though the model cannot judge the alternate realities the way a human reader can.

Because the scores are my own readings, I tested whether they depend on my judgment. I used a natural language inference (NLI) model, `cross-encoder/nli-deberta-v3-base`, which reads a passage and a claim and estimates whether the passage supports or contradicts the claim. Each option became a plain claim, such as “Jonah runs away from the task God gave him.” I used **leave-one-out**: for each decision I hid that decision’s own verses and asked the model whether the rest of the book supports each option. Without that step the real choice would always win, because the verse simply says it happened.

| Test | Alter | NJPS |
| --- | --- | --- |
| Sanity check: with the verse visible, real choice supported | 17 of 23 | 18 of 23 |
| Sanity check: with the verse visible, alternates contradicted | 35 of 39 | 35 of 39 |
| Agreement with my Text scores, verse hidden (Spearman) | 0.16 | 0.13 |

The model reads the text correctly: when it can see a verse, it usually confirms the real choice and rejects the alternatives. With the verse hidden, however, it cannot predict the choice. It even rated “Jonah flees” as contradicted, because the verses around 1:3 describe God commanding him and the storm, not a flight. NLI checks whether a claim matches the facts on the page; it cannot judge whether a choice fits a character’s motives, which is what my scores measure.

The main results still held when I reran the simulation with the model’s Text scores, or with a 50/50 blend of the model’s and mine:

| Scores used | Nineveh saved (Alter / NJPS) | Jonah accepts, if Nineveh is saved (Alter / NJPS) |
| --- | --- | --- |
| My scores | 13.0% / 12.3% | 8.1% / 8.3% |
| NLI model | 9.6% / 9.0% | 7.6% / 7.7% |
| 50/50 blend | 11.2% / 10.5% | 7.9% / 8.0% |

In all three versions the biblical outcome stays unlikely, the translations differ by under one point, and Jonah’s ending stays near 8%. Literary judgment about character and motive remains a human task, but the conclusions do not rest on my scores alone.

## Interpretation: what the simulation says about Jonah

**Claim.** The Book of Jonah is built so that Nineveh’s rescue depends on God, while the open question at the end is about Jonah himself.

**Evidence 1: Jonah’s ending is decided in chapter 4 alone.** No change in chapters 1–3 moved Jonah’s final attitude, not even his prayer from inside the fish. This fits Alter’s view that the psalm in chapter 2 gives thanks for a rescue that has already happened, and may have been written for another setting. His vow there is phrased as a wish (“let me sacrifice”), not a promise. In the model, as in the text, the rescue at sea does not transform Jonah: he arrives at chapter 4 with the same objection he had at 1:3. He says so in 4:2, quoting God’s own self-description from Exod 34:6 back at him: he fled because he knew God was merciful.

**Reasoning.** If the sea episode had changed Jonah, his ending would depend on it. It doesn’t, so the book’s real drama is not whether Jonah obeys but whether he can accept mercy for Israel’s enemies. That is the question God asks in 4:10–11, and the book leaves it unanswered on purpose. The model’s three chapter 4 decisions are exactly the places where the reader is asked to supply Jonah’s answer.

**Evidence 2: Nineveh’s fate turns on God, not on the people.** The decision that moves “Nineveh saved” most is God relenting (3:10), more than the people’s repentance or the king’s decree. The king himself admits this uncertainty: “who knows” whether God will turn (3:9), the same words as Joel 2:14. Jeremiah 18:7–8 describes the same pattern of God relenting when a nation turns from evil, and Alter notes the repeated verb “turn back”: the people turn back from evil, and God turns back from harm.

**Evidence 3: the biblical outcome is improbable, and the book knows it.** In the simulation, the Bible’s version of events is rare: a reluctant prophet gives a five-word warning (3:4) and an entire wicked city, animals included, repents at once. Many scholars read the book as satire for exactly this reason (Fretheim; Working Preacher). Alter calls the animals in sackcloth close to farce and describes Nineveh’s size (a three days’ walk) as fabulous rather than historical. The model’s low probability puts a number on that exaggeration: the story works only because God keeps intervening, through the storm, the fish, the plant and the worm.

**Evidence 4: the parallels point the same way.** Jonah’s request to die (4:3) echoes Elijah under the broom tree (1 Kgs 19:4). Both are prophets driven by despair and anger, and God refuses both requests. Later readers also doubted that Nineveh’s rescue was final. Nahum predicts the city’s fall, it fell in 612 BCE, and Pirkei de-Rabbi Eliezer 43 says God was patient for 40 years before destroying it. This is why the model includes “Nineveh spared for now,” which occurs in about 9% of stories.

**Why translation barely matters.** The Alter and NJPS models differ by under one point because both translations tell the same story with the same structure. The real differences are in tone: an angry Jonah versus a grieving one, a city “of God’s” versus an “enormously large” city. They change how the reader feels about Jonah, but not which choices are open to him. In the model, as in the text, the uncertainty lies in the characters’ choices, not in the words used to describe them.

## Limitations

The probabilities are formalized interpretations, not historical facts, and the model has five main weaknesses.

1. **The scores are readings.** Every number reflects a judgment about the text. I tried to ground each one in a verse, Alter’s commentary or outside scholarship, and the NLI check shows the conclusions survive a different reader, but another student could reasonably score some options differently.
2. **The four rubric questions count equally,** although textual evidence is arguably stronger than a biblical parallel.
3. **The score floor.** The lowest total an option can get is 4, so even near-impossible options keep some weight. For example, the lot falling on an innocent sailor still gets about 18%, although the book assumes God controls the lots. This inflates endings like “Ship lost.”
4. **Decisions are independent.** An earlier choice never changes the probabilities of a later one. In particular, Jonah’s vow (2:10), which is where the translations differ most, cannot affect his attitude in chapter 4. A version with conditional probabilities would let the translation difference matter more, but it would add assumptions I would have to defend.
5. **The model only sees English translations.** It compares Alter’s and NJPS’s wording, not the Hebrew, and the NLI check used NJPS text with Alter’s wording swapped in at 17 places rather than Alter’s full translation.

The simulation also cannot say which reading is correct. It shows what follows from a set of readings, which choices the story depends on, and how much the conclusions move when the readings change.

## Conclusion

Replaying Jonah 20,000 times shows a story whose outcome depends on God’s mercy and whose open question depends on Jonah. Nineveh is saved in only about one story in eight, and the decision that matters most for the city is God relenting at 3:10. Jonah’s own ending is settled in chapter 4 alone: nothing that happens at sea, including his prayer from the fish, changes whether he accepts God’s point. Translation choices change the tone of the story, angry or grieving, but they move the outcomes by less than a percentage point.

The model can’t answer the question the book ends on, and it shouldn’t. What it can do is show where that question sits. Every path through the story leads back to the hill outside Nineveh, where God asks Jonah whether he should not have pity on a great city that does not know its right hand from its left. The simulation shows how much of the story leads up to that moment, and leaves the answer, as the book does, to the reader.

## Note on methods, code and AI use

The code, the full decision list with every score and its reasoning, and the results are all in this repository. The file `scoring.md` lists all 24 decisions, each alternate reality and its scores, with a change log of revisions made after outside research. The simulation is written in Python (NumPy and Matplotlib); the NLI check uses the `sentence-transformers` library.

I used an AI assistant (Claude, by Anthropic) for parts of this project: drafting the decision list and the first round of scores, writing most of the code, gathering outside scholarship, and drafting this write-up. I chose the project, compared the two translations, set the framing and the scoring approach, reviewed and revised the scores, and ran the analysis. The NLI language model was used only as a separate check on the scores, as described above.


## Works cited

**Primary texts**

- Alter, Robert, trans. *The Hebrew Bible: A Translation with Commentary*. W. W. Norton, 2018. Jonah, pp. 1289–1298.
- *Tanakh: The Holy Scriptures* (NJPS). Jewish Publication Society, 1985. Jonah, pp. 825–828. Text accessed through [Sefaria](https://www.sefaria.org/Jonah.1).

**Scholarship and commentary**

- Ben Zvi, Ehud. “[Jonah 4:11 and the Metaprophetic Character of the Book of Jonah](https://jhsonline.org/index.php/jhs/article/download/6234/5262).” *Journal of Hebrew Scriptures* 9 (2009).
- Fretheim, Terence E. “[The Exaggerated God of Jonah](https://wordandworld.luthersem.edu/wp-content/uploads/pdfs/27-2_Jonah/The%20Exaggerated%20God%20of%20Jonah.pdf).” *Word & World* 27, no. 2 (2007).
- Guillaume, Philippe. “[The End of Jonah is the Beginning of Wisdom](https://www.bsw.org/biblica/vol-87-2006/the-end-of-jonah-is-the-beginning-of-wisdom/103/).” *Biblica* 87 (2006): 243–250.
- “[Death Wish in Despair and Anger](https://www.cambridge.org/core/books/death-wish-in-the-hebrew-bible/death-wish-in-despair-and-anger/157D419CE0C6C8DBDCBF26A2811CAE0F).” In *Death Wish in the Hebrew Bible*. Cambridge University Press.
- Shepardson, Christine. “[Interpreting the Ninevites’ Repentance](https://hugoye.bethmardutho.org/pdf/vol14/HV14N2Shepardson.pdf).” *Hugoye: Journal of Syriac Studies* 14, no. 2.
- “[Jonah, Book of](https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/jonah-book-0).” *New Catholic Encyclopedia*, via Encyclopedia.com.
- “[Book of Jonah](https://bg.prod.biblegateway.com/resources/encyclopedia-of-the-bible/Book-Jonah).” *Encyclopedia of the Bible*, via Bible Gateway.
- “[Poetics of Psalm-Creation in Jonah](https://ora.ox.ac.uk/objects/uuid:5f01a113-e7f1-4bd4-a8e9-37941c234377).” DPhil thesis, University of Oxford.
- “[The Repentance of Nineveh](https://wp.929.org.il/en/the-repentance-of-nineveh/)” (on Pirkei de-Rabbi Eliezer 43). 929 English.
- “[Jonah: Worst Prophet Ever?](https://www.sefaria.org/sheets/77187)” Source sheet, Sefaria.
- “[The Meaning of the Book of Jonah](https://www.jewishideas.org/article/meaning-book-jonah).” Institute for Jewish Ideas and Ideals.
- “[Jonah 3](https://www.workingpreacher.org/?print-all=56575).” Working Preacher, Luther Seminary.

# Jonah decision scoring

All 24 decision points in Jonah, with the real choice and the alternate realities.
**Draft scores by Claude (Dec 1, 2026), based on Alter's commentary and the translation notes. Change any you disagree with; your reasoning should be your own.** Main tables use Alter; [A/N] decisions also have an NJPS table.

## How to use this file
- **Score each option 1–5** on four questions:
  - **Text:** does the text show or hint at it?
  - **Char:** does it fit the character elsewhere in the book?
  - **Par:** do other biblical figures do this?
  - **God:** does God's behavior in the book allow it?
- **Total** = the sum. The totals become the weights in the code.
- **Real** = what the Bible says happened. **Open** = the text never says.
- **Type** = what an alternate choice does to the story:
  - **Main** = the real path, continuing as the Bible tells it
  - **Rejoin** = changes a little, then returns to the real path
  - **Skip** = jumps ahead and some steps vanish
  - **End** = a new ending
- **Next** = the node the story goes to after this choice.
- **[A/N]** = Alter and NJPS read this differently. Score it twice. Evidence is in the translation notes.
- **Fixed** = God's action. The book treats it as certain, so keep one option unless you find a textual reason to doubt it.

## Endings (every story ends at one of these)
| Ending | Meaning |
|---|---|
| END: Nineveh saved, Jonah accepts | Real-path finish if Jonah learns |
| END: Nineveh saved, Jonah bitter | Jonah never accepts God's mercy |
| END: Nineveh saved, Jonah silent | The book's actual open ending |
| END: Nineveh saved, Jonah leaves | Jonah walks away |
| END: Nineveh saved, Jonah rejoices | Jonah is happy from the start |
| END: Nineveh spared for now | Saved, but judgment is only delayed (fall of Nineveh, 612 BCE; Nahum) |
| END: Nineveh destroyed | No repentance, or God doesn't relent |
| END: Nineveh never warned | No prophet reaches Nineveh |
| END: Ship lost | Everyone drowns in the storm |
| END: Jonah dies in the sea | No rescue |
| END: Jonah replaced | God gives the mission to someone else |

---

## Chapter 1

### 1. call: Jonah's response to the call (1:3)
Evidence: "got up" looks like obedience, then "to flee." Nineveh was the enemy capital, so fear is plausible (Alter on 1:2–3).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Flee | yes | Main | destination |  | 5 | 5 | 3 | 3 | 16 |
| Obey at once |  | Skip | sermon | Goes straight to Nineveh. No storm, no sailors, no fish. | 1 | 1 | 4 | 5 | 11 |
| Argue, then go |  | Skip | sermon | Objects like Moses (Exod 3–4), then goes. | 3 | 4 | 4 | 4 | 15 |
| Refuse, stay home |  | Rejoin | second_call | Stays home. God calls again later. | 1 | 3 | 2 | 2 | 8 |
| Ask to die / quit |  | End | END: Jonah replaced | Gives up like Elijah (1 Kgs 19). God sends another prophet. | 1 | 3 | 3 | 2 | 9 |

**Scoring note:** Flee is what happens, and 4:2 says he fled on purpose. Argue is also strong: 4:2 suggests he objected before fleeing, as Moses did. Quitting fits his wish to die (4:3).

### 2. destination: Where Jonah flees (1:3)
Evidence: Tarshish is far west, the opposite direction from Nineveh. Low impact on endings.
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Ship to Tarshish | yes | Main | sleep |  | 5 | 5 | 2 | 3 | 15 |
| Hide inland |  | Rejoin | second_call | No sea voyage. God finds him and calls again. | 1 | 2 | 3 | 3 | 9 |

**Scoring note:** Tarshish is in the text. Hiding inland is possible but has no textual hint.

### 3. sleep: Jonah during the storm (1:5)
Evidence: he "goes down" into the far corners of the ship, which echoes phrases for death (Alter on 1:5).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Sleeps in the hold | yes | Main | sailors_pray |  | 5 | 4 | 3 | 3 | 15 |
| Prays with the sailors |  | Rejoin | lots | Joins the sailors on deck. The storm continues. | 1 | 1 | 3 | 4 | 9 |

**Scoring note:** Sleep continues his 'going down.' Elijah also sleeps when running from his task (1 Kgs 19:5).

### 4. sailors_pray: The sailors' first response (1:5)
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Pray to own gods, lighten the ship | yes | Main | captain |  | 5 | 4 | 4 | 4 | 17 |
| Suspect a passenger right away |  | Skip | lots | Skip the captain's appeal and go straight to casting lots. | 1 | 2 | 2 | 3 | 8 |

**Scoring note:** Praying to their own gods is the normal response from foreign sailors.

### 5. captain: Jonah's answer when the captain says "call to your god" (1:6)
Evidence: the text never says Jonah prays here.
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Does not pray (text silent) | yes | Main | lots |  | 4 | 4 | 2 | 3 | 13 |
| Prays to God |  | Skip | confess | Prays, then confesses before any lots are cast. | 1 | 2 | 3 | 4 | 10 |

**Scoring note:** The text is silent, which suggests Jonah doesn't pray. Text gets 4, not 5, because silence isn't proof.

### 6. lots: Casting lots (1:7)
Evidence: lots are used to find the guilty person (Josh 18:6; 1 Sam 14:41–42).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Lot falls on Jonah | yes | Main | identity |  | 5 | 4 | 4 | 5 | 18 |
| Lot falls on a sailor |  | End | END: Ship lost | An innocent man is blamed. The storm doesn't stop. | 1 | 1 | 1 | 1 | 4 |

**Scoring note:** The lot finds the guilty person, as with Achan in Josh 7. God controls the lots, so a wrong result is very unlikely.

### 7. identity: Jonah tells them who he is (1:9)
Evidence: it's almost comic that he says he fears the God of sea and dry land while fleeing by sea (Alter on 1:9).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Admits he's a Hebrew who fears the LORD | yes | Main | confess |  | 5 | 3 | 3 | 4 | 15 |
| Lies about who he is |  | End | END: Ship lost | The sailors never learn the cause. The ship breaks apart. | 1 | 3 | 2 | 2 | 8 |

**Scoring note:** He admits who he is, but it's ironic. Lying fits someone running away, so Char is 3.

### 8. confess: "Throw me into the sea" (1:12)
Evidence: means "get rid of me and the storm stops." The sailors may see it as an offering (Alter on 1:12).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Tells them to throw him in | yes | Main | rowing |  | 5 | 4 | 2 | 3 | 14 |
| Says nothing more |  | Rejoin | rowing | The sailors have to decide on their own. | 1 | 3 | 3 | 3 | 10 |
| Jumps in himself |  | Skip | fish | Jumps overboard. The sailors share no guilt. | 1 | 2 | 1 | 2 | 6 |

**Scoring note:** He offers himself to stop the storm (Alter on 1:12). Saying nothing fits his passivity elsewhere.

### 9. rowing: The sailors' decision (1:13)
Evidence: they row to avoid killing him, even though it risks a shipwreck (Alter on 1:13).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Row, fail, then throw him | yes | Main | sailors_after |  | 5 | 4 | 3 | 4 | 16 |
| Throw him in right away |  | Rejoin | sailors_after | No hesitation, so more guilt. | 1 | 1 | 2 | 3 | 7 |
| Rowing succeeds |  | Skip | second_call | They reach shore and drop Jonah off. No fish. | 1 | 2 | 1 | 1 | 5 |
| Refuse to throw him |  | End | END: Ship lost | They keep him aboard and the ship sinks. | 1 | 3 | 1 | 1 | 6 |

**Scoring note:** The sailors are reluctant to kill him (1:13–14). The storm is God's, so rowing can't succeed (God = 1).

### 10. sailors_after: The sailors after the sea calms (1:14–16)
Evidence: they recognize the LORD as the god of this storm, but aren't full monotheists. Their turning anticipates Nineveh's (Alter on 1:14–16).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Fear the LORD, sacrifice, vow | yes | Main | fish |  | 5 | 4 | 4 | 5 | 18 |
| Relieved but unchanged |  | Rejoin | fish | No turning to God. The sailors' story ends without faith. | 1 | 2 | 3 | 3 | 9 |

**Scoring note:** Foreigners who turn to God, like Rahab and Naaman. Their turning sets up Nineveh's.

---

## Chapter 2

### 11. fish: God sends the fish (2:1) **Fixed**
Evidence: God "set out" (m-n-h) the fish, showing God's control (Alter on 2:1).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Fish swallows Jonah | yes | Main | prayer |  | 5 | 3 | 4 | 5 | 17 |
| No fish |  | End | END: Jonah dies in the sea | No rescue. (Only include with a textual reason.) | – | – | – | – | excluded |

**Scoring note:** Fixed. God 'set out' the fish (2:1). 'No fish' is excluded from the model; scoring it would make about 1 in 5 stories end with Jonah drowning for no textual reason.

### 12. prayer: Jonah prays from the fish (2:2–10)
Evidence: the psalm is thanksgiving for a rescue that already happened, doesn't mention the fish, and was probably inserted (Alter on 2:3).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Prays | yes | Main | vow |  | 5 | 3 | 4 | 4 | 16 |
| Stays silent |  | Skip | release | No prayer, but God releases him anyway. | 2 | 3 | 2 | 4 | 11 |
| Despairs |  | End | END: Jonah dies in the sea | Gives up inside the fish. | 1 | 3 | 3 | 1 | 8 |

**Scoring note:** He prays, but Alter thinks the psalm was inserted, so Silent gets Text 2. Despair fits 4:3, but God keeps rescuing him (God = 1).

### 13. vow: How committed is Jonah's vow? (2:10) **[A/N]**
Evidence: Alter has "let me sacrifice… let me pay" (a wish). NJPS has "will sacrifice… will perform" (a promise).
Later idea: this node could change Jonah's weights in chapter 4 (conditional probability).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Half-hearted (wish) | Alter | Main | release |  | 4 | 4 | 3 | 3 | 14 |
| Committed (promise) | NJPS | Main | release |  | 2 | 2 | 3 | 3 | 10 |

**NJPS scores:**
| Option | Text | Char | Par | God | Total |
|---|---|---|---|---|---|
| Half-hearted (wish) | 2 | 4 | 3 | 3 | 12 |
| Committed (promise) | 4 | 2 | 3 | 3 | 12 |

**Scoring note:** Alter's 'let me' reads as a wish. NJPS's 'will' reads as a promise. Char favors the wish, since he's bitter again in chapter 4.

### 14. release: God has the fish spit Jonah out (2:11) **Fixed**
Evidence: God "spoke to the fish," and the verb "vomited" is a small humiliation (Alter on 2:11).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Spat onto dry land | yes | Main | second_call |  | 5 | 4 | 4 | 5 | 18 |

**Scoring note:** Fixed. God orders the fish (2:11).

---

## Chapter 3

### 15. second_call: The second call (3:1–3)
Evidence: God repeats the command almost word for word, but "against" becomes "to" (Alter on 3:2). Moses and Elijah are both kept in the job.
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Goes to Nineveh | yes | Main | sermon |  | 5 | 3 | 4 | 5 | 17 |
| Refuses again, second storm |  | Rejoin | sermon | God forces him with another storm. | 1 | 4 | 3 | 4 | 12 |
| Refuses again, replaced |  | End | END: Jonah replaced | God sends someone else. | 1 | 3 | 2 | 2 | 8 |
| Never goes, no one sent |  | End | END: Nineveh never warned | No prophet reaches the city. | 1 | 3 | 1 | 1 | 6 |

**Scoring note:** He goes. Refusing again fits his character, but God doesn't give up on prophets (Moses, Elijah).

### 16. sermon: What Jonah preaches (3:4) **[A/N]**
Evidence: five Hebrew words, unconditional. "Overthrown" is the verb used for Sodom. Alter: "against" becomes "to" (3:2). NJPS: "judgment upon it" becomes "what I tell you."
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Five-word warning | yes | Main | people |  | 5 | 4 | 3 | 3 | 15 |
| Full call to repent |  | Main | people | A full sermon. Raises the chance of repentance. | 1 | 1 | 4 | 4 | 10 |
| Says nothing |  | End | END: Nineveh never warned | Walks in and stays silent. | 1 | 3 | 1 | 1 | 6 |

**NJPS scores:**
| Option | Text | Char | Par | God | Total |
|---|---|---|---|---|---|
| Five-word warning | 5 | 4 | 3 | 3 | 15 |
| Full call to repent | 1 | 1 | 4 | 4 | 10 |
| Says nothing | 1 | 3 | 1 | 1 | 6 |

**Scoring note:** Five unconditional words. God softens the command in both versions, so a full sermon is possible (God = 4). Same scores in both translations.

### 17. people: How the people respond (3:5)
Evidence: Alter has "trusted," NJPS has "believed." They took the threat seriously without becoming monotheists.
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Trust God, fast, wear sackcloth | yes | Main | king |  | 5 | 3 | 2 | 4 | 14 |
| Some repent |  | Rejoin | king | A divided city. | 2 | 3 | 4 | 3 | 12 |
| Ignore the warning |  | End | END: Nineveh destroyed | Nobody turns. | 1 | 4 | 4 | 2 | 11 |

**Scoring note:** They repent, but Nineveh is wicked (1:2), and people in the Bible usually ignore prophets (Par for 'ignore' = 4).

### 18. king: The king's decree (3:6–9)
Evidence: even the animals fast, which is close to farce. Man and beast are paired, a theme that returns in 4:11 (Alter on 3:7–8).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Full decree, animals included | yes | Main | relent |  | 5 | 3 | 2 | 4 | 14 |
| King ignores it |  | Rejoin | relent | The people repent without the king. Weaker repentance. | 1 | 3 | 3 | 3 | 10 |
| King punishes Jonah |  | End | END: Nineveh destroyed | Rejects the prophet and the message. | 1 | 3 | 4 | 2 | 10 |

**Scoring note:** The full decree is almost farcical (Alter). Kings often punish prophets (Jer 26, 36), so Par = 4.

### 19. relent: God's decision (3:10) **[A/N]**
Evidence: the repeated "turn back" (shuv): the people turn back from evil, so God turns back from harm. Alter's "a great city of God's" (3:3) suggests God cares about Nineveh. NJPS has "enormously large city" (footnote: "of God").
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Relents | yes | Main | reaction |  | 5 | 5 | 5 | 5 | 20 |
| Destroys anyway |  | End | END: Nineveh destroyed | The repentance isn't enough. | 1 | 1 | 2 | 2 | 6 |
| Delays judgment |  | End | END: Nineveh spared for now | Saved today, destroyed later (Nahum). | 2 | 3 | 5 | 4 | 14 |

**NJPS scores:**
| Option | Text | Char | Par | God | Total |
|---|---|---|---|---|---|
| Relents | 5 | 4 | 5 | 5 | 19 |
| Destroys anyway | 1 | 2 | 2 | 2 | 7 |
| Delays judgment | 2 | 3 | 5 | 4 | 14 |

**Scoring note:** God turns back when they turn back (shuv). Alter's 'city of God's' raises Char. Delayed judgment fits Nahum and 2 Kgs 22:20.

---

## Chapter 4

### 20. reaction: Jonah's reaction (4:1–3) **[A/N]**
Evidence: Alter has "very evil for Jonah… incensed." NJPS has "displeased… grieved." Jonah quotes Exod 34:6 back at God. The mission's success is what Jonah can't stand (Alter on 4:1–3).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Angry, asks to die | yes | Main | wait |  | 5 | 5 | 5 | 4 | 19 |
| Rejoices |  | End | END: Nineveh saved, Jonah rejoices | Happy the city is saved. | 1 | 1 | 2 | 4 | 8 |
| Leaves quietly |  | End | END: Nineveh saved, Jonah leaves | Goes home without a word. | 1 | 2 | 2 | 3 | 8 |

**NJPS scores:**
| Option | Text | Char | Par | God | Total |
|---|---|---|---|---|---|
| Angry, asks to die | 5 | 4 | 5 | 4 | 18 |
| Rejoices | 1 | 2 | 2 | 4 | 9 |
| Leaves quietly | 1 | 3 | 2 | 3 | 9 |

**Scoring note:** Alter's Jonah is 'incensed,' which strongly fits staying angry. NJPS's 'grieved' makes withdrawing or softening a bit more likely. Elijah also asks to die (1 Kgs 19:4).

### 21. wait: Jonah waits outside the city (4:5)
Evidence: he hopes Nineveh will fall back into sin. After all the going down, he finally goes up a hill (Alter on 4:5).
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Waits on the hill | yes | Main | lesson |  | 5 | 4 | 3 | 4 | 16 |
| Goes home |  | End | END: Nineveh saved, Jonah bitter | Leaves before God's lesson. | 1 | 3 | 3 | 3 | 10 |

**Scoring note:** He waits, hoping the city falls (Alter on 4:5).

### 22. lesson: The plant, the worm, and the wind (4:6–8) **Fixed**
Evidence: "set out" again (God controls plant, worm, wind). Alter keeps qiqayon; NJPS says ricinus.
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Lesson happens | yes | Main | reply |  | 5 | 4 | 3 | 5 | 17 |

**Scoring note:** Fixed. God 'set out' the plant, worm, and wind.

### 23. reply: Jonah's reply to God (4:9) **[A/N]**
Evidence: Alter has "good and angry, to the point of death" (Jonah throws God's words back). NJPS has "so deeply grieved that I want to die."
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Insists he's angry / grieved | yes | Main | final |  | 5 | 5 | 3 | 3 | 16 |
| Admits he's wrong |  | Main | final | Softens before God's last question. | 1 | 1 | 4 | 4 | 10 |
| Silent |  | Main | final | No reply. | 1 | 3 | 2 | 3 | 9 |

**NJPS scores:**
| Option | Text | Char | Par | God | Total |
|---|---|---|---|---|---|
| Insists he's angry / grieved | 5 | 4 | 3 | 3 | 15 |
| Admits he's wrong | 1 | 2 | 4 | 4 | 11 |
| Silent | 1 | 3 | 2 | 3 | 9 |

**Scoring note:** Alter: he throws God's words back, 'to the point of death.' NJPS's grief is softer, so admitting fault is a bit more likely. David admits fault in 2 Sam 12:13.

### 24. final: Jonah's answer to God's last question (4:10–11) **[A/N] Open**
Evidence: Alter says "pity" is pointedly the wrong word for Jonah; he's upset about losing shade, not sorry for the plant. NJPS has "cared about," and its footnote says infants and animals aren't responsible. The book never gives Jonah's answer.
| Option | Real | Type | Next | Alternate reality | Text | Char | Par | God | Total |
|---|---|---|---|---|---|---|---|---|---|
| Accepts God's point | open | End | END: Nineveh saved, Jonah accepts |  | 1 | 1 | 3 | 5 | 10 |
| Stays bitter | open | End | END: Nineveh saved, Jonah bitter |  | 2 | 5 | 3 | 2 | 12 |
| Silent | open | End | END: Nineveh saved, Jonah silent |  | 3 | 3 | 2 | 3 | 11 |
| Walks away | open | End | END: Nineveh saved, Jonah leaves |  | 1 | 3 | 2 | 2 | 8 |

**NJPS scores:**
| Option | Text | Char | Par | God | Total |
|---|---|---|---|---|---|
| Accepts God's point | 1 | 2 | 3 | 5 | 11 |
| Stays bitter | 2 | 4 | 3 | 2 | 11 |
| Silent | 3 | 3 | 2 | 3 | 11 |
| Walks away | 1 | 3 | 2 | 2 | 8 |

**Scoring note:** Open ending. Silent gets Text 3 because the book ends without his answer. Alter's 'pity is the wrong word' pushes toward bitter. NJPS's grief leaves a bit more room to accept.

---

## Notes while scoring
- 


## Check: is the real story the most likely choice at each step?
Yes. Under these scores, the biblical choice is the single most likely option at every decision. It's often only 40–60%, so the alternate realities get real weight.

Note: the chance of the *entire* real path happening in one simulated story is tiny (about 0.0002%), because 22 decisions are multiplied together. That's expected, not a flaw: even a 60% chance repeated 22 times is almost zero. The per-step check above is the one to use.

## Review notes (Dec 1)
Score changes: none. These are flags for you to decide on.
1. **Score floor.** The lowest possible total is 4 (four 1s), so even a near-impossible option keeps some weight. Example: "Lot falls on a sailor" still gets 18%, even though the book assumes God controls the lots. To make an option rarer, either exclude it (as with "No fish") or allow 0 scores.
2. **The vow (2:10) changes nothing yet.** Both options lead to the same next step, so the Alter/NJPS difference there can't affect any ending. To make it matter, let the vow change the chapter 4 weights (conditional probability).
3. **The sermon (3:4) has identical Alter and NJPS scores**, since both translations soften God's second command.
4. **The Alter/NJPS gaps are small:** 1–2 points on 5 decisions. Expect small differences in the results, and check whether they're bigger than the uncertainty.

## Change log
**Dec 1: changes from outside research** (details in the project doc `claude/jonah-research-notes.md`)
| Decision | Option | Change | Reason |
|---|---|---|---|
| destination (1:3) | Ship to Tarshish | Char 4 → 5 | Rashi and other rabbinic readers: Jonah fled by sea to leave the land where prophecy came to him, so the sea route is deliberate |
| relent (3:10) | Relents | Par 4 → 5 | Strong canonical pattern of God relenting: Jer 18:7–8, Joel 2:13–14 ("who knows," same wording as Jonah 3:9), Exod 32:14, Amos 7 |
| relent (3:10) | Delays judgment | Text 1 → 2, Par 4 → 5 | Pirkei de-Rabbi Eliezer 43 (spared 40 years, then destroyed), Tobit 14, Nahum, and the fall of Nineveh in 612 BCE; Guillaume reads 4:11 as a statement that punishment is only delayed |
| reaction (4:1–3) | Angry, asks to die | Par 4 → 5 | Elijah and Jonah are the Bible's two prophets who ask God to take their lives out of despair and anger (1 Kgs 19:4; Jonah 4:3) |
NJPS tables were changed the same way.

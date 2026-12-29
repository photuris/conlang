# Experiment log

Every subject here is a language model. Models read far more carefully than people do, they share training data, and they have seen many constructed languages. Good results mean the rules are clear and consistent. They do not show that a person could learn or speak Nulsa.

## 1. Can newcomers guess the small words?

**Method.** Models saw the five vowel senses, the family headings and five shuffled meanings per family, and matched them. They saw nothing else of the language. Wave 1 had eight models from five families. We then rearranged the table to follow their guesses and tried it on seven models that had not taken part. Two more were planned but unavailable.

**Result.** Share of guesses that match the table. Chance is 20%, or 25% for denials in wave 2, which had four options.

| Family | Our first table, wave 1 | Newcomers' table, wave 2 | Kept |
| --- | --- | --- | --- |
| Claims (-r) | 38% | 60% | newcomers' |
| Questions (-s) | 40% | 63% | newcomers' |
| Neither (-m) | 65% | 54% | ours, which scored 71% on wave 2 |
| Which one (-l) | 25% | 74% | newcomers' |
| Clauses (-n) | 52% | 43% | ours, which scored 71% on wave 2 |
| Joining (-x) | 48% | 71% | newcomers' |
| Denials (-k) | 70% | 86% | newcomers', with one cell emptied |

The table's three other jobs were guessed more easily in wave 2: endings 89%, respects 97%, compound links 94%.

**Caution.** Some meanings were reworded between waves, so not all of the change comes from the new arrangement. We picked the better arrangement for two families using wave 2 itself, so their 71% is a little flattering.

Run `uv run python experiments/guess_table.py score 1` or `score 2`.

## 2. Is a word's natural vowel obvious?

**Rule set in advance.** Keep a built-in "home" vowel for each root only if models agree on it at least 60% of the time, pairwise.

**Result.** Seven models, 212 words: 58%, with chance at 27%. The idea was cut.

Run `uv run python experiments/home_lens.py score`.

## 3. Does judging by respect settle arguments?

**Prediction.** Models will agree more about borderline cases ("is a taco a sandwich?") when they answer separately by origin, form, substance and function than when they answer yes or no.

**Result.** Wrong. Eight models, 24 cases.

| Question | Raw agreement | Above chance (kappa) |
| --- | --- | --- |
| Plain yes or no | 88% | 0.76 |
| All four respects | 78% | 0.56 |
| By origin | 81% | 0.58 |
| By form | 77% | 0.31 |
| By substance | 73% | 0.46 |
| By function | 82% | 0.64 |

The respects do carry information that the plain answer drops. No model called a church converted to apartments a church, and nearly all called it one by origin. "By form" and "by substance" are the vaguest and may need better definitions.

Every model answered the plain question first, so the second set of answers was not independent of the first.

Run `uv run python experiments/score_lens.py`.

## 4. Can models from different families talk in it?

**Method.** A writer saw only the primer and lexicon, and translated twelve English messages. A reader from another model family saw only the primer, the lexicon and the Nulsa, and answered 24 multiple-choice questions about what was meant. Neither could run the parser.

**Set A, first primer**

| Writer | Messages passing the checker | Reader | Answers |
| --- | --- | --- | --- |
| GPT 6.1 Sol | 12/12 | Claude Sonnet 5.6 | 24/24 |
| Claude Sonnet 5.6 | 12/12 | Kimi K3 | 24/24 |
| Gemini 4 Hydrogen | 12/12 | GPT 6.1 Sol | 24/24 |
| Kimi K3 | 7/12 | Gemini 4 Hydrogen | 24/24 |
| GPT 6 Luna | 4/12 | Claude Haiku 5.5 | 21/24 |
| Claude Haiku 5.5 | 11/12 | | |

**Controls.** DeepSeek V4 Pro answered from the English originals and got 23/24. Two models answered with no messages at all and got 9 and 16. A score of 16 means the questions give too much away, so set A is weak evidence.

**Set B, second primer.** The same questions, with messages changed so that 22 of the 24 answers differ. The two sets of blind guesses would score 12 and 8 here.

| Writer | Messages passing the checker | Reader | Answers |
| --- | --- | --- | --- |
| GPT 6.1 Sol | 12/12 | Claude Sonnet 5.6 | 24/24 |
| Claude Sonnet 5.6 | 12/12 | GPT 6.1 Sol | 23/24 |
| Gemini 4 Hydrogen | 12/12 | Kimi K3 | 23/24 |

**Did the second primer help weaker writers?** On set A, Kimi went from 7 to 12 and Haiku from 11 to 12. Luna went from 4 to 3. It keeps using dictionary forms as nouns.

The checker was tightened after the final review and every message was scored again. That lowered Kimi's first attempt from 9 to 7 and changed nothing else.

Run `uv run python experiments/check_messages.py` and `uv run python experiments/score_relay.py`.

## 5. How long is it?

The same twelve messages per set, Nulsa by Claude Sonnet 5.6. Tokens are for the `o200k_base` tokenizer. English syllables are counted from espeak-ng's transcription.

| Set | Language | Words | Syllables | Letters | Tokens |
| --- | --- | --- | --- | --- | --- |
| A | English | 171 | 199 | 644 | 195 |
| A | Nulsa | 83 | 121 | 260 | 125 |
| B | English | 159 | 193 | 587 | 180 |
| B | Nulsa | 80 | 117 | 252 | 119 |

About 40% fewer syllables and 35% fewer tokens. The messages were written to exercise distinctions Nulsa marks in one syllable and English spells out, so this is close to a best case. Ordinary prose would gain less, and a sentence needing a missing word would lose.

Run `uv run --with tiktoken python experiments/compression.py`.

## 6. Is it really unambiguous?

- We tried every string of an opener and up to five words from a sixteen-word sample. Of those, 8,474 can be read as Nulsa, and each has exactly one parse. 7,759 of them are also one complete sentence that breaks no other rule.
- 400 random longer texts each split one way without spaces and parse one way. During design, runs of 6,000 gave the same result.
- For a listener who merges *r* with *l*, *m* with *n* and *s* with *sh* at the end of small words, 42 of 1,903 correct sentences could be heard as another correct sentence, and 98 when sentences run together. Another 550 were skipped because they had more than eight such words. Astra reproduced these counts independently.

These are searches for counterexamples, not a proof. Run `scripts/check.sh`.

## 7. Which vowels does each stress rule make you hear?

A count over the 84 different example sentences in `docs/`, with no subjects. Names and pronouns are left out.

| Stressed vowel | Last (speech) | Second to last (verse) |
| --- | --- | --- |
| a | 49% | 92% |
| e | 15% | 0% |
| i | 15% | 3% |
| o | 20% | 3% |
| u | 0% | 3% |

Stressing the last vowel gives more variety, because most words leave the respect vowel as `a`. We wrote these examples ourselves, so other texts may differ. The count says nothing about which rule people prefer or hear better.

Run `PYTHONPATH=tests uv run python experiments/stress.py`.

## 8. Can newcomers build words from the guide?

**Method.** Models that had never seen the language read the primer, a draft of [Building words](../docs/words.md) and the list of roots. They chose the meaning of 12 words and sentences from four options each, and wrote 8 of their own. None of the 20 appeared in what they read. A fourth model got the questions without the guide.

| Reader | Understood | Built |
| --- | --- | --- |
| Claude Haiku 5.5 | 12/12 | 8/8 |
| Kimi K3 | 12/12 | 8/8 |
| GPT 6 Luna | 11/12 | 3/8 |
| DeepSeek V4 Pro, no guide | 9/12 | not asked |

**Result.** Two of three could build words at once. Luna made five construction errors. Two were impossible shapes, `laspanutaka` and `lalao`. Three were legal words that meant something else: `rafonrarka` is a thing of a friend, not a group, `makannarpa` is a house that is also a machine, not the reverse, and `saltontarsa` is the opposite of sweet, not of clear. We then added the numbered steps to the guide and have not tested whether they help.

**Caution.** The first half is weak evidence. A model with no guide got 9 of 12 from the wording of the options, where blind chance is 3. We made the same mistake in experiment 4, set A. The second half cannot be guessed that way.

Run `uv run python experiments/score_word_building.py`.

## 9. Do newcomers understand short replies and the new words?

**Method.** Models that had never seen the language read the primer and the list of roots. Then they did two things, both with open answers, because multiple choice gave too much away in experiments 4 and 8. They wrote out 12 short replies as full sentences. And they said what a list of new compounds most likely meant. We ran it, changed what failed, and ran it again with new sentences and four other models.

**Short replies written out exactly as the rule says**

| First primer | Score | Second primer | Score |
| --- | --- | --- | --- |
| Kimi K3 | 11/12 | GPT 6.1 Terra | 12/12 |
| GPT 6 Luna | 9/12 | Gemini 4 Hydrogen | 12/12 |
| DeepSeek V4 Pro | 9/12 | Claude Sonnet 5.6 | 12/12 |
| Claude Haiku 5.5 | 8/12 | GLM 5.3 | 12/12 |

All four readers of the first primer missed the same item. They read `ar ak ol karyo`, not one book for all, as "no child learns any book". Three misplaced "why?" after "the child isn't going", and one of them lost the "not". Three went into the inner clause when one sentence sat inside another. The second primer shows four replies in full and says that "not" goes to the front and that only the main sentence changes.

**Caution.** The second group had other models in it, some of them stronger. Both the primer and the readers changed, so we can't say how much each one helped.

**What the pictures looked like to newcomers.** Before the second run we set a rule: a compound stays if at least two of four readers get its meaning or something close to it.

| First list | Readers said | Result |
| --- | --- | --- |
| `tanunranka` hand for the ground, foot | shovel, shovel, shovel, spade | It now means shovel |
| `farunmana` stay for a coming, wait | visit, visit, a visit, hotel | Dropped |
| `rawenmasa` speech from the light, thunder | signal, inspired speech, wisdom, revelation | Dropped |
| `tarunmansa` amount for a need, enough | budget, demand, a ration, ration | Dropped |
| `rakwinmafa` rain like flowers, snow | shower of petals, raindrop, a rain of blossoms, snow | Dropped |
| `fantunpanta` door for wind, window | vent, door wind, window, window | Replaced by a better one |
| `samenkapa` gratitude | 2 of 4 | Kept |
| cloud, debt, tooth, boredom, egg, danger, aeroplane | 3 of 4 each | Kept |
| hair, calculator | 4 of 4 | Kept |

Of the second list, *foot* (`salsunranka`), *window* (`rawunpanta`), *borrow*, *lend*, *smile*, *hug*, *skin*, *milk*, *lightning*, *month*, *swim*, *quarrel* and *thunder* (`nartonnansa`) went through without trouble. `tamanmana`, meant as "wait", was read as "patience" and now means that. "Wait" got a root. `taronfalta`, lack of need, was read as luxury and as poverty, so there is still no word for "enough". `karmunransa` was read as a thermos, a kettle and an oven, so the lexicon now gives its literal meaning first.

57 of the 91 new compounds have not been tried on anyone.

Run `uv run python experiments/score_short_replies.py`.

## 10. Can newcomers read the script?

Two strong models learned [Lunya](../docs/script.md) from its guide and made two mistakes in 288 random words. A middling one got 19 and then 29 of 96, and two small ones could not read it at all. The [log](script/README.md) has the details.

## 11. Does the guide teach "female" and "male" clearly?

**Method.** Four models that had not seen the language read the primer, the new section of the [word guide](../docs/words.md) and the list of roots, then translated and answered in their own words. We wrote the key first, and set the bar at three readers of four for every question. We changed the section where it failed and ran it again with new sentences. Haiku and Luna took both runs in fresh sessions, so we can compare two models across runs, although the questions also changed.

| First guide | Score | Second guide | Score |
| --- | --- | --- | --- |
| Claude Sonnet 5.6 | 10/10 | GPT 6.1 Terra | 9/9 |
| Gemini 4 Hydrogen | 10/10 | GLM 5.3 | 8/9 |
| GPT 6 Luna | 9/10 | GPT 6 Luna | 8/9 |
| Claude Haiku 5.5 | 8/10 | Claude Haiku 5.5 | 9/9 |

**What failed.** Haiku and Luna read `nanti marko`, a male bird, as a bird that *looks* male. They took the last `i`, which only makes a quality, for the first `i`, which means "by form". The section now shows `fahi marko` beside `fihi marko` and says which vowel does what. After that all four read `fahi manyo` as a female animal.

**What still fails.** GLM and Luna read `ur ho nanti narya`, I reckon this person is male, as someone who looks or behaves male. All four read the joined word `nantannarye` correctly. The guide now says to prefer the joined word for what someone is. We have not tested that last change.

Haiku also wrote one sentence with two `-a` words. We counted its "looks female" for `fihi narya` as right, though it left out behaviour.

The prompts, keys and replies are in [female-male](female-male/).

## 12. Would longer roots still divide one way?

Yes, if the third slot is a cluster other than `nt`, `nk` or `ns`. This one is a proof and not a test on readers: `longer_roots.py` searches every pair of readings of the same letters. It covers word shapes only, not names, mishearing or rude words.

Run `uv run python experiments/longer_roots.py`.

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

## 13. How much evidence is there for each root?

**Method.** Four kinds of evidence, fixed in [the rulings](../council/27-rulings.md) before we looked: outside word lists, use in translation, new words built on the root, and how hard the root is to replace. [Which roots earn their place](../docs/roots.md) explains each and shows the result.

**Stand-ins.** GPT 6.1 Terra and Kimi K3 each wrote the best compound or phrase for all 230 roots without using the root. GPT 6 Luna, Claude Haiku 5.5 and Gemini 4 Hydrogen read only its literal English and guessed the word. Exact matches counted at once. GLM 5.3 and Terra judged the other 477 pairs, and both had to say yes. They agreed on 452.

| | Right guesses |
| --- | --- |
| Terra's stand-ins | 432 of 690 |
| Kimi's stand-ins | 386 of 690 |
| 30 published compounds, mixed in | 48 of 90 |

Our own published compounds did no better than the stand-ins. The newcomers did not know that a lexicon existed, and most compounds need one.

**Cautions.**

- 25 stand-ins had English that promised more than the Nulsa says, so we struck them out. They are in [void.tsv](root-worth/void.tsv). Astra found the first one after the results were in.
- Terra judged some guesses about its own stand-ins, without knowing which.
- Use and building come from the same two translators. They are two measures and not two witnesses.
- The map from our roots to the published meanings is one member's judgment. It is in [concepts.tsv](root-worth/concepts.tsv).
- The outside score barely changes if each language family counts once: the correlation is 0.98.

**Gaps.** For the 60 strongest gaps, GPT 6.2 Sol and Claude Sonnet 5.6 each wrote a compound or phrase. For 56, at least two of three newcomers got one of the attempts. Then 55 words went into Nulsa sentences, with four readers who had the lexicon as it was before. 52 passed. One reader, Luna, misread most of the roots and got 7 of 55. [sentence-marks.tsv](root-worth/sentence-marks.tsv) holds the marks, which Opus gave by hand.

Run `uv run python experiments/root_worth.py score` and `uv run python experiments/root_worth.py gaps`.

## 14. What can't Nulsa say?

**Method.** 218 sentences that conlangers use to test grammar, 182 everyday sentences drawn at random from those that Tatoeba's volunteers have translated into the most languages, and 20 sentences in pairs that differ in one respect. GPT 6.2 Sol and Claude Sonnet 5.6 each translated all 420 and could use the lexicon and the checker. Kimi K3 read Sol's Nulsa and Gemini 4 Hydrogen read Sonnet's, and neither saw the English. GLM 5.3 and DeepSeek V4 Pro compared the two English sentences, not knowing whose they were.

The stricter judge decides. A workaround that a reader happened to understand is counted apart.

| Set | Translator | Arrives | Only tense, number or "the" lost | Loses a detail | Wrong | Lucky workaround | Not tried |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Everyday, 182 | Sol | 88 | 7 | 29 | 17 | 40 | 1 |
| | Sonnet | 116 | 4 | 27 | 8 | 17 | 10 |
| Structure, 218 | Sol | 44 | 22 | 110 | 17 | 24 | 1 |
| | Sonnet | 62 | 32 | 84 | 7 | 18 | 15 |
| Pairs, 20 | Sol | 12 | 2 | 4 | 1 | 1 | 0 |
| | Sonnet | 18 | 2 | 0 | 0 | 0 | 0 |

At least one of the two translations arrives for 127 everyday sentences, 105 structure sentences and all 20 sentences of the ten pairs. 168 fail this test: 115 lose something with both translators, and 53 more got through only as lucky workarounds.

**The judges.** We hid 20 wrong pairs among the 813. Each judge let two of them pass. They gave the same verdict on 531 real pairs and agreed on pass or fail for 620. DeepSeek was the milder one, so "the stricter judge decides" mostly means GLM.

**After the new words.** We added 54 compounds and tried 100 everyday sentences that nobody had used, with the same translators, readers and judges.

| Translator | Arrives | Only tense, number or "the" lost | Loses a detail | Wrong | Lucky workaround | Not tried |
| --- | --- | --- | --- | --- | --- | --- |
| Sol | 59 | 5 | 8 | 10 | 17 | 1 |
| Sonnet | 66 | 4 | 13 | 4 | 13 | 0 |

At least one arrives for 75 of 100, against 127 of 182 before. The difference could be chance. Each judge let one of the 20 planted errors pass, and they agreed on pass or fail for 188 of 199.

**A repair round that failed.** We had agreed to let a third translator retry the 115 sentences that lost something with both. GPT 6.1 Terra marked 98 of them impossible, among them "I laughed" and "Sit here by yourself", without trying a phrase. That tells us about Terra and not about Nulsa, so we took it no further. Its file is [repair-terra.tsv](completeness/repair-terra.tsv).

**Cautions.** The structure sentences come from old schoolbooks, full of kittens, ribbons and hemlocks. A percentage says as much about them as about Nulsa.

Run `uv run python experiments/completeness.py score`.

## 15. Does the translator tell the truth?

There are no subjects here, only checks. [The test](../site/test/translate.test.mjs) builds 4,000 English sentences from its word list. The translator accepts 2,720. Every result has to pass the checker, and a separate reader turns it back into English without seeing the original. 1,508 of those readings can go through the translator again, and all of them read the same the second time. Readings with "the" or a possessive are left out, because Nulsa can't carry "the".

That does not prove that a translation is right. Two council members tried to break it four times, and each time found false translations that had passed everything above. Most came from *he* and *she*. The first time we fixed the cases. The second time we wrote [a check](../site/src/js/references.mjs) that works out whom each `h-` means. After the third we added [a test](../site/test/lost.test.mjs) that takes out one word at a time: if the Nulsa stays the same, that word was being lost in silence. It makes over 3,000 comparisons and finds none. The fourth time the English word itself had two meanings, as in "is this book free?", and the reading repeated it. The reader now prints a word with only one. All of the council's sentences are in the tests too.

Of the 100 fresh sentences it translates 33. Of the first 182 everyday sentences it translates 75, but ten of those are stored phrases that we took from that same set.

## 16. Would more roots help?

There are no subjects here, only counts, made when Nulsa had 231 roots. In [972 translations](completeness/) by two models, 872 of 3,401 content words are compounds, 478 different ones. We asked how many syllables would go if the costliest compounds became roots.

| New roots | Two syllables each | Three syllables each |
| --- | --- | --- |
| 9 | 1.7% | 1.0% |
| 66, all the short shapes still free | 6.2% | 3.8% |
| 200 | 11.0% | 7.1% |
| 478, one for every compound | 16.9% | 10.1% |

Only 66 short shapes are free, so the lower rows of the second column can't happen. Two roots count as sound-alikes when they differ in one consonant slot, and only by sounds that are easily confused, such as *r* and *l*. A root has 2.1 of them now, would have 2.2 with nine more in the freest shapes, and 3.3 with every shape in use.

The 1,460 meanings of the World Loanword Database are a questionnaire and not a list of core concepts. On average one of its 41 languages has a word for 1,289 of them and a plain one for 911.

**Cautions.** These are the compounds that two language models chose. Sentences they could not translate are missing, and those are the ones that need new words most.

Run `uv run python experiments/root_size.py`.

## 17. Is *only* understood?

**Method.** The root `larna` and its rule went into the lexicon and the grammar. GPT 6 Luna, Claude Haiku 5.5, Gemini 4 Hydrogen and DeepSeek V4 Pro then read [14 sentences](only/sentences.tsv) that the grammar does not contain. Twelve use the root in different places. We wrote down what each means before anyone read it. Opus marked the readings, so check [the marks](only/marks.tsv).

**Result.** 44 of 48 readings got *only* right: Hydrogen and DeepSeek 12 of 12, Haiku 11 and Luna 9. The best compound for *only* had failed in all six guesses in experiment 13.

Two of the four misses are the same sentence, `or parne larni lala`, "the child only sang". Luna and Haiku read "is only a song", because `lala` can be either.

**Caution.** These readers had the rule in front of them, in a slightly earlier wording. The newcomers in experiment 13 did not, so the two results can't be compared directly.

## 18. Are the nine new roots understood?

**Method.** The nine roots of 31 December 2026 went into the lexicon with their short meanings and no rules. GPT 6 Luna, Claude Haiku 5.5, Gemini 4 Hydrogen and DeepSeek V4 Pro read [28 sentences](nine-roots/sentences.tsv). We had written down what each means. Four of the 28 were trials with no right answer. Then we wrote the rules and the same four read [14 new sentences](nine-roots/sentences-2.tsv). Opus marked the readings, so check [the marks](nine-roots/marks.tsv).

**Result.** 82 of 92 readings were right in every part before the rules, and 53 of 56 after. Of the ten misses in the first round, three got the new root right and something else wrong.

- **Big enough.** `mawi tarpa`, enough in a big way, failed with two of four. `tarpi mawa` worked with all four.
- **Too.** `maponnama`, beyond the limit, was read as *too* in five of eight cases without an entry and in 16 of 16 with one. `tarponnama`, beyond enough, did well too, but it means something else: a bath can be more than warm enough without being too hot.
- ***Duty* for *should*.** `ir ye karti pakwa` was read as an obligation or as "dutifully" by three of four, so *should* did need a root.
- **Not advised.** `ir ye ak paspi salsa` only denies the advice, yet all four read "you should not go". With the rule in front of them, only Haiku read a similar sentence exactly. Two made it "you needn't wait" and one "you shouldn't wait". People will slip here too.

**Our mistake.** One sentence is left out of the count. In `ar fampe parnu rasa on he nalta` we meant the child by `he`, but it points to the first one named, the parent. Two of four read it as the grammar says. The rule now names the person inside the clause.

**Changed since.** *White* was `sarna` in this test and is now `maspa`. The readers had the dictionary, so the test says nothing about how any root sounds.

**Caution.** Opus first counted 85 and 55, and Astra found the readings that were marked too kindly. The second round tested the rules by which we had just repaired the first, on the same models.

## 19. Which things does Nulsa miss most?

There are no subjects here, only counts. In the 2,044,152 English sentences of Tatoeba we counted the nouns that the translator's word list lacks. The first dozen things, picked from the list by Opus, who skipped people, places and whatever plainly has a compound, such as *movie*, a moving picture. Plurals count, and so do *telephone*, *bike*, *kitten* and *puppy*: *dog* 10,903, *phone* 6,158, *cat* 5,541, *coffee* 4,153, *train* 4,152, *bus* 4,084, *table* 3,687, *bicycle* 3,189, *wine* 2,364, *horse* 2,272, *tea* 2,212 and *apple* 2,146. For comparison: *tree* 4,800, *animal* 2,741, *plant* 1,540, *salt* 759, *oak* 165.

**Cautions.** Tatoeba is written by language learners and their helpers, so it is full of trains, dogs and people called Tom. English decides what counts as one word. And a missing word may only need a compound.

Run `uv run python experiments/missing_things.py` with the English export of Tatoeba.

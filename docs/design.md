# Why Nulsa is the way it is

## The thesis

English lets a speaker hide four things, and nobody notices, including the speaker:

1. How they know.
2. In what respect something counts as what they called it.
3. What is allowed to change.
4. Which kind of "not" they mean.

Nulsa makes each of these a single vowel or a single short word. You can still decline to say how you know, but you have to say `ar`, and everyone hears you decline.

This is also a list of what goes wrong between people and AI systems. "The tests pass" may mean the tool ran them, someone said so, or it seemed likely. In Nulsa those are `or`, `er` and `ur`, and "I haven't checked yet" is `uk or`.

## What we borrowed, and what we changed

| Source | What we took | What we did with it |
| --- | --- | --- |
| Esperanto | Lego words, the table of correlatives | Any root can be an affix, and compounds state how their parts relate, so a boathouse and a houseboat cannot be confused. The table of small words is a grid of vowels and consonants. |
| Lojban | Every sentence has one parse, vocabulary built by computer | Kept both. Dropped numbered argument slots, which are hard to memorise, for five endings that never change. |
| Toki Pona | A small vocabulary that nudges thought | 216 roots, but precise ones. |
| Ithkuil | Meaning packed into grammar | Only as much as fits in two vowels. |
| Quenya | Open syllables, liquids and nasals, the linking *n* | The sound of the whole language. |
| Arabic and Hebrew | Consonants hold the concept, vowels shift it | Every root is two consonant slots. The first vowel says in what respect, the last says what part. |
| Latin | Endings mark roles, so order is free for emphasis | Same, with five endings and no exceptions. |
| Chinese | Compounds from short dense units, no required tense or number | Same. |
| Tariana, Quechua, Turkish and Pirahã, among others | Marking the source of what you say | Compulsory, five ways, and usable in questions. |
| English | Taking words from everywhere | Root hooks from more than 30 languages. |

Two ideas we have not seen combined before are the vowel table doing the same work in three places, and compulsory marking of whether a choice is fixed. We have not done a literature search, so treat that as our impression.

## How the four probes work

**Source.** Five openers, from perceiving the thing itself to declining to say. Putting a denial in front denies the knowing, so absence of evidence (`ak or`) and evidence of absence (`or ak`) differ by word order.

**Respect.** The first vowel of any root. A plastic flower is `rikwa`, a flower by form, and not `rokwa`, a flower by substance. A metaphor is the same move: `tampo kiwa`, time is a river in how it behaves.

**What may change.** Astra's contribution. "Every night there's a bed for her" can be a promise of one bed or permission to move her. In Nulsa, once a clause says `al`, every, each other noun has to say `ol`, fixed, or `il`, may differ, unless it is already settled by a pronoun, a name or a word like "this".

**Kinds of not.** `ak` not, `ek` no longer, `ik` only seemingly, `uk` not yet. "Still" and "already" fall out as not-no-longer and not-not-yet, an old observation in linguistics (Löbner).

## Stress

Everyday speech stresses the last vowel, and verse may stress the one before it. The second is Esperanto's rule and close to Quenya's. The project's owner, the only person to have listened so far, found it more natural and the first more alien. We still chose the last vowel for speech, for two reasons:

- It carries who did what to whom, and English speakers tend to swallow unstressed endings.
- It varies. In our examples about half the stressed vowels are `a` under the speech rule, and more than nine in ten under the verse rule, because the respect vowel is usually left unmarked.

Verse stress earns its place when a line turns on the respect vowel, as Astra's "Ranko" does.

Pronouns were stressed in the first draft. That put beats side by side, *ranKO YI runKA*, so they are now light. The cost is that `we` and `wo` no longer have stress to protect the vowel that tells them apart. Watch for that when people start speaking.

## Colour

![Five hue words against English colour names](../assets/colour-wheel.svg)

The five hue words sit half a step away from English, so each English colour falls on a seam. Blue is `talsannala`, where sea meets dusk. "Where does blue end and green begin?" gets the answer that you are in the middle of `talsa`.

The five bands are not equal. `falya` is narrow and `talsa` covers a third of the wheel, because the English seams are unevenly spaced.

Real languages tend to put their colour words near shared focal colours, so this arrangement is deliberately unnatural. That is what makes it worth testing: compare how quickly people tell matched pairs of shades apart, before and after learning, against a group taught different seams. A gain at the Nulsa seams that the other group lacks would be hard to put down to English.

## What we claim, and how sure we are

| Claim | Status |
| --- | --- |
| Language does not determine what you can think | Established |
| Grammar that forces a choice directs attention while you are speaking | Well supported in some domains |
| Colour words speed up some colour judgements a little | Supported, effect size and mechanism contested |
| Speakers of languages with evidentials track sources better | Contested |
| Consonants matter more than vowels for recognising words | Well supported, with exceptions by language |
| Speaking Nulsa would make a person more careful about sources, respects or promises | Our guess. Nobody has tested it. |

These are the council's summaries from memory and have not been checked against the papers.

## What the experiments changed

- **The small-word table was wrong.** Newcomers' guesses showed that four of the five "which one" words were in the wrong place. They now score 74% on new models, up from 25%, though some meanings were reworded between the two runs.
- **The home vowel was cut.** The chair liked it. The data did not.
- **Judging by respect did not produce agreement.** We expected models to agree more about borderline cases when they answered by origin, form, substance and function. They agreed less. The respects bring out information a yes or no hides, and that is all we can say for them.

Details are in the [experiment log](../experiments/README.md).

## Recorded dissent

- **Neon:** natural origin and official status should not share `e`. A tomato is a fruit by growth and a vegetable by court ruling, and Nulsa calls both "origin".
- **Neon:** the language should have a short hedge. Doubt now takes ordinary words such as `kalsa`, likely, and that is too long for something people should do often.
- **Astra:** speakers may hear `il` as "must differ" when it means "may differ". If that happens in practice, the language has created the planning error it was built to prevent.
- **Astra:** draft 2 should have added three roots and left the fourth place open. `falta`, lack, took it.
- **Astra:** dignity should not be built from `talya`, worthy, because worth suggests something earned. The council agreed, so the word is still missing.
- **Opus:** all of this has been tested on language models. The first person to try to hold a conversation will find things we did not.

## Next

1. Put it in front of a person. An hour with the primer will teach us more than another round of models.
2. Record a human voice, and check that listeners can tell the light pronouns `we` and `wo` apart. Say `or we yo parta` and `or wo ye parta` in a noisy room and ask who saw whom. The samples in `assets/audio/` are synthetic.
3. Test whether anyone hears `il` as "must differ".
4. Give the commonest opposites roots of their own. `lankontarsa`, short, is four syllables, and it begins with the same `lank-` as `lanka`, the word it reverses. Test whether listeners confuse them.
5. Settle "fixed per child". One learner wrote `ol sanko ox parne`, a fixed bed for each child, which the rules forbid in favour of `il sanko ox parne`. Its reader understood it anyway. The learner may have the better idea.
6. Grow the vocabulary where the texts ran out: *free*, *dignity*, *read*, kin terms, weather, the body.
7. Decide whether official status deserves its own marking.

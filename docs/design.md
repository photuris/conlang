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
| Toki Pona | A small vocabulary that nudges thought | 240 roots, but precise ones. |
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

**Kinds of not.** `ak` not, `ek` no longer, `ik` only seemingly, `uk` not yet. `ok` stays empty, because a listener may hear "yes" where the speaker means "not". People also say "OK, please come" out of habit. As a denial, `ok um ye fara` would mean "I'm not asking you to come". "Still" and "already" fall out as not-no-longer and not-not-yet, an old observation in linguistics (Löbner).

## Short replies

The council that designed Nulsa was later asked for a language with no brief at all. It came up with Tala, which let speakers be vaguer but was better at repairing a conversation. If you only caught "saw", you could ask for the rest in two words. In Nulsa you had to build a whole sentence.

Short replies fix that without a new word, because an ending already says where its piece belongs. A reply is read as a full sentence, so the old rules decide what "not" covers, what the opener vouches for and whether a choice is hidden. "Who learns a book?" "Every child" is refused until you say whether it is one book.

It costs two things:

- A forgotten `-a` word is no longer an error. The checker can only say that it sees a short reply.
- Pauses matter more. If replies could be run together with other sentences, a listener who blurs *r* with *l*, *m* with *n* and *s* with *sh* could mishear 810 of 1,903 test sentences, up from 98. So a short reply must stand alone between pauses, which brings the figure to 110.

## What earns a root

Nulsa's root shape allows 315 roots. Eighteen sound rude somewhere and 240 are used, so 57 are left.

Look for a compound or a phrase first. A meaning earns a root only if it passes all three tests:

1. **The best alternative fails.** Newcomers misread it, listeners mishear it, or it hides a difference that matters.
2. **The need is real.** Two people who translated the same everyday talk separately both ran into it, or you can name three everyday words that need it as a part, or a mix-up could hurt someone.
3. **The sound is safe.** Nothing in its field, and nothing that could take its place in a sentence, sounds like it. No form of it is a slur.

When in doubt, leave it out.

To show a need, give every council member the same ten everyday exchanges, none of them seen before. Each translates alone and lists what was missing before anyone compares. To show that a compound fails, ask four newcomers separately what it means, without offering choices. It fails if fewer than two get the meaning or something close. Being long is not a failure until listeners mishear the word.

This rule dates from 29 December 2026 and applies to new roots only. A day later we [ranked all 230 roots by evidence](roots.md) and tried the rule on the 60 strongest gaps. A good compound or phrase existed for 56 of them. One of the other four, *only*, became the root `larna`, with the owner's approval.

**Words may still change.** On 30 December 2026 the owner decided that published words can be taken back, because nobody has learned them yet. That ends on the day somebody does. Until then a change still needs the owner's yes.

On 31 December 2026 the owner approved nine more short roots. Seven were named, *laugh, enough, allow, push, pull, white* and *should*, and the council filled the other two places with *sit* and *stand*. For the first six every compound had failed. *Should* had no working form, and *duty* can't stand in for it. *Sit* and *stand* could be said, but only in six syllables or more. The old word for *sit*, `palkonrarenmana`, is withdrawn, the first published word to be taken back. `falsa`, full, stays where it is.

**The first 212 roots had no such test.** Opus wrote 229 meanings in one sitting, field by field, from general knowledge and without a frequency list. It then cut 17 to save shapes, mostly on the guess that a compound would do. Astra and Neon chose sounds for that list and were not asked about the meanings. *Salt* was one of the 17, and Nulsa still cannot say it. The owner doubted that every root was a core concept, and the ranking supports them: newcomers recognised a stand-in for most of the lowest 60. The 18 roots added later had one test: does a clear compound or phrase already say it?

**A second length.** A root could take a third slot, as in `saralta`. Unspaced text still splits only one way if that slot is a cluster other than `nt`, `nk` or `ns`, which [a script](../experiments/longer_roots.py) proves. That allows up to 5,985 more shapes. We have not studied how such roots sound, how easily they are misheard or which are rude, and we have not built any.

**Safe sounds.** Two words that could fill the same place in the same sentence may not sound alike. That turned down several good shapes. `kansa` could not mean "tired", because `kansi maha`, works tiredly, is too close to `pansi maha`, works again. It means "itch". For the nine roots of 31 December we [counted how often](../council/41-rulings.md) each sound-alike fills the same place in our translations. *Allow* could not be `pama`, because `tama`, hope, takes the same kind of clause, and *white* could not be `falka`, because a bird can be `farka`, above. Before anything was published it was `sarna` for a while, which means scabies in Spanish and Portuguese, and then `nalpa`, which is too close to `ralpa`, cold, for milk and snow. Astra caught both. It is now `maspa`, from Greek *áspro*.

## Female and male

`faha` and `nanta` were published as "woman" and "man", against Neon's vote. The project's owner then asked whether they should describe a person, an animal or anything else that has a sex. All three council members agreed, Neon withdrew its objection, and on 29 December 2026 the roots became "female" and "male". `narya`, person, is now the only short word for a person, and *woman* and *man* are built from it. It is the first time a published root has changed its meaning.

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
- **Newcomers outvoted us on pictures.** We test compounds on models that have never seen the language, and drop or change what they misread. Six of the first sixteen everyday ones went that way.
- **The primer now shows short replies in full.** Before, four models wrote out 37 of 48 correctly. After, four other models got 48 of 48.
- **Most missing words were waiting to be built.** We expected to need new roots. Newcomers understood compounds for nearly all of the gaps, and 54 went into the lexicon.
- **The council's advice for *should* failed.** All three of us voted for `ir fansa on ye pakwa`, it's good that you sleep. Four readers took it for "I'm glad you're sleeping".
- **Judging by respect did not produce agreement.** We expected models to agree more about borderline cases when they answered by origin, form, substance and function. They agreed less. The respects bring out information a yes or no hides, and that is all we can say for them.

Details are in the [experiment log](../experiments/README.md).

## Recorded dissent

- **Neon:** natural origin and official status should not share `e`. A tomato is a fruit by growth and a vegetable by court ruling, and Nulsa calls both "origin".
- **Neon:** the opener of a short reply should vouch only for the pieces in it. A says `er parne marko parta`, I'm told the child saw a bird. B, who saw only a friend walk by, says `or rafe`, and hearsay has become an eyewitness report. The council's answer is that B has claimed too much and should say less. Neon's is that people will do it anyway.
- **Neon:** itching is too rare for a root. Opus now agrees. Astra would keep it, because care needs it told apart from pain.
- **Astra:** "A word can be understood perfectly and still cost too much to say repeatedly." Measured difficulty in frequent speech should count against a compound even when listeners get its meaning.
- **Astra:** "Shame can accompany guilt, fear can misjudge danger, and a lack of wonder can be contentment. Teach those compounds as conventions." They are `kaltenpanka`, `tarmonnata` and `faxonfalta`.
- **Neon:** the language should have a short hedge. Doubt now takes ordinary words such as `kalsa`, likely, and that is too long for something people should do often.
- **Astra:** speakers may hear `il` as "must differ" when it means "may differ". If that happens in practice, the language has created the planning error it was built to prevent.
- **Astra:** draft 2 should have added three roots and left the fourth place open. `falta`, lack, took it.
- **Astra:** dignity should not be built from `talya`, worthy, because worth suggests something earned. The council agreed, and dignity now has a root of its own, `lalta`.
- **Opus:** all of this has been tested on language models. The first person to try to hold a conversation will find things we did not.

## Next

1. Put it in front of a person. An hour with the primer will teach us more than another round of models.
2. Record a human voice, and check that listeners can tell the light pronouns `we` and `wo` apart. Say `or we yo parta` and `or wo ye parta` in a noisy room and ask who saw whom. Then try the pairs most likely to slip: `rarti` and `ralpi`, right and cold, and `lalti` and `larpi`, with dignity and pretending. The samples in `assets/audio/` are synthetic.
3. Test whether anyone hears `il` as "must differ".
4. Test whether listeners confuse a word with its opposite. `lankontarsa`, short, begins with the same `lank-` as `lanka`, long. If they do, put the commonest opposites through the rest of the [root test](#what-earns-a-root).
5. Settle "fixed per child". One learner wrote `ol sanko ox parne`, a fixed bed for each child, which the rules forbid in favour of `il sanko ox parne`. Its reader understood it anyway. The learner may have the better idea.
6. Decide whether to add longer roots by [the rule we propose](roots.md#core-words-and-compressed-words). The owner chooses.
7. Find a way to compare amounts and to say *no more than*. Our first try [was misread](roots.md#what-nulsa-cannot-say).
8. Find words for *salt*, *cat* and *dog*. That waits for step 6.
9. Decide whether official status deserves its own marking.

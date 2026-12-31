# Which roots earn their place?

On 29 December 2026 the project's owner asked whether every root is a "core" concept, whether basic ones are missing, and how many core concepts there are. This page holds the answers. The method was [fixed in writing](../council/27-rulings.md) before anyone saw a result. All the translators, readers, guessers and judges were language models, so none of this shows what people would do.

## How many core concepts are there?

Nobody has found a number. Published answers run from about 65, Wierzbicka's semantic primes, through Swadesh's 100 or 207 and the 850 words of Basic English, to the 2,000 or so words that learners' dictionaries use for their definitions. Each was made for a different job.

So we looked for a natural edge. The World Loanword Database records 1,460 meanings in 41 languages and says whether each word is plain or built from others. If some meanings were core and the rest were not, the counts would show a gap.

![How many languages have a plain word for each of 1,460 meanings](../assets/plain-words.svg)

They do not. The counts fall away smoothly, so "core" is a line that somebody draws. 51 meanings have a plain word in at least 39 of the 41 languages. Nulsa has a root for 19 of them. The others include *tooth*, *blood*, *salt*, *dog* and *nose*.

A learner has a better question: how much can I say with the words I know?

![Everyday sentences you can say as you learn more roots](../assets/learning-curve.svg)

It depends on which words you learn first. We made a teaching order that takes, at each step, whatever finishes another sentence with the fewest new roots. In that order, 50 roots let you say 71 of our 182 everyday test sentences, and 100 let you say 119. In a random order, 50 cover about 10 and 100 about 27. It is a good order and not the best possible one, and it was built from these same sentences, so expect less from others. The lines stop below 100% because Nulsa could not say the rest.

The [practice cards](https://nulsa.vercel.app/practice) follow the teaching order. The first 50 are:

`salsa` go, `fanka` eat, `naha` want, `kanka` think, `masa` say, `nanka` now, `pakwa` sleep, `paya` name, `fampa` parent, `fansa` good, `farya` believe, `marsa` true, `fata` promise, `fawa` live, `faxa` wonder, `parta` see, `kapa` joy, `falta` lack, `kata` can, `nalsa` language, `paska` fish, `fara` come, `kana` day, `karya` book, `sarma` continue, `lala` song, `lansa` try, `lapa` end, `lawa` love, `faha` female, `narya` person, `malka` before, `marpa` sick, `masta` remember, `mawa` big, `nama` surpass, `nanya` search, `narna` far, `narpa` house, `narsa` drink, `ralya` belong, `rarka` thing, `farpa` word, `maha` work, `paxa` place, `mana` stay, `sanya` know, `faska` water, `manta` make, `kalta` mistake.

## Would more roots help?

A language in the database has a plain word for 911 of the 1,460 meanings on average. So people do manage far more than Nulsa has. But they learn them over a lifetime. When Nulsa had 231 roots, we measured what a bigger set would buy.

| Change | Syllables saved in our translations | Similar-sounding neighbours for each root |
| --- | --- | --- |
| None | | 2.1 |
| Nine more short roots | 1.7% | 2.2 |
| All 297 usable short shapes | 6.2% | 3.3 |
| A longer root for every compound our translators built, 478 of them | 10.1% | not measured |

The savings are estimates from 972 translations, if each new root replaced one of the costliest compounds. The count leaves out the sentences that Nulsa could not say, so it misses the best reason for more roots. Most of those failed for want of a thing, such as *cat* or *oak*, and no compound tells you which animal is meant.

All three council members therefore gave the same answer on 30 December 2026: keep the short roots few and build with them, and add a second, open set of three-syllable roots for things that compounds can't pin down. The owner approved [nine more short roots](design.md#what-earns-a-root), which makes 240, and asked for a system before anything longer is added.

## Core words and compressed words

This is a proposal. No longer root exists yet.

The owner's idea is that language compresses. A "small house animal" becomes a *cat* once people talk about it often enough. So short roots should be kept for core concepts, and longer ones for compressed specifics, such as *oak* or *dog*. The core might be what a caveman would understand.

We checked that last part, and it points the other way. The first two columns say how many of 41 languages have any word and a plain word. The last one says in how many of two million everyday English sentences the word turns up, with plurals, and with *puppy* and *kitten*.

| Meaning | Any word | Plain word | Sentences |
| --- | --- | --- | --- |
| dog | 41 | 39 | 10,903 |
| cat | 41 | 40 | 5,541 |
| tree | 41 | 37 | 4,800 |
| animal | 41 | 34 | 2,741 |
| plant | 34 | 21 | 1,540 |
| oak | 22 | 19 | 165 |
| pine | 28 | 22 | 144 |

More languages have a plain word for *dog* than for *animal*, and people say it four times as often. *Oak* depends on where you live. What sets *animal* and *tree* apart is that other words are built from them. All three council members agree with the split. Opus would draw the line by the work a word does:

1. **No root** if a short compound says it and newcomers understand.
2. **A short root** if it isn't a thing at all, such as a deed, a quality or an amount, or if at least three everyday words are built from it: *tree, bird, water*.
3. **A longer root** if it is one kind of thing, people often need it, and no short compound tells you which: *dog, cat, oak, salt*.

You could then hear which kind of word it is. On five more rules all three agree:

- **Two lengths, not three.** How early you learn a word is a different question. Stages belong in the teaching order, and the first stage would hold *dog* as well as *go*.
- **The last stage has branches.** A sailor needs *mast* and a cook needs *cumin*. No adult needs all of it.
- **Every longer root has a description in short roots**, and it names the class. Whoever knows the short roots can ask about any word and understand the answer. The description explains the word and does not replace it: a ferret also hunts mice indoors.
- **Its sound comes from a real language**, like the short ones. If all animals sounded alike, the words that most need telling apart would be the hardest to tell apart.
- **Words enter one at a time**, by [a count](../experiments/missing_things.py) of how often everyday sentences need them, and after a test with newcomers. Leaving out people, places and what plainly has a compound, the things missed most are *dog, phone, cat, coffee, train, bus, table, bicycle, wine, horse, tea* and *apple*. Some of those may turn out to have a good compound.

The council differs on the line itself. Astra would call a word short if our translators used it five times or built two words from it, and longer if there is any other sign of need. Neon would not give every deed and quality a short root, only the small helpers such as *should* and *enough* and whatever builds three everyday words. Neon also counts *blood* as short. [All the answers](../council/41-rulings.md) are on record.

## The ranking

Four kinds of evidence count equally. Each is turned into a place from 0 to 100 among the 230 roots, and the score is their average.

| Evidence | What it counts |
| --- | --- |
| Outside | Half: how many of 41 languages have a plain word for the meaning. Half: how many different authors put it in a published list of basic words. |
| Use | How often two translators needed the root in 420 test sentences. |
| Building | How many different new words they built with it. |
| Hard to replace | Two writers each made the best stand-in for the root without using it, and three newcomers read only its literal English. The more of them who missed the meaning, the stronger the root. |

A question mark means that there is no evidence, and the average skips it. The last column is the better of the two stand-ins. We struck out 25 stand-ins whose English promised more than the Nulsa says.

**The strongest**

| Place | Root | Meaning | Languages | Authors | Uses | Built | Newcomers, of 3 | Stand-in |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `paxa` | place | 38 | 7 | 48 | 17 | 0 | Staying of thing |
| 2 | `faska` | water | 40 | 153 | 15 | 12 | 1 | Flow for drinking |
| 3 | `fanta` | wind | 40 | 104 | 17 | 11 | 1 | Flow of sky |
| 4 | `fasta` | cloth | 39 | 25 | 28 | 12 | 2 | Joined threads |
| 5 | `tampa` | time | 38 | 3 | 56 | 22 | 2 | The before and the after |
| 6 | `narpa` | house | 38 | 93 | 67 | 29 | 3 | A place for living |
| 7 | `takwa` | event | ? | ? | 14 | 6 | 0 | Change of time |
| 8 | `narya` | person | 35 | 113 | 82 | 24 | 3 | Thinking animal |
| 9 | `taha` | cause to be | ? | ? | 42 | 5 | 2 | Make for existence |
| 10 | `rakwa` | flower | 38 | 98 | 14 | 7 | 1 | Rose-like leaf of tree |
| 11 | `rafa` | friend | 34 | 24 | 21 | 6 | 0 | Person like love |
| 12 | `lana` | tree | 37 | 159 | 29 | 20 | 3 | Big thing with leaves |

**The weakest**

| Place | Root | Meaning | Languages | Authors | Uses | Built | Newcomers, of 3 | Stand-in |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 207 | `nansa` | anger | 28 | 2 | 2 | 0 | 2 | Wanting to fight |
| 208 | `faya` | become | 25 | 4 | 2 | 0 | 2 | Beginning to be different |
| 209 | `ranta` | longing | ? | 0 | 1 | 1 | 2 | Need of far |
| 210 | `nasta` | left | 33 | 67 | 0 | 0 | 3 | Opposite of right side |
| 211 | `farsa` | copy | ? | ? | 0 | 0 | 2 | Make for sameness |
| 212 | `sarka` | pain | 32 | 8 | 4 | 0 | 3 | Grief from body |
| 213 | `ralma` | hard | 33 | 31 | 1 | 0 | 3 | Opposite of soft |
| 214 | `kansa` | itch | 21 | 4 | 0 | 0 | 1 | A want for a little cut |
| 215 | `tama` | hope | 18 | 1 | 6 | 1 | 3 | Thought for joy in future |
| 216 | `sarsa` | calm | ? | ? | 6 | 0 | 3 | Absence of anger |
| 217 | `rarta` | right | 31 | 69 | 0 | 0 | 3 | Opposite of left side |
| 218 | `farna` | return | 26 | 15 | 4 | 0 | 3 | Going again |
| 219 | `kama` | divide | 27 | 7 | 1 | 1 | 3 | Opposite of join |
| 220 | `larya` | moment | ? | 0 | 4 | 1 | 3 | A small time |
| 221 | `rarna` | forget | 21 | 22 | 3 | 0 | 3 | Absence of remembering |
| 222 | `parpa` | test | ? | 0 | 1 | 0 | 2 | A search for mistakes |
| 223 | `rana` | choose | 29 | 16 | 2 | 0 | ? | ? |
| 224 | `kalsa` | likely | ? | ? | 3 | 0 | 3 | Near certain |
| 225 | `pawa` | build | 27 | 7 | 2 | 0 | 3 | Making of house |
| 226 | `mampa` | dream | 20 | 21 | 0 | 0 | 3 | Picture from sleep |
| 227 | `sama` | gift | ? | 5 | 1 | 0 | 3 | Giving from love |
| 228 | `sarya` | certain | 22 | 0 | 2 | 0 | 3 | Absence of doubt |
| 229 | `kaska` | almost | ? | 1 | 1 | 0 | 3 | Near to the end |
| 230 | `santa` | doubt | 18 | 0 | 0 | 0 | 3 | Opposite of belief |

The [whole table](../experiments/root-worth/ranking.tsv) also shows how far each root moves when one kind of evidence is left out. Many move a long way, so read a place as a hint. The sources favour bodies, animals and weather. They have no opinion on *copy* or *dignity*.

**86 roots could go at the same time.** For each of them at least two of three newcomers understood the stand-in, and no stand-in needs another root that has gone. Nulsa could run on about 144 roots, with longer words. We have not tried it on sentences.

We kept all 230. *Return* could be "going again", but short words for common things are worth having. The ranking now decides something else: a new root has to do better than these.

## What was missing

We took the 60 strongest gaps, asked two writers for the best compound or phrase for each, and had newcomers guess. For 56 of the 60, at least two of three got one of the attempts. A guess from tidy English is easy, so the best words then went into Nulsa sentences for four readers who had no dictionary entry for them. 52 of 55 passed.

So most of what we lacked were entries and not roots. The lexicon gained 54 compounds, among them `tayunpanta` ear, a door for hearing, `lalsonranka` tongue, a hand of the mouth, `naltonnama` win, surpassing in play, and `rankenlakwa` throw, sending from the hand.

For eight we found no good compound: *laugh*, *salt*, *enough*, *cat*, *white*, *push*, *pull* and *allow*. Six of them have been roots since 31 December 2026. *Salt* and *cat* are still missing.

*Only* was the strongest case for a new root. Both writers proposed the same compound, three newcomers guessed at each version, and none understood either. The word also changes who did what. The owner chose `larna`, root 231. Four newcomers who had just read [its rule](grammar.md#meaning-rules) got it right in 44 of 48 readings.

## What Nulsa can and cannot say

Two translators from different families each translated the same sentences. Readers from two other families saw only the Nulsa and wrote down what it said. Two judges compared that with the original, and the stricter one decided. A workaround that a reader happened to understand does not count.

| | Sentences | At least one translation arrives |
| --- | --- | --- |
| Everyday sentences, drawn at random | 182 | 127 (70%) |
| Sentences that test grammar | 218 | 105 (48%) |
| Ten pairs that differ in one respect | 20 | 20 |

All ten pairs, 20 sentences, came through. They test differences such as *may* and *can*, *no longer* and *not yet*, and one book for all or a book each.

Then we added the new words and tested 100 fresh everyday sentences on the same models. At least one translation of 75 arrived. That is a little better than 70%, and with 100 sentences it could be luck. What did change is that the translators hardly ever gave up. Before, they left 11 of 364 everyday translations blank, and now 1 of 200.

### What Nulsa cannot say

- **Things.** Most failures lack a word for an animal, plant or object: *kitten*, *bicycle*, *oak*, *ribbon*. That will always be so. 240 roots cannot name everything, and neither do the first 240 words of any language.
- **Comparing amounts.** "I have more time than Tom" was read as "I am older than Tom".
- ***No more than*.** *Only* was on this list until `larna`, and *should*, *enough* and *too much* until 31 December 2026. Our first try at *should* was `ir fansa on ye pakwa`, "it's good that you sleep". Four readers took it for "I'm glad you're sleeping".

Four other gaps in the grammar turned out to have an answer already. *With*, *how long*, *how many* and *when* are now [in the grammar](grammar.md#everyday-constructions).

## The translator

The [translate page](https://nulsa.vercel.app/translate) knows a small part of English. It runs on your own device. It asks when English leaves something out: how you know, whether it is one book or many, whose book it is. When it doesn't know a word or a kind of sentence, it says so. Below each sentence it reads the Nulsa back in English. That reading is made from the Nulsa alone, so it can show a mistake.

It showed several. "Give a wall to him" came out as "give a wall to the wall", because `h-` means the first noun you say. Astra and Neon then broke it again and again, mostly with *he* and *she*, and [everything they found is written down](../council/33-rulings.md). The page now works out whom each `h-` means in the finished sentence, and refuses if that isn't who the English meant.

It is small. Of the 100 fresh sentences it translates 33 and refuses the others.

## Sources

- Haspelmath, Martin and Uri Tadmor (eds.), 2009. *World Loanword Database*. Leipzig: Max Planck Institute for Evolutionary Anthropology. [wold.clld.org](https://wold.clld.org), CC BY 4.0. We counted its "unanalyzable" words.
- List, Johann-Mattis and others. 2026. *Concepticon* 3.5. Leipzig: Max Planck Institute for Evolutionary Anthropology. [concepticon.clld.org](https://concepticon.clld.org), CC BY 4.0. We used the 239 lists tagged "basic" and counted each first author once.
- Everyday sentences, and the count of two million: [Tatoeba](https://tatoeba.org), CC BY 2.0. The numbers in [everyday.tsv](../experiments/completeness/everyday.tsv) lead to each sentence and its author.
- Structure sentences: the 218 [conlang syntax test cases](https://cofl.github.io/conlang/resources/mirror/conlang-syntax-test-cases.html), collected by Gary Shannon. We cite them by number.
- The figures for semantic primes, Swadesh, Basic English and learners' dictionaries are from memory and have not been checked.

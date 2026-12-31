# Nulsa grammar

The reference. Start with the [primer](primer.md). The parser in `src/conlang/` implements everything here, and a test runs every example in this folder through it.

## Sounds

| | Lips | Tongue tip | Palate | Back | Throat |
| --- | --- | --- | --- | --- | --- |
| Stops | p | t | | k | |
| Nasals | m | n | | | |
| Fricatives | f | s | x (*sh*) | | h |
| Liquids | | l, r | | | |
| Glides | w | | y | | |

Vowels are `a e i o u`. There are no other sounds and no tones. Vowel length never tells two words apart.

- `p t k` may be voiced. No word depends on it.
- `w` may be said as *v*. `f` must stay voiceless, or `we ho` and `feho` would sound the same.
- Where a join meets a root in *n*, as in `fahannaryo`, say both. In a short reply one *n* can change the sentence: `or fahannaryo`, a woman, and `or faha naryo`, a person is female.
- Any *r* will do. Before `k`, `n` may be said as in *sink*.

**Stress** falls on the last vowel of every content word: *ranKO*, *parnunkarYO*. That vowel carries the word's part in the sentence, which is the costliest thing to mishear. Particles and pronouns are light, so the stresses of two Nulsa words never meet: *wi ranKO yi runKA*. If a sentence has no content word or name, every pronoun in `-a` takes the stress: *or HA*, *or HA ax HA*. If there is none of those either, the last pronoun does: *os XO*, *os xe XO*. A name keeps its own stress, which may land beside another.

Light vowels are never reduced. `we` and `wo` differ only in the vowel, so say it in full.

**In song and verse** the stress of content words may move to the vowel before the last: *RANko*, *parnunKARyo*. Keep to one pattern within a line. Everything else stays the same. No two words differ by stress, so this is an accent and never changes the meaning. It brings out the respect vowel, as when *RINka* becomes *RUNka*.

**A pause** separates sentences. In writing it is a full stop, question mark or exclamation mark. Without the pause a sentence still splits one way for anyone who hears all the sounds, but a listener who merges *r* with *l*, *m* with *n* or *s* with *sh* needs it. A [short reply](#short-replies) always needs a pause on each side.

## Word shapes

| Kind | Shape | Example |
| --- | --- | --- |
| Root word | C V M V | `marko` |
| Compound | root `n` root, repeated | `parnunkaryo` |
| Particle | V C, where C is one of `r s m l n x k` | `or` |
| Pronoun | one of `w y h x`, then V | `we` |
| Name | anything, with a capital | `Astra` |

C is one of `p t k m n s l r f`. M is a single consonant or one of `mp nt nk ns ny lp lt lk lm ls ly rp rt rk rm rn rs ry sp st sk kw`.

These shapes never overlap, so unspaced text divides into words without a dictionary. Names are the exception: they need a pause in speech and a capital in writing.

## The vowels

| | Core sense | Part in the sentence (last vowel) | Respect (first vowel) | Link (before `n`) |
| --- | --- | --- | --- | --- |
| a | the whole | predicate | unmarked | both K and Y |
| e | out of | doer, mind, cause | by origin | from K |
| i | like | quality, manner, setting | by form | like K |
| o | of | affected, described | by substance | of K |
| u | toward | recipient, goal | by function | for K |

### Part in the sentence

A participant that acts, or whose mind it is, takes `-e`. A participant that is acted on, perceived, or described takes `-o`. With a one-word description such as `narya`, is a person, the participant is `-o`.

A participant may be left out, and the sentence then says nothing about it. `or mafa` is a complete sentence: it's raining.

### Respect

`a` is unmarked and makes no comment. The other four say in what respect the word applies.

- **By origin** covers birth, growth, making, and status conferred by an act, such as a legal person. When two origins conflict, as with a tomato that botany calls a fruit and a court called a vegetable, name the authority in a setting.
- **By form** covers looks and behaviour.
- **By substance** covers what a thing is inside, including inner experience for words about minds.
- **By function** covers the job done.

A respect says how a word applies. It does not say the word fails to apply in other respects. To say that, deny them.

### Links

The link vowel states how the first root relates to the second. The second root is the head and carries the ending. With three roots or more, join from the left: `parnunkaryunnarpa` is a house for [books for children]. A respect can be marked on any root. [Building words](words.md) shows how to make your own.

## Particles

| | -r claim | -s question | -m neither | -l which | -n clause | -x join | -k denial |
| --- | --- | --- | --- | --- | --- | --- | --- |
| a | undisclosed | on any basis | I hereby declare | every | if | and | not |
| e | told | what have you heard | it is required | some amount | because | or | no longer |
| i | felt, remembered | what do you feel or remember | imagine | one, may vary | which | namely | only seemingly |
| o | perceived | what have you perceived | I wish | a certain one | that | per | *unused* |
| u | reasoned | what do you reckon | please | this, that | so that | close | not yet |

`ok` is unused on purpose, because a listener may hear "yes".

## Formal grammar

Braces repeat, brackets are optional, bars separate choices. `WORD-x` is a root word or compound ending in that vowel.

```text
text       = sentence { sentence } | short
sentence   = opening clause
short      = opening { denial } piece { piece }
opening    = { denial } opener { "ax" opener }
opener     = particle in -r, -s or -m
clause     = item { item }                      exactly one is a predicate
item       = { denial } ( piece | predicate )
piece      = phrase | setting | subclause
denial     = "ak" | "ek" | "ik" | "uk"

phrase     = noun { "ax" noun } | noun { "ex" noun }
noun       = [ which ] { quality } head { per } [ relative ] [ "ix" noun ]
head       = WORD-e | WORD-o | WORD-u | pronoun-e/o/u [ NAME ]
which      = ( "al" | "il" | "ol" | "ul" ) [ "el" ] | "el"
quality    = unit { "ax" unit } | unit { "ex" unit }
unit       = WORD-i | pronoun-i [ NAME ]
per        = "ox" ( WORD-e/i/o/u | pronoun-e/o/u )

predicate  = does { "ax" does } | does { "ex" does }
does       = { quality } ( WORD-a | pronoun-a [ NAME ] )

setting    = [ which ] quality { quality } "ux"
relative   = "in" inner [ "ux" ]
subclause  = ( "an" | "en" | "on" | "un" ) inner [ "ux" ]
inner      = [ opening ] clause
```

Further conditions:

1. All nouns in one phrase end in the same vowel, and so does a noun after `ix`.
2. The `ux` that closes a clause may be dropped only at the end of a sentence. The `ux` that closes a setting may never be dropped.
3. If a clause contains `al`, every other noun in that clause needs `al`, `il`, `ol` or `ul`, or must be a pronoun or carry a pronoun quality such as `wi`.
4. Only an `il` noun may take `ox`. The `ox` word must match, letter for letter, exactly one `al` word in the same clause with no denial between them. Nouns after `ix` count.
5. Each sentence stands between pauses. Sentences run together are never read as short replies.
6. Conditions 3 and 4 apply to a short reply as it reads in full.

## Meaning rules

**Scope runs left to right.** A denial covers everything after it in its clause. It always covers the predicate, wherever the predicate was said. A denial also starts a new stretch. It follows that you cannot assert something and deny only its reason in one sentence. Use two: `or we marko parta. or ak en ho pafa ux we ho parta.` I saw the bird. It isn't because it fell that I saw it.

**Within one stretch**, `ol` is chosen first, then `al` ranges over every case, then `il` is chosen afresh for each case. With `ox`, `il` is chosen afresh only when the named things change. `il` permits a difference and does not promise one. With no `al` in its stretch to vary with, `il` is just "some one": `ar al parne ak il karyo sanya`, no child knows any book.

| Sentence | Meaning |
| --- | --- |
| `ar al parne ol karyo sanya` | One book is known to every child. |
| `ar al parne il karyo sanya` | Every child knows a book, perhaps different ones. |
| `ar ak ol karyo al parne sanya` | No single book is known to every child. |
| `ar al parne ak ol karyo sanya` | No child knows any book. |

**Denial before the opener** denies the knowing, asking or requiring, and leaves the content open. `ak or mafa` neither claims nor denies rain. `uk or mafa` says I have not yet seen whether it is raining. `ik or mafa` says I only seem to see rain. After a denied opener, `x-` names what isn't known: `ak ir xo pafa` is "I don't remember who fell".

**Phase.** `ek P` says P was so and is not. `uk P` says P is not so and is expected. Both take their background for granted, and denying them leaves the background standing. So `ak ek P` is "still": P was so, and has not stopped. `ak uk P` is "already": P was to be expected, and is so. If P was never so, neither `ek P` nor `ak ek P` is a proper thing to say.

**Only.** `larni` says that nothing else fits. It covers whatever follows it in its phrase, so its place decides the meaning. It comes before any other quality and after a word like `ul`.

| Sentence | Meaning |
| --- | --- |
| `or larni parne marko parta` | The child saw a bird, and nobody else did. |
| `or parne larni marko parta` | The child saw a bird, and nothing else. |
| `or parne marko larni parta` | The child saw the bird, and did nothing else to it. |
| `or larni parno ax marko pafa` | The child and the bird fell, and nobody else did. |
| `ar larni rati ux we maha` | I work at night, and at no other time. |
| `or parne ak larni marko parta` | The child saw the bird and something else too. |
| `or larni parne ak marko parta` | The child didn't see a bird, and everybody else did. |

Like *no longer*, it takes something for granted: that the rest of the sentence is true of what `larni` picks out. A denial leaves that standing, so `or ak larni parne marko parta` is "not only the child saw a bird". Use `larni` once in a clause. Before a noun it never means "the only child". For that, make the root the main word: `ar ul karyo larna`, this book is the only one. It shuts out other things and not larger amounts: `ar we larni rarsi karyo ralya` says that I have two books and nothing else, and not "no more than two".

**Should.** `paspa` is advice, and the opener says where it comes from: `ir` from your feeling, `er` from somebody else, `ur` from your reasoning. A demand is `em`, and a duty that somebody has is `karta`. `ir ye ak paspi salsa` denies the advice to go and does not advise you to stay. To advise against something, put the denial inside: `ir paspa on ye ak salsa`. For a guess, as in "it should rain", use `kalsa`, likely.

**Enough and too much.** `tarpa` meets a lower limit and `maponnama` goes beyond an upper one. They are separate, because a bath can be more than warm enough without being too hot.

**Topic.** `h-` stands for the first noun or name already spoken in the sentence. Pronouns do not set the topic. If there is none, it keeps the topic of the sentence before. Inside a relative clause it stands for the noun described, and the outer topic is out of reach there. Word order therefore steers reference as well as emphasis.

**Sources.** The opening source covers the whole sentence except inside clauses that name their own. Joining sources with `ax` claims both. `ar` declines to give one, and everyone can hear that it does.

**Answers.** After a question, `ha` stands for what was asked. `or ha` yes, `or ak ha` no, `ak or ha` I can't tell by looking, `uk or ha` I haven't seen yet.

## Short replies

A reply may leave out its `-a` word. It keeps its opener, has at least one piece (a noun phrase, a setting, or a clause with `an en on un`) and stands alone between pauses.

**Read it in full.** Take the sentence it answers, and work in the main clause only.

1. A noun phrase, with any nouns joined to it, takes the place of the one with the same ending.
2. A clause takes the place of the one with the same opening word.
3. A setting fills an `xi` setting. Otherwise a time takes the place of a time, a place of a place and a manner of a manner.
4. A piece with nothing to replace goes in front.
5. Everything else stays where it was, denials included.

If two pieces could go in the same place, say the whole sentence.

| After | The reply | Reads in full |
| --- | --- | --- |
| `or parne marko parta` | `os xo` what? | `os parne xo parta` |
| `or parne marko parta` | `or marke parno` no, the bird saw the child | `or marke parno parta` |
| `or parne ak marko parta` | `os xo` what? | `os parne ak xo parta` what didn't the child see? |
| `or parne ak salsa` | `or en mafa` because it's raining | `or en mafa ux parne ak salsa` |
| `or parne marko parta` | `or ak marko` not a bird | `or ak parne marko parta` |
| `ar al parne ol karyo nara` | `ar ak ol karyo` not one book for all | `ar ak al parne ol karyo nara` |

**A denial** goes straight after the opener and covers the whole sentence. `or ak marko` does not say that the child saw something else. Before the opener, a denial denies the knowing, as always: `ak or marko`, from looking I can't say whether it was a bird.

**Which sentence it answers.** The last one with an `-a` word of its own, whoever said it, with the changes made by replies since. `ha` counts as a reply. What a reply refuses goes back to what stood before, so in `or ak marko. or rakwo.` the flower was seen. `or ak ha`, no, and `ak or ha`, I can't tell, take back all that the last question brought in, because a question nobody has said yes to settles nothing. Two denials make a yes: `or ak uk ha`, already. To reach an older sentence, or a clause inside one, repeat the words you need: `os on xe mana?` that who stays?

**When nothing has been said yet**, only `um` and `om` can start this way: `um fasko`, water, please. `om sanko`, oh, for a bed. Once somebody has spoken, a sentence without an `-a` word is a reply.

**The rest follows from the full sentence.** The opener covers all of it, so `or rafe` claims that you saw the whole event, and not only that you saw the friend. Borrowed pronouns keep the people they meant. A choice that `al` leaves open still has to be settled: the answer to `ar xe karyo nara?`, who learns a book, can't be just "every child". It is `ar al parne ol karyo`, one book for all, or `ar al parne il karyo`, and theirs may differ.

## Everyday constructions

| To say | Use | Example |
| --- | --- | --- |
| can, want to, try to, about one's own act | the word in `-i` before the predicate | `or parne kati pakwa` the child can sleep |
| begin, continue, do again, do mistakenly | `mali`, `sarmi`, `pansi`, `kalti` before the predicate | `or parne mali pakwa` the child falls asleep |
| almost, pretend to | `kaski`, `larpi` before the predicate | `or marko kaski pafa` the bird almost fell |
| can be done | `kati` before the predicate, with nobody named as doing it | `ar kaso kati fanka` the food can be eaten |
| the opposite | an `-on-` compound with `tarsa` | `lankontarsa` short |
| put back as it was | `farna` with the earlier state in `-u` | `um ye taha on ul karyo malki masku farna` please return this text to its earlier form |
| want or know that something is so | `on` clause | `ir we naha on ye mana` I want you to stay |
| before, now, after | a setting or a quality | `ir we malki parta` I saw |
| in, on, under | an `-on-` compound with a place word, in `-i` | `or marko narponfarki pakwa` the bird sleeps above the house |
| more than | the verb `nama` | `or ye wo mawi nama` you are bigger than me |
| possession | a pronoun quality or `ralya` | `wi karyo`, my book |
| counting | digits in `-i` | `or rarsi marko pafa` two birds fell |
| put | `taha` with an `on` clause that ends in the place | `um ye taha on ul karyo narpontaspa` please put this book in the house |
| should | `paspi` before the predicate | `ir ye paspi pakwa` you should sleep |
| should not | `paspa`, be advisable, with an `on` clause that holds the denial | `ur paspa on ye ak salsa` you shouldn't go |
| let, allow | `rasa` with an `on` clause that names the person | `ar fampe rasa on parne nalta` the parent lets the child play |
| enough | `tarpa`, or `tarpi` before the word it measures | `ar we tarpi kaso ralya` I have enough food |
| big enough to | `tarpi` before the quality, and an `un` clause | `ar ul maxo tarpi mawa un we ho sata` this boat is big enough for us to use |
| too, too much | `maponnami`, beyond the limit | `or fasko maponnami karma` the water is too hot |
| sit down, stand up | `mali` before `larsa` or `sampa` | `or parne mali larsa` the child sat down |
| only | `larni` before what it picks out | `or larni parne ul marko parta` only the child saw this bird |
| only if | two denials | `ar an ye ak fara ux we ak fara` if you don't come, I don't come |
| thank you | `samenkapa` for a gift, `kapa` for anything else | `ir we yu kapa` I feel joy toward you |
| like, enjoy | `lati lawa`, love slightly | `ir we ul karyo lati lawa` I like this book |
| with somebody | join the two people with `ax` and add `raxi`, jointly | `um ye ax yi nantanfampe raxi fara` please come with your father |
| how long | `xi tamponmansi ux`, for what length of time | `as ye xi tamponmansi ux mana` how long did you stay? |
| how many, how much | `xi mansi`, what amount, before the noun | `as ye xi mansi marko parta` how many birds did you see? |
| when one thing happened, another did | two sentences, and `ul tampi ux`, at that time, in the second | `or parne fara. or ul tampi ux we mana` the child came, and at that time I stayed |
| wash | `faski`, with water, before `nafontaha`, make clean | `um ye yi ranko faski nafontaha` please wash your hands |
| cause to | `taha` with an `on` clause | `or fante taha on panto parya` the wind makes the door open |

## Known limits

- Names do not split out of unspaced text.
- A listener who merges *r* with *l*, *m* with *n* and *s* with *sh*, all three at once, can mistake one legal sentence for another. The simulation swapped the last consonants of small words only, and skipped sentences with more than eight of them. There it happened in 54 of 1,903 correct sentences when each sentence was heard separately, and in 110 when they ran together. Before short replies the figures were 42 and 98. Of 2,277 random short replies, 78 could be heard as something else.
- Forgetting the `-a` word used to be an error. Now it makes a short reply, and the checker can only point that out.
- The checker can't tell a time from a place. Once a reply brings a new setting, it lets no `ox` rely on an earlier setting with `al`, and the speaker has to say the whole sentence.
- `falsa`, full, and `falta`, lack, are nearly opposites and one consonant apart. Avoid pairs such as `faskonfalsa` and `faskonfalta`.
- Nulsa can't yet say *no more than*, or compare amounts, as in "more time than Tom". For amounts we tried a recipe on four readers, and none of them understood it. See [which roots earn their place](roots.md#what-nulsa-cannot-say).
- `e` covers both natural origin and official act. Neon objects to this, and the objection stands.
- `ox` tells dimensions apart by the exact word. Two `al` nouns with the same word and the same ending cannot be distinguished without a compound.

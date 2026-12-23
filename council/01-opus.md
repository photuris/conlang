# Round 1, blind proposal: Claude Opus 5.6

Written before reading the other proposals. All words here are placeholders.

## 1. The big idea

There are five vowels and each has one meaning, used everywhere: in the middle of a word it says which aspect of a thing you mean, at the end it says what part the thing plays in the sentence, and between two roots it says how they relate. Learn one table of five and you have the noun classes, the cases, the compound system, the question words, the conjunctions and the evidentials.

| Vowel | Core sense | English hook | Aspect of a thing (lens) | Part in the sentence (role) | How I know (source) |
| --- | --- | --- | --- | --- | --- |
| a | the whole | **a**ll | taken all together, the prototype | the predicate itself | not disclosed |
| e | out of | **e**merge | by origin | doer, cause | told by someone |
| i | like | **i**mage | by form, how it appears | quality, manner, setting | perceived |
| o | of | **o**f | by substance, what it is made of | the thing affected | from within: felt, remembered |
| u | toward | **u**se | by function, what it is for | recipient, goal | reasoned to |

The lens column is Aristotle's four causes plus a default. Pustejovsky's qualia structure uses nearly the same four for word meaning, so the carving has a history. That it helps thinking is my speculation.

**Dropped: a Toki Pona successor** with about 120 roots. It moves the work from the dictionary to the listener, so it is small but not efficient. **Dropped: a speakable Lojban.** Eliminating syntactic ambiguity is worthwhile and cheap, but Lojban spends its effort on a kind of ambiguity people rarely suffer from. Most real misunderstandings are about which sense of a word is in play and how the speaker knows. Grammar should spend its budget there.

## 2. Ranking

1. The probe. Without it there is no reason to exist.
2. Elegance.
3. Regularity.
4. Logical system.
5. Beauty.
6. Compression.

Compression goes last because speech seems to have a ceiling. Coupé and colleagues (2019) measured 17 languages at roughly 39 bits per second, with denser languages spoken more slowly (established for that sample). The gain is in choosing what a speaker must say, not in squeezing syllables.

## 3. Sound and word shape

Consonants: p t k m n s l r f h v y. No voicing contrast in the stops. Vowels: a e i o u, the most common inventory size and shape (established).

- **Content root:** C V C (C) V, for example `tara`, `kelmo`. The consonants carry identity. The first vowel is the lens. The last vowel is the role.
- **Particle:** V C, for example `an`, `ir`.
- **Compound:** roots joined directly, C V C (C) V + C V C (C) V.

A root starts with a consonant and ends in a vowel, and a particle does the reverse, so a stream of sound splits one way with no pauses or stress needed. Stress falls on the second-to-last vowel, which is the lens vowel of the head.

**Noise.** Identity sits in consonants and nuance in vowels, so a misheard lens costs little: "table" becomes "table by function". Adults rely more on consonants than vowels to identify words (Nespor, Peña and Mehler 2003; well supported, with some language-specific exceptions). No two roots may differ only by l/r. Words in one semantic field are generated to sound unlike each other, which is the reverse of Wilkins.

Agent `e` and patient `o` are as far apart as two mid vowels can be. That is the swap that would hurt most.

## 4. Grammar

Every root is a predicate. A clause is exactly one word in `-a` plus any number of role words in any order, opened by a source particle.

```text
clause   = source, { phrase }, predicate, { phrase }
phrase   = { quality }, head        head ends in -e -o -u
quality  = word in -i, attaches to the next word not in -i
predicate= { quality }, word in -a
```

- **Word order** is free and expressive. First is topic, last is focus.
- **Pronouns** are a consonant plus a role vowel: `ne` I, `no` me, `nu` to me, `ni` my. Second person `v-`, third `h-`. These three consonants never begin a root, so segmentation holds.
- **Settings.** There are no prepositions. "In the house" is a compound, house-inside, in `-i`.
- **Subordination** uses an opener whose vowel is the clause's role: `en` because, `on` that, `un` so that, `in` which. A closer ends it.
- **Scope** follows order. A negator or quantifier covers everything after it in its clause.
- **Questions** use a question stem plus a role vowel: `se` who, `so` what, `su` for what, `si` how, `sa` does what.

## 5. Word building

The linking vowel states the relation: olive-`e`-oil is oil from olives, baby-`u`-oil is oil for babies, light-`i`-weight is light-like. English noun compounds leave this to world knowledge. Here the same five vowels state it at no added length.

## 6. The probe

**Source is compulsory.** You may decline to say how you know something, but you cannot hide that you are declining, because `ar` says so. Languages with grammatical evidentials exist (Tariana, Quechua, Turkish). Whether they change memory or reasoning is contested. For people talking to machines the use is plain: perceived, told, remembered, reasoned and undisclosed are the five things you want to know about an AI's claim.

**Lens is available on every noun.** Is a taco a sandwich? By function yes, by origin no, by form arguably. The question stops being a dispute and becomes four answers. A decommissioned church is a church by origin. A rock at a picnic is a table by function.

**Test.** Ask several models borderline membership questions with one yes/no answer, then with one answer per lens. If the lenses carve at real joints, agreement between models should rise by more than chance on the lens version.

## 7. Carving a field

**Colour.** Rotate the wheel half a step from English. Give plain words to teal, chartreuse, vermilion, violet-blue and magenta, so that English focal colours fall on the boundaries. This works against the known pull toward universal focal colours (Regier, Kay and Khetarpal 2007), which is why it is a good probe: any learned category effect at the new boundaries cannot come from English.

**Metaphor** needs no extra machinery. "Time is money-by-function" is a metaphor that says which part of the comparison is being claimed. A metaphor is a category claim that admits which part of it is true.

## 8. Examples

Placeholder roots: m-r see, t-l person, k-lm tree, s-r bird, l-n know, f-t eat, p-s fear, v excluded. Predicate forms end in `-a`.

| Text | Gloss | Meaning |
| --- | --- | --- |
| ir ne saro mara | perceived I bird-PAT see | I see a bird. |
| er tale saro fata | told person-AG bird-PAT eat | They say someone ate a bird. |
| ur kelma ho | reasoned tree-by-origin it-PAT | It must have come from a tree. |
| ir kulma ho | perceived tree-by-function it-PAT | I can see it serves as a tree. |
| or ne ho pasa | within I it-PAT fear | I feel afraid of it. |
| ar tale lana on er saro fata | undisclosed person-AG know that told bird-PAT eat | Someone knows a bird was reportedly eaten. |
| er AL tale NOT lana on ur saro pasa | told all person-AG not know that reasoned bird-PAT fear | Reportedly, for every person, it is not so that they know birds are afraid. |
| ir saro kalma, or talo sara | perceived bird-PAT tree, within person-PAT bird | I see the bird is a tree; I feel the person is a bird. |

## 9. Strongest objection to my own design

One table doing six jobs may be elegance for the designer and mud for the user. "Out of" covers origin, agent, cause and hearsay only if you squint. If learners do as well with five unrelated vowel meanings per slot, the unity is decoration. We should test that directly: same grammar, one arm with the shared table, one with the vowels shuffled per slot.

The second objection is that grammar resting on five vowel contrasts is fragile for people whose first language has three.

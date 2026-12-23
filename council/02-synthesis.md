# Round 2: merged design, open for attack

Written by the chair after reading all three proposals. Root words are placeholders. Everything here can still change.

## What came from whom

| Idea | Source |
| --- | --- |
| Say how you know, compulsory on every main sentence | Opus and Neon, independently |
| A vowel inside the root that picks the respect in which something counts | Opus and Neon, independently |
| Role marking with free word order, words that split without a dictionary | All three |
| Say whether a choice is fixed or may vary, and by what | Astra |
| "Return" split by what stays the same (now covered by the lens on the thing returned to) | Astra |
| Abstaining as a first-class move | Neon |
| One vowel table shared by the whole language | Opus |

The two-way overlap is weaker evidence than it looks. We had the same brief and overlapping training data.

## Thesis

English lets a speaker hide four things without anyone noticing: how they know, in what respect something counts, what is allowed to change, and what kind of "not" they mean. This language makes each of them one vowel.

## Sounds

`p t k m n s x f h l r w y` and `a e i o u`. `x` is the *sh* in *ship*. Voicing never matters, so *b d g v z* are acceptable ways to say *p t k f s*. `w` may be said as *v*.

## The table

| | Core sense | Lens: X counts as K… | Role in the sentence | Link in a compound K-V-Y |
| --- | --- | --- | --- | --- |
| **a** | the whole | in every respect | the predicate | a Y that is also a K |
| **e** | out of | by origin: birth, making or decree | doer, holder, cause | a Y from K |
| **i** | like | by form, how it looks or behaves | quality, manner, setting | a Y like K |
| **o** | of | by substance, what it is inside | the one affected or described | a Y made of K |
| **u** | toward | by function, the job it does | recipient, goal | a Y for K |

## Word shapes

| Shape | What it is |
| --- | --- |
| C V C (C) V | Root word. Consonants are the concept, first vowel the lens, last vowel the role. Starts with `p t k m n s l r f`. Middle is one consonant or one of `mp nt nk ns lp lt lk lm ls rp rt rk rm rn rs sp st sk`. |
| V C | Particle. |
| C V | Pronoun. `w` speaker, `y` addressee, `h` the topic, `x` question. The vowel is the role. No number: `we` is I or we. |
| root + n + root | Compound. The vowel before the `n` is the link: `talunkuno`, book for children. |

A stream of letters splits one way without spaces. `n` before a consonant after a complete root can only be a compound seam. Stress is always second to last.

**Home lens.** Making `a` the default would put the same vowel under every stress and sound dreary. Instead each root has a home vowel that says how we normally judge membership: tools and roles live in `u`, stuff and natural kinds in `o`, looks and qualities in `i`, kin and products in `e`, events and people in `a`. It works like grammatical gender, except that it means something and you can change it. Shifting to `a` is the strong claim, "in every respect".

## The particle table

| | -r claim | -s ask | -m not a claim | -l pick | -n clause | -x link | -k denial |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **a** | undisclosed | any source | I hereby declare | every | if, given | and | not |
| **e** | told | what have you heard | it is required | a certain one, fixed | because | or | no longer |
| **i** | perceived | what do you see | imagine, suppose | this, that | which | namely | only seemingly |
| **o** | from within: felt, remembered | what is it like for you | I wish | some of, an amount | that… | closes a clause | not in the least |
| **u** | reasoned to | what do you reckon | please, let's | one that may vary | so that | per, depending on | not yet |

Openers (`r s m`) stand only at the start of a sentence. `l n x` stand only inside. The pairs a listener would confuse (r/l, m/n, s/x) therefore never compete for one position. Denial has the only stop consonant.

## Grammar

```text
text       = sentence+
sentence   = [denial] opener clause
opener     = VC in -r -s -m, joined with "ax" when sources mix (ir ax er = seen and told)
clause     = item+                         exactly one predicate group
item       = denial | phrase | predicate | setting | subclause
phrase     = simple (link simple)*         same role, same link throughout (ax or ex)
simple     = [pick] quality* head [per] [relative] [namely]
           | pronoun [Name]
head       = root word in -e -o -u
quality    = word in -i, attaches to the next word that is not in -i
predicate  = quality* word in -a (link quality* word in -a)*
setting    = quality+ "ox"                 a free-standing "at night," "on Mars,"
per        = "ux" word in -i ("ax" word in -i)*
relative   = "in" clause "ox"              inside it, h- means the head noun
subclause  = ("an"|"en"|"on"|"un") clause "ox"
```

`ox` may be dropped at the end of a sentence.

- **Roles.** One participant: `-e` if it does something, `-o` if it is described or undergoes something. Two: the doer or the mind is `-e`, the target is `-o`.
- **Topic.** `h-` always means the topic, which is the first participant of the sentence, or the previous sentence's if this one opens with `h-`. Word order therefore controls reference as well as emphasis.
- **Scope.** A denial covers everything after it in its clause. Within one stretch, `el` is chosen before every `al`, and `ul` after.
- **Dependence.** If a clause contains `al`, every other noun phrase must carry a pick, a pronoun or a name. So `every child reads a book` cannot be said without choosing `el` (one book, the same for all) or `ul` (may differ by child). With several `al`, `ux` names what it varies by. `ul` permits variation and does not require it.
- **Denial before the opener** denies the knowing. `ak ir P`: from looking, I can't say whether P. `ir ak P`: I see that not P. Absence of evidence and evidence of absence differ by word order alone.
- **Still and already** are `ak ek` and `ak uk`, not-no-longer and not-not-yet. This follows Löbner's analysis of phase adverbs.
- **Names** do not inflect. A pronoun carries the role: `he Astra`, `ye Neon` (you, Neon), `we Opus` (I, Opus). Names are the one thing that needs a pause or a capital.
- **Tense, comparison, prepositions** are ordinary words: settings in `-i`, a verb "surpass", compounds such as house-inside.

## Colour

Five hue words, rotated half a step from English, so the English focal colours fall on the seams. The word for *sea* is centred on teal. Blue is where sea meets dusk, green is where leaf meets sea, red is where rose meets ember. "Where does blue end and green begin?" has an answer here: in the middle of a colour.

## Metaphor

No separate machinery. "Time is money-by-function" says which part of the comparison is claimed. "The moon perches bird-ly" uses the ordinary quality ending. A metaphor is a category claim that admits which part of it is true.

## Doubts the chair wants attacked

1. Some cells may be forced. `ox`, `ix`, `om` and `ik` look weakest. Which would a newcomer never guess?
2. Does the shared table help a learner or only please the designer?
3. Is `e` honest when it covers both birth and decree? A tomato is a fruit by botany and a vegetable by a US court ruling.
4. English speakers reduce unstressed final vowels, and this grammar lives in them.
5. Does the home lens make learning easier (a hint) or harder (one more thing to memorise)?
6. Is anything in the grammar actually ambiguous? Show a string with two parses.

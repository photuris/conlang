# Draft 2, round 1: word-building

The user asked whether Nulsa has affixes like Esperanto's *-et*, *mal-*, *ek-*. The answer was that every root is one, because a compound states how its parts relate. They liked that and asked for two things: at most four new roots, and an explanation of word-building on the website. They do not want the language changed much. No grammar changes unless something is broken.

## The four roots proposed to the user

| Idea | Esperanto | Why |
| --- | --- | --- |
| opposite | *mal-* | `ak nana` is "not beautiful", which is not "ugly". The lexicon has no word for short, weak, ugly, false, few or hate. |
| again | *re-* | Nothing says it now. |
| leader | *-estr* | Doubtful: `kufa`, a head by function, or `taltonkafa`, the head of a group, may already say it. |
| worthy of | *-ind* | Nothing says it now. It may also give us *dignity*, which `docs/texts.md` says we lack. |

## Questions

1. **Undo and opposite.** Closing and opening is a reversal. Big and small are ends of a scale. One root or two? If one, how does a listener know which is meant? If two, which of the four gives way?
2. **Does each root earn its place?** If existing roots already say one of these clearly, name the compound and drop the root. You may propose one replacement if it is useful as a builder and cannot be built.
3. **Sounds.** For each root you keep, nominate a shape from the list below with a hook, a real word in some language whose consonants suggest it. Say how sure you are of the hook. No new root may sound like another new root, or like a word in its own field. Prefer few sound-alikes and nothing rude in a major language.
4. **Opposites.** Which of short, weak, ugly, false, few, hate and light (weight) can honestly be built with "opposite"? Which would mislead?
5. **The kit.** Attack these. Is each meaning what the grammar gives? Is a better builder available?

| Esperanto | Builder | Example |
| --- | --- | --- |
| -il | `taka` tool | `ralsuntaka` knife |
| -ej | `paxa` place | `pakwunpaxa` sleeping place |
| -uj | `ransa` vessel | `kasunransa` lunchbox |
| -ist | `narya` person | `salkunnarya` merchant |
| -ar | `talta` group | `markontalta` flock |
| -id | `parna` child | `markenparna` chick |
| mis- | `kalta` mistake | `kaltanmasa` misspeak |
| sen- | `tapa` empty | `faskontapa` dry, without water |
| ek- | `mali` before the verb | `mali pakwa` fall asleep |
| -ebl | `kati` before the verb, no doer named | `kaso kati fanka` edible food |
| -et | `lata` small, `lati` slightly, `lawi` dear | `latanmarka` little bird, `lati karma` warm, `lawi marko` dear bird |

6. **Four more.** Offer four compounds of your own that show the method at its best.

Shapes with one of these consonant pairs are excluded as rude somewhere: see `AVOID` in `src/conlang/vocabulary.py`. `fapa` is also out.

## Free shapes

Sound-alikes differ by one confusable consonant (*p t k*, *m n*, *l r*, *s f h x*, *w y*).

| Shape | Sound-alikes already in the lexicon |
| --- | --- |
| `pama` | pana bread (made), kama divide (deed), tama hope (feeling) |
| `pansa` | tansa dance (deed) |
| `palpa` | palka body (body), parta see (mind), parpa test (abstract) |
| `palta` | talta group (people), palka body (body), parta see (mind), kalta mistake (speech), parpa test (abstract) |
| `palsa` | talsa sea-hue (sight), kalsa likely (abstract) |
| `parka` | palka body (body), tarka dark (sight), parta see (mind), parpa test (abstract) |
| `parsa` | karsa grow (life) |
| `paspa` | paska fish (living), taspa inside (space), pasta different (quality) |
| `tafa` | kafa head (body), taxa same (quality), pafa fall (motion), taha cause to be (change), tasa problem (abstract) |
| `tanka` | tampa time (time), tanta fast (quality), kanka think (mind), panka shame (feeling) |
| `talpa` | talta group (people), tarka dark (sight) |
| `talka` | talta group (people), palka body (body), tarka dark (sight), kalka take (deed) |
| `talma` | palma hold (deed), tarma fear (feeling), kalma three (number) |
| `talya` | kalya star (nature), palya whole (quality) |
| `tarpa` | talta group (people), tarka dark (sight), parpa test (abstract) |
| `tarta` | talta group (people), tarka dark (sight), parta see (mind), karta duty (society) |
| `tarna` | parna child (people), tarma fear (feeling) |
| `tarsa` | talsa sea-hue (sight), karsa grow (life) |
| `tarya` | karya book (made), parya open (deed) |
| `tasta` | taspa inside (space), pasta different (quality), taska help (deed), kasta change (change) |
| `kaha` | kafa head (body), paha sea (nature), kasa food (made), taha cause to be (change), kaxa story (speech) |
| `kansa` | tansa dance (deed) |
| `kalpa` | kalka take (deed), kalta mistake (speech), karta duty (society) |
| `karpa` | kalka take (deed), kalta mistake (speech), karta duty (society), parpa test (abstract) |
| `karka` | tarka dark (sight), kalka take (deed), kalta mistake (speech), karta duty (society) |
| `karna` | parna child (people), karma hot (quality), kalma three (number) |
| `kaspa` | taspa inside (space), kasta change (change) |
| `kaska` | paska fish (living), taska help (deed), kasta change (change) |
| `mama` | mana stay (motion), nama surpass (abstract) |
| `manka` | nanka now (time), manta make (deed), mampa dream (mind) |
| `malpa` | marka bird (living), malka before (time) |
| `malta` | marka bird (living), malka before (time), nalta play (deed) |
| `malsa` | marsa true (quality), nalsa language (speech) |
| `malya` | marya sharp (quality), nalya zero (number) |
| `marpa` | marka bird (living), narpa house (made), malka before (time) |
| `marma` | narma soft (quality), marna grief (feeling), malma world (abstract) |
| `maspa` | naspa money (made), masta remember (mind), maska pattern (abstract) |
| `nafa` | mafa rain (nature), naha want (mind) |
| `nawa` | mawa big (quality), naya new (quality) |
| `naxa` | maxa boat (made), naha want (mind) |
| `nampa` | nanka now (time), mampa dream (mind) |
| `nanta` | nanka now (time), manta make (deed) |
| `nalpa` | narta sky (nature), narpa house (made), nalta play (deed) |
| `nalka` | narta sky (nature), narpa house (made), malka before (time), nalta play (deed) |
| `nalma` | narna far (space), narma soft (quality), malma world (abstract) |
| `narka` | marka bird (living), narta sky (nature), narpa house (made), nalta play (deed) |
| `nasta` | naspa money (made), masta remember (mind) |
| `naska` | naspa money (made), maska pattern (abstract) |
| `sasa` | fasa year (time), safa fight (deed), saxa six (number) |
| `saha` | safa fight (deed), saxa six (number) |
| `sampa` | fampa parent (people), sanka bed (made), santa doubt (mind) |
| `sarpa` | salta sweet (quality), salpa hide (deed), farpa word (speech), salka trade (society) |
| `sarta` | salta sweet (quality), salpa hide (deed), salka trade (society) |
| `sarka` | farka above (space), salta sweet (quality), salpa hide (deed), salka trade (society) |
| `sarna` | salma eye (body), farna return (motion), sarma continue (change) |
| `sasta` | fasta cloth (made), saspa seven (number) |
| `saska` | faska water (nature), saspa seven (number) |
| `lafa` | rafa friend (people), laha near (space), lasa slow (quality), laxa kind (abstract) |
| `lanta` | lanka long (quality), ranta longing (feeling), lampa goal (abstract) |
| `lalpa` | ralpa cold (quality), larta nine (number) |
| `lalta` | larta nine (number) |
| `lalka` | larta nine (number) |
| `lalma` | ralma hard (quality), larma rose (sight) |
| `lalya` | larya moment (time), ralya belong (abstract) |
| `larpa` | larta nine (number) |
| `larka` | rarka thing (abstract), larta nine (number) |
| `larna` | larma rose (sight), rarna forget (mind) |
| `larsa` | lalsa mouth (body), rarsa two (number) |
| `laska` | raska heavy (quality), lasta lose (deed), laspa count (mind) |
| `rasa` | rafa friend (people), lasa slow (quality), raxa join (deed), raha peace (society) |
| `rala` | rara below (space), lala song (speech) |
| `rampa` | ranka hand (body), ranta longing (feeling), lampa goal (abstract) |
| `ralta` | ralpa cold (quality), rarka thing (abstract) |
| `ralka` | ralpa cold (quality), rarka thing (abstract) |
| `rarpa` | ralpa cold (quality), rarka thing (abstract) |
| `rarta` | ralpa cold (quality), rarka thing (abstract), larta nine (number) |
| `rarma` | ralma hard (quality), larma rose (sight), rarna forget (mind) |
| `rarya` | larya moment (time), ralya belong (abstract) |
| `faha` | fasa year (time), faxa wonder (feeling), fafa way (abstract) |
| `falpa` | farka above (space), salpa hide (deed), farpa word (speech) |
| `falta` | farka above (space), salta sweet (quality), farpa word (speech) |
| `falka` | farka above (space), farpa word (speech), salka trade (society) |
| `falma` | salma eye (body), farna return (motion), farma give (deed) |
| `faspa` | faska water (nature), fasta cloth (made), saspa seven (number) |

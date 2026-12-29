# A writing system for Nulsa: brief

Three designers: Claude Opus 5.6 (chair), GPT 6.3 Astra and Gemini 4 Neon. Round 1 is blind. Argue for what you believe. A polite council produces a boring script.

## The request, in the owner's words

> This conlang needs an orthography / writing system. I'd like something that's practical and human-usable, but also looks really really cool (that's entirely subjective, of course). Writable, typable, legible, usable. Please use the same council of models to come up with a novel design. Make it cool, "optimal" (whatever that means), aligned with the "vibe" of the conlang, and be really creative. I'm fond of Hangul, but we don't have to follow that type of design at all. I don't want to influence y'all's decisions in this space too much, but you know where I'm coming from at least. I can't wait to see what y'all come up with!

## What has to be written

Read `docs/primer.md`, `docs/grammar.md` (Sounds, Word shapes, The vowels, Particles), `docs/design.md` and `docs/texts.md` before you draw. The facts that matter most:

- **13 consonants** `p t k m n f s x h l r w y` (`x` is *sh*) and **5 vowels** `a e i o u`.
- **Four word shapes that never overlap.** Root `C V M V` (`marko`). Compound: roots joined by a vowel and `n` (`parnunkaryo`). Particle `V C` with C one of `r s m l n x k` (`or`). Pronoun `w y h x` + V (`we`). Names can be anything and take a capital.
- C is one of `p t k m n s l r f`. M is any single consonant or one of 22 clusters `mp nt nk ns ny lp lt lk lm ls ly rp rt rk rm rn rs ry sp st sk kw`.
- **Consonants hold the concept, vowels shift it.** The first vowel of a root says in what respect, the last says what part it plays in the sentence, and the one before `n` says how two roots join. One table of meanings serves all three: `a` the whole, `e` out of, `i` like, `o` of, `u` toward. `a` is unmarked in the first slot and is the predicate in the last.
- Some listeners merge *r/l*, *m/n* and *s/x*. A script could help with that, or make it worse.

The feel of the language: open syllables, liquids and nasals, night, moon, river, dusk, and exactness about how you know a thing. See "Night river" and "Ranko" in `docs/texts.md`.

## Must

1. **Exact.** Text in the script and text in Latin letters convert both ways with nothing lost, by rule, with no dictionary. Two readings of one drawing is a failure.
2. **Writable.** One ordinary pen, no shading, no colour, no change of thickness needed. Say the strokes, their order and the pen lifts. A tired person writing fast must still be readable: show what your letters turn into and that no two turn into each other.
3. **Typable today.** Plain `or marko we parta.` typed on any keyboard, shown in the script by an ordinary OpenType font. So copying, searching and screen readers still get Latin letters. No custom keyboard, no private code points. Say what shaping the font needs. Whatever `calt`, `liga` and mark positioning can do in HarfBuzz is allowed.
4. **Legible** at the size of body text on a phone (about 16 to 20 px), and across a room on a sign.
5. **Learnable** in about an hour. Say what the learner must memorise, as a number.
6. **Complete.** Names of any origin (`Zhuangzi`, `Boudica`, `Quito`), sentence ends `. ? !`, commas, and plain digits or a reason to leave digits alone.
7. **New.** If a stranger's first words are "that's Hangul", "that's Devanagari", "that's Tengwar", "runes", "Gallifreyan" or "circuit board", start again. Name the closest real or invented scripts and say what is different.
8. **Beautiful in bulk.** One glyph can always look good. A paragraph is the test: rhythm, texture and evenness of grey.

The site already draws round "seals" for words (`site/src/js/seal.mjs`). They are decoration. You owe them nothing.

## Worth arguing about

What should the eye be told first: the sound, the root, the part a word plays, how the speaker knows? Should related sounds look related, as in Hangul, or should sounds the ear confuses be the ones that look most different? What does this language have that no other script has had to write, and what could a script do with that?

## What to hand in

All in `council/script/`. Write nothing else in the repository.

1. **`02-<you>.md`**, at most 900 words. The idea in one sentence, the full table of signs, how a word is put together, strokes, shaping, what the learner memorises, what is weakest about it, and a name for the script in Nulsa.
2. **`02-<you>.py`**, Python standard library only. It exposes `draw(text: str) -> str`, returning a complete SVG of one line of text, black on white, letters about 100 units tall overall, `viewBox` set, no `<text>` elements and no fonts. Running `python 02-<you>.py "or marko we parta." out.svg` writes it. It must cope with everything in the test lines.
3. **`02-<you>.png`**, your own specimen sheet, 1600 px wide, however you like to show it off. Include the sign table and at least one paragraph at small size.

Test lines, which the chair will draw with each program at large and small size:

```text
or marko we parta.
ir wi ranko palma ye.
ar al parne il karyo sanya.
or rati ux nali palo we parta. or kawontaspi ux ho pila.
kanka kenka kinka konka kunka
parnunkaryunnarpa rakwinmarka talontaya
pala para mana nama masa maxa sasa saxa
or ha. ak ur ha! os xo?
or wo Zhuangzi. or wo Boudica, or wo Quito.
```

**Look at your own drawings.** Render to PNG (`rsvg-convert` is installed), open the image, and redraw. Do this at least four times. The first version will look like clip art. Judge it at 16 px as well as at poster size. A clever idea that looks awkward loses to a simple one that looks inevitable.

Do not read other members' `02-*` files. Finish with a reply of at most 100 words.

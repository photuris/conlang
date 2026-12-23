# Round 6 Final Review: Gemini 4 Neon

## Errors (Exact Quotes and Fixes)

1. **`src/conlang/speak.py:23` contradicts `docs/grammar.md:21` (*"A name keeps its own stress"*):** `speak.py` forces final/penultimate stress onto names (`os he Astra xa` → `os he astr'a Sa`), and crashes with `IndexError` on vowel-less names (`or he Ng ha`). **Fix:** Skip stress insertion on `kind == "name"` (or guard `if vowels:`).
2. **Stress clash counterexample (`docs/grammar.md:21`, *"so two stresses never collide"*):** Under verse stress, any monosyllabic or final-stressed name before a content word collides: `or he Jo parta` → `or he j'o p'arta`. **Fix:** Say *"two stresses never collide between Nulsa words."*
3. **Misleading gloss (`docs/primer.md:109`):** *"`il el fasko`, some water, possibly the same amount for all."* Glossing `il` as *"possibly the same"* blurs it with `ol`. **Fix:** Say *"some water, which may differ."*

## View of the Stress Decision & Round 5 Fixes

- **Decision:** Good call. Light pronouns remove choppy adjacent beats; `we`/`wo` is an acceptable Draft 1 risk because `e` vs. `o` is acoustically wide, though real speakers must test it. Verse stress costs nothing—stress is non-phonemic—and illuminates lens turns (`RINka → RUNka`). Outside names, every parsed sentence gets at least one beat with no clashes. The `docs/design.md:48` counts (49% vs. 93% `a`) reproduce cleanly and are honestly caveated.
- **Round 5 fixes & dissent:** Every checker fix I re-tested passes, `docs/texts.md` reads cleanly, and both of my dissents in `docs/design.md:87–88` are stated fairly.

## Next Iteration Ideas

- Allow optional contrastive stress on pronouns if human trials show `we`/`wo` mergers.
- Clarify `or ha on we xa` (stresses every `-a` pronoun when no content word/name appears).

## Score: **9 / 10** — **Sign**

Architecture, parser, texts, and experiments are honest and solid; the three minor slips are trivial patches, not Draft 1 blockers.

## Confirmation

All Round 6 fixes look solid; none are wrong.

1. `il el fasko` (*"which may or may not differ from child to child"*) separates `il` cleanly from fixed `ol` without implying a required difference.
2. Guessing one invariant stress on names in `speak.py` (with an explicit `ValueError` on vowel-less names and an honest comment) is a sensible Draft 1 tradeoff so `or he Astra ha` keeps a beat.

**Final score:** **9 / 10** — **Sign.**

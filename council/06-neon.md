# Round 5 Final Review: Gemini 4 Neon

## Errors (Exact Quotes and Fixes)

### 1. Grammar vs. parser disagreements
- **Mixed `quality` links (`docs/grammar.md:99`, `grammar.py:97-101`):** `or mawi ax rawi ex sarsi marko parta.` passes, silently right-associating mixed `ax`/`ex`. **Fix:** Use `self.linked("quality", ...)` and update `grammar.md` to `unit { "ax" unit } | unit { "ex" unit }`.
- **`per` mismatch (`docs/grammar.md:101` vs. `grammar.py:128`):** Grammar says `per = "ox" ( WORD | pronoun )`, yet `ar al wi marko il karyo ox wi nara.` and `ox nara` fail (`0 parses`) because `grammar.py` accepts only `WORD-e/i/o/u` and `pronoun-e/o/u`. **Fix:** Match `grammar.md` to `grammar.py` (or allow `pronoun-i`).
- **`al`-checker bugs (`grammar.py:260, 326, 338`):** (a) `ar al parne mawi ax wi karyo nara.` fails because `picked()` does not recurse into linked qualities; (b) `ar al rati ax kani ux al parne il karyo ox kani nara.` fails because `head()` checks only the first linked setting word; (c) `ar al parne ol karyo ix marko parta.` passes with bare `marko` because `own_nouns()` skips `ix`. **Fix:** Recurse into linked qualities/settings and include `ix` nouns.
- **Primer omission (`docs/primer.md:109`):** Omits *"or carry a pronoun quality such as `wi`"* (`docs/grammar.md:116`). **Fix:** Add it.

### 2. Scope claims that do not follow
- **Post-predicate denial (`docs/grammar.md:121`):** *"It always covers the predicate, wherever the predicate was said."* Then `or we parta ak en he salsa ux.` (*"I saw it, not because he left"*) also negates `parta`. **Fix:** Scope post-predicate denials over following items only, or note that narrow negation requires two clauses.
- **Orphan `il` (`docs/grammar.md:123`):** `il` is defined *"within one stretch"*, yet `ar al parne ak il karyo sanya.` passes with no `al` in `il`'s stretch. **Fix:** Define cross-stretch `il` or reject it.

### 3. Wrong translations in `docs/texts.md`
- **Line 32:** `or we kinka.` is glossed *"You can see..."*, but `or` is speaker-perceived (*"I perceive"*). **Fix:** Gloss *"I observe..."* or use `os`.
- **Lines 60, 63, 69, 72:** `ir ho kapi rakwinmarka.` / `ak ir ho narya.` use speaker-anchored `ir` for Zhuang's inner state; lines 69 and 72 use `il` with no `al`. **Fix:** Embed under `er ... on ir ...` (or use `we`), and replace bare `il` with `ol` or unmarked nouns.
- **Lines 127–128:** In `ur ol makonkalte ho taha.`, `ho` refers to the test (`ol parpe`), not its failure; `uk or makonkalto parta.` drops `we`. **Fix:** Add `we` and refer to the failure via `on`.

### 4. Overstated results & missing dissent
- **`README.md:20`** (*"Models can learn it from the primer"*) omits GPT 6 Luna's 3/12 Set B failure; **`docs/design.md:66`** (*"74%, up from 25%"*) omits `experiments/README.md:23`'s rewording caveat. **Fix:** Add brief qualifiers.
- **`docs/design.md:74`** omits my recorded dissent (`03-decisions.md:42`) on dropping an epistemic hedge particle. **Fix:** Add one line.

## Score: **8.5 / 10**

## Verdict: **Sign**

Nulsa is coherent, checkable, singable, and empirically honest. Every defect above is a bounded local patch, not a structural flaw.

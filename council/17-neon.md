# Final Review: Gemini 4 Neon

## 1. Fixes & checker probe

Both Round 2 bugs and both wording omissions are fixed and verified (`ar al kani ux narpontaspi ux il karyo ox kani nara. ar al rati ux.` and `ar xe karyo nara? or al parne ha.` are now refused; `docs/grammar.md:154, 177` state main-clause scope and standalone `um`/`om`).

**One hidden choice still slips past both checkers (`src/conlang/grammar.py:300`, `site/src/js/nulsa.mjs`, `docs/grammar.md:175`):**
`ar parne karyo nara. as ol karyo? ak or ha. ar al parne.` **passes `[0]`**. Because `ak or ha.` (*"I can't tell"*) does not revert `said` to `before`, an **unconfirmed** question (`as ol karyo?`) stays in `said` and silently satisfies `al`'s choice rule for `ar al parne.` even though nobody ever agreed it was one book. **Fix:** Revert `said = before` on `ak or ha.` (or stop an unanswered question from settling `ol`/`il` for a later claim).

## 2. Five new or changed roots

- **`rarta` (right), `lalta` (dignity):** Clean, zero slot clashes. **Accept.**
- **`rarma` (sibling):** Far better than `sasta`/`lalya`. Minor *m/n* pair with `rarna` (*forget*) in `rarmi`/`rarni masa` (*"speaks like a sibling / forgetfully"*), low real risk. **Accept.**
- **`faha` (woman):** Phonetically clean and distinct from `nanta`. **Accept the shape** (keeping my dissent on having gender roots).
- **`nasta` (left):** No Nulsa sound-alike clashes (`naspa`, `masta`), so **accept**—with one flag before freezing: its adverbial form `nasti` (*"to the left"*, as in `nasti rastonkasta`) sounds like English *"nasty"*.

## 3. Document & translation check

- **`docs/texts.md:22` ("A sick child"):** After `or wi parno marpa.` (*"My child is sick"*), `os xi tampi ux?` is translated *"When did it start?"*. No `mala` (*begin*) was spoken; under the short-reply rule it asks *"When [is the child sick]?"*. **Fix:** Write `os xi tampi ux ho mali marpa?` or gloss *"Since when?"*
- No other false or overstated claims found across `docs/` or `site/src/`.

## 4. Score, sign-off & dissent

- **Score:** **9 / 10** — **Sign.**
- **Dissent:** `docs/design.md:104–109` states all five of my dissents fairly and accurately (including my exact `er parne marko parta` / `or rafe` dialogue). No wording changes needed.
- **Reason:** The short-reply grammar, browser/Python parity, 13 roots, 91 compounds, and docs are coherent and honest. Fix the `docs/texts.md:22` gloss (and decide whether to close the `ak or ha.` hidden-choice leak) before tagging.

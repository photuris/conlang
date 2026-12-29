# Lunya, 8/10

**No sign-off until these fixes.** Keep the bowl. It makes `w` easy to distinguish from the leaf of `m`. I’d still print at 11°.

## Fix before showing

1. **Separate the loops.** In `yo` the ring hits the vowel. In `fota` the flag cuts into it. In `Yy` the ring centres are 32 units apart and the ink spans 38. I tested this repair at weight 8. Give `y` width 24, `clear=18`, `upright_out=False` and append `Q0 0 8 0H24`. Centre name dots for `y/j` on the post at `x`. Extend the horizontal exits of `f s x w` by nine units each, including their advances. For `w` extend the baseline to `H53`. Rebuild both faces and plates.
2. **Teach the consonant rule.** Step 3 invites an extra `an` before the final loop of `marko`. Replace it with “Inside a compound, each new tall consonant above starts a root. Say `n` before it. If the preceding root has no visible ending, say `an` instead.” Exempt names from steps 2–4. Otherwise `Quito` risks a spurious joining `n`. In the guide and shapes plate use “consonant below”, “consonant above” and “name consonants above”. Look at `or`, `wu` and `Quito`. Vowels and dots cross those boundaries. In `plates.words`, change both row pitches from 130 to 155. The two dots on `Quito` currently sit nearly level with the foot of `parnunkarya` above.
3. **Stop losing text.** `draw("or wo José.")` gives exactly `or wo Jos.`. HarfBuzz reports a missing glyph. `or  ha.` loses one space in SVG. `or ٢ ha.` raises `KeyError`. In `pieces()` tokenize with `[A-Za-z]+|[0-9.,?! \u00a0]|.` under DOTALL, preserve each space and raise `ValueError` on unsupported characters. Limit “nothing lost” to valid spaced ASCII Nulsa.

## Checked

All seven plates. Chromium rendered the paragraph identically from TTF and WOFF2 at 16, 20 and 64 px in each style. Both faces matched the expected glyphs and advances for 7,875 roots, 55 short forms including reserved `ok`, 3,000 compounds and 1,352 names. I haven’t tested human readers.

## Second look

**9/10. Yes, I sign. No remaining must-fix.** I checked all seven plates, the revised rules and both font formats in Chromium at 16, 20 and 64 px. The outlines in `yo fota Yy moyo kaho Jojo` clear each other. `Quito 2026!` reads distinctly from `Quito 20261`. The renderer keeps repeated spaces and rejects unsupported characters.

Optional polish for names. In `Swiss`, `Ww` and `Maxx` adjacent signs touch away from the line but remain legible. In `outline()`, when a name’s `w` or `x` follows a horizontal exit, set `x = 9` and `join = "M0 0H9"`. That cleared all 1,352 two-letter name pairs in my outline test.

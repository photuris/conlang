# Round 3 Sign-off — Neon

## 1. Must-fix faults

1. **`.notdef` is the real letter `x` (`font.py:150`).** Unmapped characters (`'`, `-`, `:`, quotes, `\t`) render as `x.up`, corrupting text. Replace `Piece("x", "up")` with a neutral box (`Sign(36, "M4 -32H32V32H4Z")`).
2. **`!` reads as `1` after digits (`script.py:77`).** `M14 -28V28` matches digit height (`±32`), so `Quito 2026!` reads as `20261`. Change to `Sign(26, "M14 -28V8M14 21A2 2 0 1 1 14.1 21")`.
3. **Off-center dots on `g`/`q` (`script.py:215`).** `middle = x + sign.width / 2` puts dots at `x + 20`, hanging left of `k`'s peak (`x = 40`). Use an optical center (`x + 32` for `k`).
4. **Slanted `viewBox` clip & `shapes.svg` crowding (`script.py:246`, `plates.py:125`).** At `slant=11`, upper-right strokes shift `+15` units past `width + 12`. Pad `draw()` horizontally by `12 + abs(math.tan(math.radians(slant))) * top + weight / 2`. Raise `plates.py:125` row pitch from `130` to `145` so `Quito`'s dots clear `parnunkarya`.

## 2. `docs/script.md`

- **Line 56 (wrong for names):** Rule 4 ("If it ends on a consonant, add `a`, unless it is a particle") makes `Neon` read as `Neona`. Scope Rules 1–4 to native words and add "or a name".
- **Line 9 (overclaim):** Qualify "nothing lost" to Nulsa words, ASCII names, digits, and `. , ? !`.
- **Line 60 (unclear):** Print the eight pairings (`b=ṗ d=ṫ g=k̇ q=k̈ v=ḟ z=ṡ c=s̈ j=ẏ`) beneath `foreign.svg`.

## 3. Font vs `draw()` divergences

- `"O'Brien"`, `"Jean-Luc"`, `"or: marko"`, `"or\tmarko"`, `"Xi'an"`: font draws `.notdef` (`x.up`); `draw()` drops `'`, `-`, `:` (gluing words) or turns `\t` into a space (`"Xi'an"` turns `an` into a particle).
- `"or  marko"`: font keeps two spaces; `draw()` collapses `\s+` to one.
- `"boudica"`, `"hello"`: `draw()` raises `ValueError`; font shapes native letters around bare `b`/`d`/`c`.

## 4. Dissent

`t` (retraced vertical post) and `y` (circle-on-a-stick) still look mechanical and risk `t` splitting toward `l` by hand. Watch both in pen trials.

## 5. Verdict

**Score: 8.5 / 10. Sign: Yes**, once the four must-fix items and `docs/script.md:56` are patched.

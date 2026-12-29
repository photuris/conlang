# Round 2 Critique & Overhaul — Neon

## Verdict on the frame

**Yes — Opus's shoreline-reflection frame is the right frame.** Astra's *Palinlanya* is the crispest Round 1 specimen at 16 px, and my *Lunya* reads cleanly on a baseline, yet both remain linear alphabets. Only the shoreline frame is uniquely Nulsa's: every root is a shore and its reflection, compounds form one unbroken wave, word classes announce themselves on sight, and omitting unmarked `a` sends roots straight across the surface.

`03-draft`'s flaws are typographic, not structural: retraced zero-width needles (`t`, `f`, `n`'s tail), mechanical elbows, and lookalikes (`m`=Ω, `w`=U, `y`=circuit pin, `h`=floating ring, `x`=bowtie) clog badly at 16 px.

## Confusable pairs in `03-draft` (`04-neon.png`, §§2–3)

1. **`fata` vs `tata` (`pafa`/`pata`, `mafa`/`mata`):** `t` is one retraced post (`V-58 V-8`) and `f` is two posts `hair=14` apart (~7.5-unit gap at `weight=6.5`). At 16 px (§3A bottom), `f`'s bars fuse into one post; in a fast hand, `t`'s retrace splits into two.
2. **`parta` vs `panta` and `karta` vs `karka`:** `rt` packs three vertical posts into 50 units; `nt` packs three into 46 (§2A, Fix #2). At 16 px both collapse into a vertical fence.
3. **`para` vs `pana` (fast hand):** Dropping from `p` above into `n` below turns `n`'s entry into a tall stem, so `n` (low arch + post) and `r` (post + sag + post) differ only by valley curvature.
4. **`ho` and `Boudica`:** `h` (floating ring) beside `o` (small loop) puts two near-identical rings together; final `a` (`flat(28)`) has no end-boundary against `tail=9`; and `03-draft.py` silently drops all digits.

## Changes to `shapes()` (`04-neon.py`)

- **`t` (`h→v`, 24):** Forward-leaning concave reed-spire with opened apex. Kills the retraced needle and breaks `rt`/`nt` fences.
- **`f` (`h→h`, 29):** Wind-bent reed arch crossed by a rising crescent wing. Kills `||` and never confuses with `t`.
- **`m` (`v→v`, 39):** Two-tier rising double-dome with an open valley (`18,-22`). Kills Greek `Ω` while opposing slender `n`.
- **`n` (`h→h`, 30):** Left-crested wave with a wide open left crescent bay (`4,-41`). Kills the retraced post and separates `n` from `r`, `m`, and `s`.
- **`x` (`h→h`, 31):** Curved-crown ribbon-cross; preserves crossing contrast with `s` without the rigid bowtie.
- **`w`, `h`, `y` (pronouns):** `w` (`h→h`, 36) becomes a flared crescent boat (zero Latin `U`); `h` (`h→h`, 34) its sky-mirror crescent moon-arch (zero floating ring); `y` (`v→v`, 28) a tapered reed beneath a floating crescent canopy (zero circuit pin or ink-trap).
- **Optical tightening:** `p` (38→29), `k` (36→29, opened apex), `s` (44→34), `l` (38→29, wider eye), `r` (36→31, flared horns, higher valley `-28`). Total line width drops **11.7%** across the brief's test lines.

## Rule changes

- **Vowels:** Keep `a` unwritten in native words and tighten `e`/`u`/`o` (26–28); soften `i` from a rigid `+` into a gently inflected cross-stroke.
- **Names & digits:** Replace the below-line capital dot (which clashed with `.`/`?`) with a downward prow-tick (`V15`) on capitals and a closing tick (`V9`) so final `a` (`flat(22)`) is unmistakable. Replace double-dots on `c`/`q` with an optically centered over-bar. Add harmonized digits `0–9`.
- **Punctuation & clusters:** Curve `,`; add 3-unit breathing space between adjacent `h`-`h` medial consonants.

## Score & next steps

**Draft score: 6 / 10** (9.5 concept, 4.5 glyph craft). `04-neon.py` fixes the fences, lookalikes, dropped digits, and name clutter—verified 1-to-1 bijective across all **7,930** legal roots, particles, and pronouns (`python 04-neon.py --verify`). Real pen trials and a compiled OpenType `calt` font will take it to 10.

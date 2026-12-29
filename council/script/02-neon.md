# Lunya — Neon (Round 1)

**Name:** `lunya` — `lanya` (line, thread) shifted to `u` ("by function"), mirroring `nalsa` → `nulsa`: whatever does the work of a line.

**Idea:** A monoline script that splits ear-confusable consonants (`r/l`, `m/n`, `s/x`) by register and silhouette, reuses five iconic vowel gestures across every slot, omits unmarked `a` in Slot 1 so marked respects gleam overhead, and joins compounds with a low seam-bridge.

## Core argument

Word order in Nulsa is free, so the eye needs two cues first: **role endings** (who did what) and **marked respects** (`rinka`/`runka`, `pila`/`pola`). Because ~90% of roots take unmarked `a` in Slot 1, leaving Slot-1 `a` unwritten keeps ordinary text calm while making rare respect shifts light up above the onset.

I reject Hangul-style featural similarity for consonants. Thirteen consonants take twenty minutes to learn; Nulsa's documented hazard is merging `r/l`, `m/n`, and `s/x`, especially in particle codas (`or/ol`, `am/an`, `os/ox`). Lunya maximizes contrast on those pairs: `l` ascends vs `r` descends; `m` is wide-domed vs `n` slim right-arced; `s` sits on the baseline vs `x` plunges below it.

## Signs

All glyphs share one uniform pen on a 100-unit box (lens sky 5–19, ascender 14, body 30–78, descender 94).

**13 Consonants (register, strokes; top-down, left-right):**
- `p` (desc, 2): plunging pillar; wide gull-wing top canopy.
- `t` (asc, 2): tall arched reed-spire; lower open wave-wing across stem.
- `k` (core, 2): peaked blade plunging down-right; lower-left crescent brace.
- `m` (wide, 2): broad domed canopy; floating inner crescent-wave.
- `n` (slim, 1): right-spined crescent opening left into a baseline foot.
- `f` (asc, 2): two parallel billowing sail-arcs.
- `s` (core, 2): lower-left crescent keel gliding right; slanted inner drop.
- `l` (asc, 1): tall arched willow-spire lifting into a right wave-tail.
- `r` (desc, 1): left-bellying crescent plunging down-right below baseline.
- `w` (pronoun, 1): airy horizontal river-ripple (crest, trough, upward lift).
- `y` (pronoun, 1): rising flame-arch nodding right.
- `h` (pronoun, 2): left reed-stem; upward-soaring right crescent wing.
- `x` (pronoun/desc, 2): right-arched scythe plunging down-left; grounded right petal.

**5 Vowels (one semantic set reused inline, in particles, and as overhead Slot-1 lenses):**
- `a` (whole / predicate, 1): calm low horizon-arch; **omitted** in Slot 1.
- `e` (out of / doer / origin, 1): S-inflected rising wing up-right.
- `i` (like / quality / form, 2): twin staggered crescent-gleams.
- `o` (of / patient / substance, 1): cradling moon-cup curling inward.
- `u` (toward / goal / function, 1): high-left dive into a forward baseline glide.

**Seam, Names, Punctuation & Digits:**
- **Compound seam `-n-`** (2): low under-bridge below baseline with rising center drop.
- **Names:** Cradled by a skip-ink under-rail (1 stroke); all vowels including `a` stay inline and `n` stays normal. Foreign letters add one dot: **over-dot** `p→b, t→d, k→g, f→v, s→z, x→j`; **under-dot** `s→c, k→q`. Internal capitals take a top tick.
- **Punctuation:** `.` pebble; `,` wave-comma; `?` wave-hook + dot; `!` reed-spear + dot.
- **Digits `0–9`:** Harmonized universal numerals. Nulsa has digit roots (`tawanrarsi`), and universal digits avoid ten redundant signs for math and dates.

## Assembly & handwriting

- **Root (`C V1 M V2`):** `C` + optional overhead `V1` (`e/i/o/u`) + `M` (clusters narrow `C1` to 88%) + inline `V2`. Because `C` is always one consonant, omitting `V1 = a` is lossless.
- **Compound:** Roots joined by `-V_link` + seam-bridge `n`.
- **Particle (`V C`):** Vowel leads at mid-body, paired tightly with coda.
- **Pronoun (`P V`):** Light onset (`w y h x`) paired tightly with role vowel.

Every glyph takes 1–2 strokes, no closed loops, no pressure change. Under fast, tired writing (`02-neon.png`, Section 3), `l/r` stay split by height and sweep, `m/n` by width and dome vs arc, `s/x` by keel vs descender, and `a/e/i/o/u` by arch, rise, twin-tick, inward cup, and forward glide.

## OpenType shaping

Plain Latin renders via one left-to-right GSUB `calt` pass plus `mark`/`kern`, with no private code points or dictionary:

1. Word-initial `[A-Z]` enters Name mode (inline vowels, under-rail segments, dotted glyphs for `b d g v z j c q`).
2. Word-initial `V + coda` tags `V.part`; `P + V` tags `P.pron`; `C + V` tags `C.onset`.
3. Chaining propagates `C.onset → V.lens` (`a` → null; `e/i/o/u` → overhead mark) `→ M.med` (narrowing `C1` before `C2`) `→ V.role → n.seam` (before `C`) `→ C.onset` across any compound depth.

## Learning load

**21 items** for native Nulsa: 13 consonants + 5 vowels + 3 rules (omit Slot-1 `a`, `-n-` seam-bridge, cluster tightening). Add **3 items** (two dot rules + under-rail) for foreign names: **24 total**, learnable in an hour.

## Closest scripts & differences

Closest in rhythm are **Georgian Mkhedruli** (balanced ascenders/descenders, open curves, no top bar) and **Adlam** (swept monoline ductus). Unlike Mkhedruli, Lunya avoids closed consonant bowls and splits vowel position grammatically (overhead respect lenses vs inline roles). No top bar (Devanagari), no syllable blocks (Hangul), no stem-bow matrix (Tengwar), no straight sticks (runes), no rings (Gallifreyan).

## Weakest points

1. **Positional `a`:** Omitting `a` only in Slot 1 makes respects pop, but adds one rule beginners must watch.
2. **Arbitrary `c`/`q` under-dots:** Six voiced over-dots follow sound; `ṣ=c` and `ḳ=q` are orthographic compromises for lossless Latin round-tripping.
3. **Line spacing:** Overhead lenses plus descenders require ~1.4× leading so descenders clear lenses below.

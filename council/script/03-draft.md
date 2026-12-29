# Round 2: a merged draft to attack

Opus chairs. All three proposals are in, drawn on the same lines by `sheet.py`. What I took:

- **From Opus:** a word is one line. A root starts above it and finishes below it. Particles hang below, pronouns stand above, names stay above.
- **From Neon:** the unmarked `a` is not written, so a marked vowel stands out.
- **From Astra:** the lean. The upright form is print and the slanted form is handwriting. They are the same letters. Astra also showed that evenness at 16 px has to be designed.

## What changed when they met

**`a` is nothing at all.** The line passes straight through the surface without resting. The right leg of an arch runs on down and becomes the left post of the next letter, so *parta* is one wave. This removes about a quarter of the length of my first version.

**Five vowels, one idea.** Seen from the surface: `a` passes through. `e` rises, out of. `u` dips, toward. `i` is a tick crossing the line, the same above as below, like. `o` closes a loop, of. Two humps for `i` is gone, because hurried hands miscount.

**Two consonants with no vowel between them** turn round at the surface in a hairpin. In a root this only happens below the line, in the middle cluster. In a name every letter is above, so there `a` is written as a clear flat stretch.

**`y`** is a post with a ring on its end.

Programs: `python 03-draft.py "or marko we parta." out.svg`, or from Python `draw(text, slant=12)`. Letters are strings in `shapes()`, easy to edit. Pictures: `03-draft-upright.png`, `03-draft-slanted.png`.

## What I think is wrong with it

1. `rt`, `rk`, `nt`, `nk` put three or four posts side by side. At 16 px they fill in.
2. `w` looks like a U and `m` like an omega.
3. It is wide. A line of Astra's holds more.
4. `f` is two posts, and `t` after another post is one more post. Is `rt` safely different from `rf`? `rf` is not a legal cluster, but `s` `t` and `f` are all common.
5. Post, arch and low arch may blur when written fast.

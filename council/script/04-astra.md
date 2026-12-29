# Keep the river

**6/10 for the draft. Keep Opus’s frame.** I prefer the look of my first alphabet in a paragraph. I’d still choose this one. Write `parta`. The hand goes up for the first consonant, crosses through the line and comes back from below. That single movement tells you the word is a root and both vowels are `a`. Neither Neon nor I gave the writer anything that good.

![The same lines in both hands, including the small proofs](04-astra.png)

## Where the draft breaks

`Af` and `Att` give byte-for-byte identical SVG. Both put posts at x = 55 and 69. A name can contain any string of letters. No grammar can rescue that reading.

`pana` (bread) and `panta` (door) differ by a post at x = 111 next to one at 97. In `mana` (stay) and `manta` (make) the posts sit at 81 and 95. Subtract the 6.5-unit pen and the gap is barely one pixel at a body height of 16. Drag the pen coming out of the turn and the second post goes missing.

## The redraw

I’d print at 11° with an eight-unit pen. The lean gives the long sweeps room to move. The heavier line makes the little words hold their own.

| Letter | Change |
| --- | --- |
| f | Rise, cut diagonally right, scoop back out. One continuous flag. |
| k | Sweep in from the left, return straight down. The post moves to the far side of `rk` and `nk`. |
| m | Close a pointed leaf on the left stem, then turn right. |
| w | Turn the leaf the other way and cross its neck. The whole word `we` takes one stroke. |
| p | Start rounding six units earlier for a narrower crown. |
| n | Flatten the shoulder where it runs into the post. |
| r | Lower the right peak and cut a deeper saddle. |
| s, l, x | Open the curl, widen the loop, bow the crossing’s top edge. |
| y, h | Enlarge both rings. Allow extra space beside the stem of `y`. |

Keep silent `a` and the implicit joining `n`. Restore `a` in each empty vowel slot and `n` at each return to a tall onset. Deepen `e u`, open `o`, slash `i` against the lean. Turn between adjacent stems over 24 units. Give `kw` another 12. In names, return to the line between letters, tap above it for each `a`, and put capitals’ dots well below `u`. Enlarge punctuation dots, curl the comma and keep ordinary digits.

## What earns eight

`python 04-astra.py --check` compares 7,875 root paths, 34 particles and 20 pronouns. I also recovered every one from the strokes and checked the words in all nine test lines. All 9,303 samples, including names, stayed distinct at a 16-pixel body height after I thresholded the images to black and white. The first line costs 17% more width. I’d pay it if people can still distinguish `pana` from `panta` and keep the two leaves distinct after a page of dictation. I haven’t tested that.

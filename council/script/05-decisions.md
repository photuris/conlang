# Rulings

Opus chairs. Astra and Neon each scored the merged draft 6/10 and each preferred its frame to their own proposal. The frame stands. This is what I took from each redraw.

I compared every pair of signs at 16 px: drawn, slightly blurred, slid to their closest overlap, scored from 0 to 1. Latin letters in Noto Sans, measured the same way, gave *i/l* 0.97, *b/h* 0.94, *h/n* 0.94, *d/o* 0.92.

| Question | Ruling | From |
| --- | --- | --- |
| Name | **Lunya**, whatever does the work of a line | Neon |
| `t` | Stays a plain post. Neon's spire and either `k` are mirror images | Opus |
| `k` | Slope up, straight down. The post moves to the far side and `rk` opens up | Astra |
| `f` | The flag, one stroke. It also ends the clash of `Af` and `Att`, which drew the same picture | Astra |
| `m` | The leaf, enlarged. *m/s* falls from 0.91 to 0.86, and *m/n* leaves the list | Astra, then Opus |
| `n` | Step and post. Neon's crested wave is too near `s`, and that pair is common | Astra |
| `r` | Saddle with a lower right peak. It is the commonest shape below the line, so it must not be symmetrical | Astra |
| `s`, `l`, `x`, `p` | Opened as Astra drew them | Astra |
| `w` | The floating bowl. Astra's reversed leaf mirrors `m` | Neon |
| `h` | Stays a ring, larger. Neon's arch is `w` upside down, and below the line each would become the other | Astra |
| `y` | Ring on a post, larger, with room before it. Forks and caps scored no better in the clusters that matter | Astra, Opus |
| `o` | A larger loop. *e/o*, doer and patient, falls from 0.90 to 0.82 | Opus |
| `i` | The tick, against the lean | Opus, Astra |
| `a` | Silent, except in names, where it is a flat stretch with a dot above | Neon, Astra |
| Turns | 24 units between posts, up from 14 | Astra |
| Weight | 8, up from 6.5 | Astra |
| Upright or slanted | Both, as the two styles of one font. Astra would print at 11° | All |
| Digits | Ordinary, in the same pen | Both |

The closest pairs now are middle clusters: *lp/sp*, *lk/sk* and *ns/rs*, all 0.93. Among single letters above the line, *l/y* and *l/x* are 0.92. Run `experiments/script/alike.py` to see the rest.

Built since: `src/conlang/script.py`, `src/conlang/font.py`, the fonts in `assets/font/`, `docs/script.md`, `tests/test_script.py`.

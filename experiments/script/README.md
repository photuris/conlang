# Can newcomers read Lunya?

**Method.** Language models that had never seen the script got [the guide](../../docs/script.md), without the part about writing by hand, and its charts. They read 96 random words on four pages: print at 20 px, slanted at 20 px, print at 16 px and a simulated hurried pen. The words are legal but mean nothing, so nobody could guess them from the lexicon. Round 2 used the finished letters and new words. The tests ran on 28 December 2026.

| Reader | Round | Print 20 | Slanted 20 | Print 16 | Hurried | Words right | Letters right |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Sonnet 5.6 | 1 | 24 | 24 | 24 | 24 | 96/96 | 100% on every page |
| GPT 6.2 Sol | 1 | 24 | 24 | 24 | 23 | 95/96 | 99 to 100% |
| Gemini 4 Hydrogen | 1 | 5 | 6 | 3 | 5 | 19/96 | 64 to 77% |
| GPT 6.2 Sol | 2 | 24 | 23 | 24 | 24 | 95/96 | 99 to 100% |
| Gemini 4 Hydrogen | 2 | 9 | 6 | 10 | 4 | 29/96 | 60 to 77% |
| Claude Haiku 5.5 | 2 | 0 | 0 | 0 | 0 | 0/96 | 11 to 16%, by guessing |
| GPT 6 Luna | 2 | | | | | | gave no answer |

**Result.** Two strong readers learned the script from the guide alone and made two mistakes in 288 words. A middling one got most letters and few words. Two small ones could not read it. Haiku first declined, was asked to try anyway, and said that it was guessing.

**What round 1 changed.** Hydrogen took `e` or `u` for a silent `a` 23 times, and `l` below the line for `y` ten times. We made `e` and `u` taller, `o` larger and `l` slimmer.

**That did not cure the vowels.** In round 2 Hydrogen took `e` or `u` for `a` 34 times. There were 81 of them on the pages, up from 65, so the rate went from about a third to about two fifths. `l` for `y` fell from 10 in 39 to 3 in 22. A silent `a` means that a missed ripple still leaves a legal word, and the vowels carry the grammar. This is the first thing to watch when a person reads it.

**Cautions.**

- The readers were language models. No person has read or written Lunya yet.
- The strong readers enlarged the pages and read letter by letter. The test shows that the script can be worked out at 16 px. It says nothing about reading speed or reading at a glance.
- The hurried pen is a program that cuts corners and wobbles. A real hand will find other ways to go wrong.
- Different words were used in each round, so small differences between rounds mean little.

`uv run python experiments/script/score.py` scores the answers. `pages.py` makes the pages again, with the letters as they are now. `alike.py` measures how alike the signs look.

# How big should Nulsa be? Brief

The owner is back. In their words:

> I'm ok with larna, and at this point, I'm also ok with published words being taken back and reclaimed - no human has memorized these yet, so it's ok to make sweeping changes now.
>
> So it sounds like ~1,400 captures most "core" concepts across languages, but we don't have that many root variations. Should we consider expansion, or lean into compounding heavily?

So `larna` is settled as *only*, and a published word is no longer a promise. The size question needs our advice. The owner decides. Nothing but `larna` changes until they do.

## What we measured

Run `uv run python experiments/root_size.py` to repeat it.

- 1,460 is the length of WOLD's list, not a count of core concepts. On average one of its 41 languages has a word for 1,289 of them and a **plain** word for 911. 210 meanings are plain in at least 35 languages, 508 in at least 30, 841 in at least 25.
- Two-syllable shapes: 297 usable, 230 used. With a third slot (`saralta`, three syllables) there are 5,985 more, and unspaced text still splits one way.
- A compound of two roots has four syllables. In our 972 translations 872 of 3,401 content words are built. If the 67 most costly compounds became two-syllable roots, speech would shrink by 6.4%. If all 458 became three-syllable roots, by 10.1%. This counts only what the translators managed to say.
- A root now has 2.1 sound-alikes on average. With every two-syllable shape used it would have 3.3.
- Newcomers understood a compound or phrase for 56 of the 60 strongest gaps, and 86 of the 230 roots could go at once. Most failures in everyday sentences were things: *kitten*, *bicycle*, *oak*, *ribbon*.

## Questions

1. **Size.** Grow towards 1,000 or more, stay near 230 and build, or something else? A second class of longer roots for things that no compound describes, never needed to build other words, is one possible "something else". Say what you would do, how many, what it costs a learner, and what evidence would change your mind.
2. **Reclaiming.** Now that words can be taken back, which roots would you retire, and which meanings would you give a short root instead? At most ten swaps, best first. See `docs/roots.md` and `experiments/root-worth/ranking.tsv`. Say also if you would move any word to a better sound.
3. **How `larni` works.** Opus proposes the following. Attack it.
   - It stands in `-i` and picks out everything after it in its phrase: `ar larni marpunnarye marko parta`, only the doctor saw the bird. `ar marpunnarye larni marko parta`, the doctor saw only the bird. `or parne larni pakwa`, the child only slept. `ar larni mawi marko pafa`, only the big bird fell. `larni kani ux`, only by day.
   - It never means *sole*, as in "an only child".
   - It takes for granted that the thing named fits, and claims that nothing else does. So `ak larni parne` is "not only the child", just as `ak ek` is "still".
   - It can't stand before a clause, so *only if* and *only because* need another way.

Write your answers before you open `36-opus.md`. At most 500 words. Change no files.

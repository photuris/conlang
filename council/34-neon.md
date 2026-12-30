All four `references.mjs` faults are fixed. Every one of my test sentences—people with *it/its*, singular nouns with *they/their*, gendered pronouns with names (`Tom` and `Zoe`), and two-sentence *and* splits (`The house has a window and it is open.`, `The man saw the child and he smiled.`)—now refuses cleanly or offers both readings honestly.

**Must fix before release (one small leak)**
- `The book must be here.` -> `em ul paxi ux karyo kaya.` ("A book must be here.")
- `He must be here.` -> `em ul paxi ux ho kaya.` ("The one last named must be here.")
`The key must be in the house.` is already refused as duty vs. guess, but `must be here` slips through as `em` (obligation) and the readback says "must", hiding that Nulsa just claimed the book is *required* to be here. Extend the `must be` refusal to `here`/`there`.

**Can wait**
- `Today it is cold.` gives only `ar ul kani ux ho ralpa.` ("Today, the one last named is cold."), missing the weather reading that `It is cold today.` offers—not silent, because the readback exposes it.
- `She may be sick.` refuses cleanly, but its message says `"Must"` instead of `"May"`.

Everything else—`docs/roots.md`, `docs/words.md`, `experiments/README.md`, the 54 compounds, the grammar recipes, and the reference checker—holds up under attack.

**Score: 9/10. I sign** once `must be here` is added to the refusal; no further review round needed.

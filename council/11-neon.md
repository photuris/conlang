# Draft 2, Round 2 Review: Gemini 4 Neon

## Errors (Exact Quotes and Fixes)

1. **Missing `ho` in relative clauses (`docs/words.md:70, 109`):** `fasko in lati karma ux` and `kaso in kati fanka ux` omit the role-bearing topic pronoun. Without `ho`, nothing marks `kaso` as target rather than eater (`naryo in kati fanka ux` is ambiguous between *"who can eat"* and *"who can be eaten"*). **Fix:** Write `fasko in ho lati karma ux` and `kaso in ho kati fanka ux`.
2. **Predicate form glossed as noun phrase (`docs/words.md:58`):** `faskonfalti ransa, a vessel without water.` Ending `-a` is a predicate (*"is a vessel"*), clashing with `primer.md:35` and `lawi marko` (line 68). **Fix:** `faskonfalti ranso`.
3. **Gloss stutter (`lexicon/roots.tsv:216`):** `talya`'s gloss `worthy of, deserve` makes `conlang check` print `worthy of-of-believe` for `faryontalya`. **Fix:** Change to `worthy, deserve` (matching `docs/words.md:54`).
4. **Widget quirks (`site/src/js/phrases.mjs:101`, `site/src/index.html:109–126`):** `JOINS.e` uses plural (`markenparna` → *"A child from birds"*), and overlapping chips (`parna`, `karya` in both lists) produce *"A child that is also a child."* **Fix:** Use singular for `e` where natural, and keep the two chip sets disjoint.

## Rulings & New Rules

- **Chair's rulings against me (`10-decisions.md`):** All four reasons hold. `pansa` avoids `nafa`/`mafa`; `talya` avoids `malti`/`malki`; Astra is right that earned worth is not dignity; and `salkannarya` indeed reads *"person who is also trade."*
- **Left-joining & readability:** Joining three+ roots from the left (`parnunkaryunnarpa`) is clean and unambiguous. `docs/words.md` is easy to follow, and `experiments/README.md` §8 is commendably honest about its 9/12 control.

## Next Iteration Ideas

- Add one sentence in `docs/words.md` noting that `-un-narya` (`salkunnarya`, `lalunnarya`) is the idiomatic pattern for occupation/role.
- Re-run Experiment 8 on the updated numbered steps.

## Score: **9 / 10** — **Sign**

The four roots, left-joining rule, guide, and experiment log are tight and honest. Apply the four tiny fixes above (especially `ho` in `kaso in ho kati fanka ux`) and publish.

## Confirmation

Checked all fixes across `docs/words.md`, `docs/design.md`, `experiments/README.md`, `lexicon/`, `site/src/index.html`, and `site/src/js/phrases.mjs`; nothing is wrong.

- `ho` in `fasko in ho lati karma ux` and `kaso in ho kati fanka ux` (with the `-o` explanation), `or we faskonfalti ranso parta.`, and `worthy-of-believe` all verify cleanly under `conlang check`.
- Left-joining brackets, Luna's five errors, `kasonfalta` (*food shortage*), and the disjoint, singular-`e` site builder all read accurately.

**Final score:** **9.5 / 10** — **Sign.**

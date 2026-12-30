**Translator faults (all must fix before release)**

The ten earlier bugs are fixed, but `h-` still leaks outside simple clauses and modal questions flip force:

1. **Modal questions become commands or claims.**
   - `Must you go?` -> `em ye salsa.` ("You must go.")
   - `May we go?` -> `ak em ak we salsa.` ("I am allowed to go.")
2. **`and` after perception verbs swallows the second clause into `on`.**
   - `The man sees the woman and she leaves.` -> `ar nantannarye parta on fahannarye ax he salsa.` ("A man sees that a woman and the man go.")
   - `I saw Tom and he smiled.` -> `ar we parta on he Tom ax he kapinlalsa.`
3. **`on`-clauses hijack pronouns across genders.**
   - `The man knows that she sleeps.` -> `ar nantannarye sanya on he pakwa.` ("...that the man sleeps.")
   - `The woman wants him to stay.` -> `ar fahannarye naha on he mana.` ("...that the woman stays.")
4. **`with` and `and` collapse two people into one `h-`.**
   - `The child does not go with him.` -> `ar parne ax he ak raxi salsa.` ("A child and the child do not go together.")
   - `He talks with her.` -> `ar he ax he raxi masa.`
   - `Tom goes with her.` -> `ar he Tom ax he raxi salsa.` ("Tom and Tom go together.")
   - `He and she go.` -> `ar he ax he salsa.`
5. **Subject + different-gender possessive collapses.**
   - `He loves her mother.` -> `ar he hi fahanfampo lawa.` (same person.)
6. **Conditionals collapse pronouns, and `reading.mjs` disagrees with `docs/grammar.md`.**
   - `If he comes, she leaves.` -> `ar an he fara ux he salsa.`
   - `If the man comes, she leaves.` -> `ar an nantannarye fara ux he salsa.` (`he` binds to `nantannarye`, though readback prints "the one last named".)
7. **`fight with` becomes fighting on the same side.**
   - `The woman fights with the man.` -> `ar fahannarye ax nantannarye raxi safa.` ("...fight together.")
8. **Silent owner drop in ditransitives.**
   - `The woman gave the child his book.` -> `ar hi karyo fahannarye parnu farma.` (drops the child's own book without refusing.)

**Document and lexicon faults**

Must fix before release:
- `docs/roots.md:86`: `*Remember* could be "holding of the past"` cites a stand-in voided in `void.tsv` (`malkanpalma` says *and*, not *of*).
- `docs/roots.md:123`: leftover `TRANSLATOR` placeholder (besides `FRESH` / `FRESHTEXT`).
- `lexicon/compounds.tsv`: `tarmontarsa` still says `fearless, brave`, contradicting `29-rulings.md` ("Listed as **fearless**").
- `docs/words.md:96`: lists `tarmontarsa` under `Both meant: fearless`; both translators meant *brave*.
- `docs/words.md:101` vs `experiments/README.md:231`: one says the four readers had "only the roots", the other "the old lexicon".

Non-blocking:
- `lexicon/learning-order.txt` (`docs/roots.md:19-21`): greedy cover on 182 sentences puts `paska` (fish) at #21 ahead of `tampa` (#85), `parna` (#122), `rafa` (#138), and `lata` (#147). Note it fits that test set rather than calling it "the best order".

**Score: 7/10. I do not sign** until the eight translator faults and five document/lexicon faults above are fixed.

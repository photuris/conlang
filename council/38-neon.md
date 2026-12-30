**Must fix before release**

1. **Translator fails its own checker** on `only` + `a`/`one` in an `al` clause (drops `ol`/`il`):
   - `Every child reads only one book.` -> `ar al parne larni fanyi karyo karyonparta.` (`karyo: say ol or il, this clause has al`)
   - `Only a child reads every book.` -> `ar larni parne al karyo karyonparta.` (`parne: say ol or il, this clause has al`)

2. **Translator lets `No`/`Nobody` + `only` past its negation refusal:**
   - `No child reads only this book.` -> `ar al parne ak ul larni karyo karyonparta.`
   - `No child reads only one book.` -> `ar al parne ak il larni fanyi karyo karyonparta.` ("No child reads only any 1 book.")
   - `No child saw only the bird.` -> `ar al parne ak ol larni marko parta.`
   By `docs/grammar.md`, `ak larni` presupposes every child *did* read/see it. Refuse `No`/`Nobody` + `only` just like `did not ... only`.

3. **Scalar number + `only`:**
   - `I have only two books.` -> `ar we larni rarsi karyo ralya.` ("I have only 2 books.")
   By `docs/grammar.md`, `larni` covers `rarsi karyo` ("I own two books and nothing else"), not "at most two books", and the readback hides it.

4. **`docs/roots.md` ("Would more roots help?") misstates my position:**
   - `Astra would start with 40 and Neon with 50 to 150.`
   50 to 150 is my **cap**, not a starting size. Otherwise the section is fair and measured.

**Can wait**
- `docs/grammar.md` ("Only"): `it takes something for granted: that the child did see a bird` clashes with the row above (`or larni parne ak marko parta`, where the child *didn't*). Say "that the rest of the sentence holds for what is named."

**Score: 8/10. I do not sign** until the four release faults are fixed.

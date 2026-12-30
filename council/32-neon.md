All eight earlier translator faults and all five document/lexicon faults are fixed. `docs/roots.md`, `docs/words.md`, and sections 13–15 of `experiments/README.md` are clean and match their tables.

Four bugs in `site/src/js/references.mjs` still produce silent false translations and **must be fixed before release**:

1. **`fits()` lets `it`/`its` (`'n'`) match ungendered people** (`isLiving(noun) || gender === 'n'`), and `others` skips inanimate nouns (`isLiving(noun)`):
   - `The doctor thinks it is big.` -> `ar marpunnarye kanka on ho mawa.` ("A doctor thinks that the doctor is big.")
   - `The doctor saw the book and it was red.` -> `ar marpunnarye karyo parta. ar ho larmanpara.` ("...The doctor is red.")
   - `The child saw the bird and it flew.` -> `ar parne marko parta. ar he markinsalsa.` ("...The child flies.")
   - `The person saw the house and its door.` -> `ar narye narpo ax hi panto parta.` ("...and the person's door.")
   People should not match `'n'`, and `others` should include inanimate nouns when `ref.gender === 'n'`.

2. **`fits()` lets `they`/`them`/`their` (`'p'`) match any singular noun**:
   - `The man knows that they sleep.` -> `ar nantannarye sanya on he pakwa.` ("A man knows that the man sleeps.")
   - `If the man comes, they leave.` -> `ar an nantannarye fara ux he salsa.` ("If a man comes, the man goes.")
   - `The man reads their book.` offers `ar nantannarye hi karyo karyonparta.` ("A man reads the man's book.")

3. **Proper names accept any gendered pronoun**:
   - `Tom knows that she sleeps.` -> `ar he Tom sanya on he pakwa.` ("Tom knows that Tom sleeps.")
   - `Tom reads her book.` gives only `ar he Tom hi karyo karyonparta.` ("Tom reads Tom's book.")
   Without knowing a name's gender, refuse gendered pronouns bound to a name.

4. **Two-sentence `and` splits drop other nouns from sentence 1**:
   - `The house has a window and it is open.` -> `ar narpe rawunpanto ralya. ar ho parya.` ("...The house is open.")
   - `The man saw the child and he smiled.` -> `ar nantannarye parno parta. ar he kapinlalsa.` (silently forces "The man smiles.")
   Pass all sentence-1 nouns, not just `topic`, so sentence 2 refuses when another noun also fits.

**Can wait:** nothing else blocks release; the documents, lexicon, and fresh test are ready.

**Score: 8/10. I do not sign yet** — fix these four `references.mjs` bugs and my signature is yours.

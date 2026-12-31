`docs/grammar.md` ("Should", "Enough and too much", and the new rows) has no contradictions, and all nine sounds and hooks in `lexicon/roots.tsv` check out with no slurs or wrong hooks.

Five real faults remain:

1. **Translator — `There is not enough water here.`**
   - Output: `ar ul paxi ux tarpi fasko ak kaya.` ("Enough water is not here.")
   - Wrong: `ak` only covers what follows it, leaving `tarpi fasko` outside negation ("some sufficient water is absent") instead of `ar ul paxi ux ak tarpi fasko kaya.`

2. **Translator — `I like this book too much.` and `I like this book enough.`**
   - Output: `ar we ul karyo lati maponnami lawa.` ("I love this book in a small thing way too much.") and `ar we ul karyo lati tarpi lawa.` ("...in a small thing way enough.")
   - Wrong: inserting `maponnami` or `tarpi` inside `lati lawa` breaks the idiom for *like*. Refuse *like* with *too much*/*enough*.

3. **Translator — `Only the child should not go.`**
   - Output: `ar paspa on larni parne ak salsa.` ("It is advisable that only a child does not go.")
   - Wrong: traps `larni` inside `paspa on ...`, advising that everyone else go. It already refuses `The child should read only this book.`; refuse `only` with `should not` too.

4. **Translator — `The man should not read his book.`**
   - Output: only `ar paspa on nantannarye ak hi karyo karyonparta.` ("...the man's book.")
   - Wrong: silently drops the outside-owner reading that `The man should read his book.` offers. (Similarly, `Let us go.` gives only `um we salsa.`, dropping the permission reading `um ye rasa on we salsa.`)

5. **`docs/roots.md:61,72` ("Core words and compressed words")**
   - Text: line 61 states rule 2 as *"if it isn't a thing at all ... or if at least three everyday words are built from it"*, and line 72 adds *"The council still differs on the numbers. ... Neon asks for three everyday words."*
   - Wrong: line 61 already says three, so that is not a difference on numbers. My difference from line 61 was restricting the first half of rule 2 to operators (not every deed or quality) and counting *blood* as short.

**Score: 8.5/10. I do not sign** until faults 1–5 are fixed.

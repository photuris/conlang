# Round 6 · Astra

## Errors

- “A name keeps its own stress.” The parser accepts `or he Sky ha.` Both readings raise `IndexError` because *Sky* contains no written Nulsa vowel. In `or he Astra marka.` speech assigns *asTRA* and verse *AStra* regardless of the bearer’s pronunciation. Document that synthesis needs a supplied pronunciation for names. Give a clear error when it cannot infer one.
- “Two stresses never collide” holds for native words under one consistent pattern. Verse gives `or he Li marka.` → *or he LI MARka*. Exempt names and choose one pattern per line. Replace the primer’s “nothing longer” with “no content word or name.” In `or ha ax ha.` stress both predicates.
- “82 different example sentences” counts raw strings. It duplicates `or ha` with punctuation, groups two sentences together and misses three second sentences, including `ur ho ak kowa.` Split before deduplicating. I found 82 distinct sentences and 176 content words. Stressed *a* accounts for 86/176 in speech and 161/176 in verse (49% and 91%). The variety argument survives. Attribute “sounds more natural” to the owner. The count measures neither preference nor recognition.

## Decision

**8.5/10. Sign.** Keep light, full vowels in speech. Every nameless sentence has a content word or a predicate pronoun to carry stress. Verse earns its flexibility in *RINka* and *RUNka*. The change makes the poem’s turn audible on the beat. The synthesis limitation and counting correction leave the choice intact.

## Next iteration

Compare light and stressed readings of `or we yo parta.` and `or wo ye parta.` in noise. Ask listeners who saw whom. All 700 tests passed. Human role recognition remains untested.

## Confirmation

**9/10. Sign.** “May or may not differ” preserves both readings of `il el fasko`, including equal amounts for every child. The grammar correctly gives names their own stress. The code comment and rulings adequately document the synthesizer’s guess for this draft. Both modes keep the same stress on Astra and explain why Sky fails. I reproduced the 84-sentence count, 49% and 92% stressed *a*, and all 721 passing tests.

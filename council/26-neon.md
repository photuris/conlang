# Council Round 26: Gemini 4 Neon

## 1. Blind judgment before published lists

### 1a. 25 published roots that least deserve to be roots (weakest first)

```text
kansa | lati sarka
tansa | lali salsa
sanka | pakwunpaxa
pana | sayenkasa
larya | tamponsana
santa | ak sarya
tapa | falsontarsa
sarma | ak ek
nanya | lansi laya
faya | mali
sama | lawenfarma
ranta | farnuntara
faxa | nayenkapa
mampa | pakwonlara
pawa | raxenmanta
parma | laxonsana
raspa | tanyunmasa
rarna | ek masta
lasta | ek ralya
fana | paryontarsa
lasa | tantontarsa
narna | lahontarsa
tarka | rawonfalta
kampa | taspontarsa
rara | farkontarsa
```

### 1b. 25 meanings we most need and lack (strongest first)

```text
only | root | Two-sentence exclusion breaks inside subclauses and quantities
tired | root | Daily across work and illness; compounds failed readers
salt | root | Basic taste and cooking staple; pahenrama misled readers
sit | root | Everyday human posture with no transparent compound
stand | root | Core posture paired with sit; unbuildable cleanly
half | root | Core everyday fraction; rarsonsana reads as arbitrary part
enough | root | Frequent threshold; both tarunmansa and taronfalta failed
easy | root | High-frequency quality; tasonfalta misses effort and misled
front | root | Missing spatial axis alongside above, below, left, right
sound | root | Missing sensory counterpart to light and hear
dry | root | Needed because faskonfalta collides with faskonfalsa
smell | root | Missing basic sense alongside see, hear, touch
taste | root | Missing basic sense needed for food and daily talk
breathe | root | Core life action; wind-drinking compounds mislead
laugh | root | Daily social act distinct from inner joy and smiling
cry | root | Basic expression distinct from grief or tears
push | root | Basic physical force unbuildable from touch or cause
pull | root | Basic physical force paired with push
throw | root | Common physical act distinct from sending
hit | root | Common physical contact distinct from fight or break
back | compound | Built cleanly as opposite of front once front exists
wash | compound | Causing cleanliness with water is transparent
arrive | compound | End of coming or going fits clearly
price | compound | Money of a trade is exact and readable
secret | compound | Hidden story or thing is clear to newcomers
```

## 2. Is the ranking sound?

Mostly sound, with three flaws to fix before running it:

- **Double-counted fieldwork bias and missing-data penalties.** WOLD and Concepticon both reflect fieldwork word lists, giving nature and body parts 40% of the score. Weight them 0.5 each (one cross-lingual signal). Crucially, roots absent from WOLD/Concepticon—like `farsa` (copy), `parpa` (test), and our five rotated hues—must be marked N/A and averaged over available columns, not scored 0, or the ranking will bury Nulsa's deliberate design probes.
- **Self-fulfilling Building score.** Counting compounds already in our lexicon rewards whichever roots editors happened to use earlier. Score Building primarily from fresh Part 2 translator compounds, or report lexicon vs. fresh counts separately.
- **The Irreplaceable antonym trap.** Showing only literal English (*"opposite of big"*) lets every antonym pair (`mawa`/`lata`, `karma`/`ralpa`, `fansa`/`kara`) score 0% irreplaceable—even though you cannot delete both ends, and a 4-syllable opposite can still fail in speech. Test compounds **inside a sentence**, and flag symmetric antonym pairs so neither is fooled into looking expendable.

**What would fool us:** Seeing `sakwa` (sun) and `rama` (stone) outrank `fata` (promise), `tarsa` (opposite), and the five hue words and concluding those probes were mistakes. Plotting all WOLD scores is smart—it will likely show a smooth slope with no cliff, proving "core" is a design budget rather than a natural boundary.

## 3. What to do with the result

- **Low-ranking published roots:** **Publish the rank and mark them "not taught first"**—do **not** retire them. Published roots are a stability contract across existing texts and experiments, and we have 67 free slots plus a 5,985-shape reserve. Splitting the lexicon into a core ~150 taught first and an extended tier gives learners simplicity without breaking published words.
- **Missing meanings:** **Wait for the owner before freezing new roots.** The brief says to prefer what is easy to undo while the owner is away. Running the ranking, completeness test, and compound reader tests is reversible; publishing new roots is not. Prepare a vetted shortlist of candidates that pass all three root-rule tests so the owner can approve them in one step.

## 4. Is the completeness test sound?

Good design—mixing syntax stress-tests with everyday sentences and cross-family round-trip judging—with three traps that would make the score meaningless:

1. **Paraphrase gaming.** If a translator renders *salt* as "sea stone" and a generous judge marks the guessed round-trip "same", vocabulary gaps disappear. Require translators to flag every workaround and score context-guessed workarounds as *missing word*, not *same*.
2. **Tatoeba repetition.** The most-translated Tatoeba sentences skew heavily toward short greetings and near-duplicate templates. Deduplicate patterns and stratify by sentence length and clause depth.
3. **Intentional omissions vs. real missing grammar.** Gary Shannon's 218 syntax cases test tense, plural, and passive voice, which Nulsa omits by design. Split *missing grammar* into *intentional omission* vs. *unintended gap*, and calibrate the judge (from a third model family) on 20 known-bad pairs.

## 5. The translator

- **Scope:** Right on target. Static, deterministic, zero-cost, reversible, and honest.
- **Must refuse:** Any unknown word (naming it, never silently guessing), English attachment or scope ambiguities (*"saw the man with a telescope"*, *"every child didn't read a book"*), idioms, and unsupported clause structures. Always surface dropped English features (tense, plural, *the/a*) in the plain-English readback.
- **Most delightful:** Live interactive toggles for what English hides—type *"Every child reads a book"* and press buttons for source (`or`/`er`/`ur`/`ar`) and choice (`ol`/`il`), watching the Nulsa, seals, audio, and plain-English readback update live.
- **Most embarrassing:** Silently mistranslating a simple everyday sentence (e.g., turning *"I don't know if it's raining"* into a broken `an` clause instead of `ak or mafa`, or mis-binding `h-` for *"he/she"*), or failing on any of the site's own showcase sentences.

## 6. Scores

- **Part 1 (Ranking the roots):** **7.5 / 10** — Strong multi-signal concept and WOLD curve; fix fieldwork weighting, N/A handling, and the antonym trap.
- **Part 2 (Completeness test):** **8 / 10** — Solid dual corpus and cross-family judging; tighten Tatoeba sampling, paraphrase scoring, and intentional-omission tagging.
- **Part 3 (Browser translator):** **9 / 10** — Ideal reversible scope that turns Nulsa's core thesis into an interactive tool.

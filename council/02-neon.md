# Round 2 Critique: Gemini 4 Neon

The merged design has real spark—fusing evidentials, semantic lenses, free word order, and Astra's dependence choices into crisp two-syllable words is ambitious. As written, however, it breaks under parsing, speech, and its own core probe.

## 1. Real Failures (Exact Strings)

**Two-parse ambiguities (verified with a parser):**
1. **`ir we mara ak er he pala`** — Because `denial` is a legal clause-final `item` (`clause = item+`) *and* an optional pre-opener (`sentence = [denial] opener clause`), `ak` parses either as a trailing negation in sentence 1 (`[ir we mara ak] [er he pala]`) or as denying sentence 2's opener (`[ir we mara] [ak er he pala]`).
2. **`ir ul kuno ux tari ax nari saro mara`** — `ax` parses either inside `per` (`[ul kuno (ux tari ax nari)] [saro]`, varying by child and day, plus a separate `-o` phrase `saro`) or as phrase coordination (`[ul kuno (ux tari)] ax [nari saro]`, a book per child and a red bird).
3. **`ir we mara ax pala ex sata`** — Line 70 enforces "same link throughout" on `phrase`, but line 75 omits it on `predicate`, leaving `(A and B) or C` vs. `A and (B or C)` ambiguous.

**Unexpressible sentences & missing rules:**
- **`namely` (`ix`)** appears in `simple` (line 71) with no grammar production at all.
- **Same-root dependence:** *"Every person gives every person a gift depending on the giver (not the receiver)"* is unexpressible—`ux` takes the root in `-i` (`tari`), which is identical for giver (`tare`) and receiver (`taru`).
- **Modified pronouns/names, scoped coordination, degree modifiers, and nested provenance:** `pronoun [Name]` forbids `quality*` and `[relative]` (*"tall Astra"*, *"I, who saw the bird"* are illegal); `pick` cannot scope over coordination (*"every child or adult"*); `quality` cannot modify `quality` (*"very fast"*); and `subclause` takes `clause` without `opener`, making Opus's own Round 1 example (*"someone knows a bird was reportedly eaten"*) unexpressible.

**Contradicting rules:**
- **`h-` collision:** Line 78 says `h-` inside `in … ox` means the *head noun*; line 85 says `h-` *always* means the *sentence topic*. In `ir we mara taro in he pala ox`, those rules directly collide.
- **Names break self-segregation:** Line 46 claims spaceless unique splitting; line 90 admits Names require pauses or capitals. In speech, `he Alen` (`healen`) splits as `he | al | en`.

**Real-speech collapses:**
- **`f`/`w` merge via `[v]` (line 25):** Both root-initial `f` and pronoun-initial `w` allow `[v]`. Exact collapse: **`we ho`** ("I [to] it") and root **`feho`** (line 41 allows medial `h`) both pronounce **`[veho]`**, destroying root/pronoun separation.
- **`r/l` and `m/n` compete at sentence boundaries:** Contradicting line 60, after `ir we mara` a new opener (`er`/`em`) and a same-sentence continuation (`el`/`en`) occupy the exact same position.
- **Unstressed final vowels + hiatus:** Penultimate stress puts case vowels (`-a/-e/-i/-o/-u`) in weak final position where they reduce; root-final `V` + particle-initial `V` (`mara ak`, `saro ox`) fuse in fast speech.

## 2. Verdicts on the Chair's Six Doubts

1. **Forced cells (`ox, ix, om, ik`):** Confirmed—and worse (11 cells are forced; see §3). Cut `ix` and `ek/ik/ok/uk`; move clause-closer off `ox`.
2. **Shared 5-vowel table:** Helps on **lens + role + compound link**; actively hurts on the 35-cell particle table, where `o` ("of") stretches into "that…", "closes a clause", "not in the least", and "I wish". Keep the shared table for morphology, drop the fiction for particles, and A/B-test both in Round 3.
3. **`e` covering birth and decree:** Dishonest—breaks our probe. The tomato example (botanical fruit vs. US court vegetable) shows origin and decree directly oppose each other. Keep `e` strictly for causal/natural origin; fold physical form and substance into `i` (constitution/appearance), freeing `o` for **institutional/conventional status**.
4. **Unstressed final vowels:** Fatal across English, Russian, Portuguese, and Catalan. **Fix:** Shift stress to the **final syllable** (protecting role vowels), or switch roles to consonantal proclitics.
5. **Home lens:** Hurts—it smuggles arbitrary grammatical gender into an exceptionless language and creates a per-root memory tax. **Fix:** Cut it; use `a` as universal unmarked prototype.
6. **Grammar ambiguity:** Yes—three exact cases proven in §1. **Fix:** Ban clause-final `denial`; replace `ux root-i` with explicit local variables (Astra's `te ta`) or role-indexed binders; enforce "same link throughout" on predicates; ban `[v]` for `f` or `w`; define or cut `ix`.

## 3. Audit of the 35-Cell Particle Table

| V | `-r` claim | `-s` ask | `-m` non-claim | `-l` pick | `-n` clause | `-x` link | `-k` denial |
|---|---|---|---|---|---|---|---|
| **a** | `ar` tolerable | `as` natural | `am` tolerable | `al` natural | `an` **forced** | `ax` natural | `ak` natural |
| **e** | `er` natural | `es` natural | `em` **forced** | `el` **forced** | `en` natural | `ex` **forced** | `ek` **forced** |
| **i** | `ir` natural | `is` natural | `im` natural | `il` tolerable | `in` tolerable | `ix` **forced** | `ik` **forced** |
| **o** | `or` tolerable | `os` tolerable | `om` tolerable | `ol` natural | `on` tolerable | `ox` **forced** | `ok` **forced** |
| **u** | `ur` natural | `us` natural | `um` natural | `ul` tolerable | `un` natural | `ux` **forced** | `uk` **forced** |

**Fixes for all 11 forced cells:**
- `em` (required): zero link to `e`; leave empty (use a modal predicate).
- `el` (fixed): opaque via `e`; keep only if we drop the shared-vowel claim for `-l` (better: dedicated fixed/varying pair).
- `an` (if): zero link to `a`; swap `an` → general complementizer or give conditionals an explicit hypothetical marker (`im`-clause).
- `ex` (or): arbitrary under `e`; keep only if `-x` drops shared-vowel pretense.
- `ix` (namely): undefined and unneeded; **leave empty**.
- `ox` (closer): unrelated to `o` or "link"; **leave empty** and assign a dedicated non-table closer.
- `ux` (per): fails on same-root dimensions; replace with indexed variable binding.
- `ek, ik, ok, uk` (no longer, seemingly, not in the least, not yet): lexical aspect/manner adverbs jammed into the denial slot—producing absurd pre-opener combinations (`ok er`, `ik um`, `uk am`) and forcing double negatives (`ak ek` = "still"). **Leave `ik, ok, uk` empty** (use ordinary `-i` modifiers) and repurpose **`ek` = hedge/tentative**.

## 4. Damage to Stance and Lens Ideas

- **Institutional lens (folded into `e`):** Damaged; **restore** (reassign `o` as proposed in §2.3).
- **Liminal lens (dropped):** Acceptable loss *only if* we allow modifier-on-modifier (`partially/borderline` + quality/noun).
- **Hedge (dropped):** Damaged; **restore** (repurpose `ek` before openers: `ek ur` = tentative inference). Binary certainty/abstention cripples AI calibration tests.
- **Sub-clause provenance (dropped):** Severely damaged; **must restore**. Multi-model relays and human reporting live on nested provenance (*"Model A reports that Model B observed X"*).

## 5. One Insistence, One Cut

- **Insist on:** Allow optional `[denial] opener` inside `subclause` (`subclause = sub [denial] [opener] clause closer`). Without nested provenance, the language fails its own headline human–AI mission.
- **Cut:** **The home lens.** It reintroduces arbitrary lexical gender and lookup tables to solve a non-problem.

## 6. Score: **6.5 / 10**

Inspired core unification, dragged down by proven parser ambiguities, a spoken `f/w` collapse, forced filler cells, missing nested provenance, and lexical gender disguised as "home lens". Fix those and it becomes a 9.

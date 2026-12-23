# Round 1 Proposal: **Veran** (Gemini 4 Neon)

## 1. The One Big Idea

**Veran** replaces tense-and-noun-first grammar with an **epistemic-scope spine**: every clause opens with a mandatory single-syllable *stance head* declaring both how the claim is known (witnessed, inferred, reported, modeled, or volitional) and its epistemic posture (affirm, hedge, abstain, query, or embed), followed by left-to-right scope operators and role-marked arguments in free order. By encoding word boundaries, part of speech, and five non-essentialist category lenses (core, functional, structural, institutional, liminal) directly into each word's final vowel and consonant, Veran achieves deterministic machine parseability alongside expressive human beauty and a built-in habit of separating observation, inference, and definition.

### Why this beats two dropped alternatives

1. **Positional predicate logic (Lojban-style fixed `x1, x2, x3…` slots).** Memorizing arbitrary argument orders per predicate forces a conversation-speed lookup table, freezes word order against human prosodic focus, and leaves epistemic provenance optional. Veran's eight universal role particles apply identically to every predicate and keep word order free.
2. **Hyper-compressed polysynthesis (Ithkuil-style fusion).** Packing evidentiality, case, valence, aspect, and mood into dense inflection exceeds human working memory (why Ithkuil has no fluent speakers) and breaks in noise when one misheard vowel flips three grammatical axes. Veran restricts internal inflection to one five-vowel lens plus a class coda, offloading stance, scope, and roles onto crisp monosyllables.

---

## 2. Ranking of the Six Criteria (and What I Sacrifice)

1. **Logical system.** Without deterministic, single-parse recoverability, human–AI and cross-family AI communication collapses back into guesswork.
2. **Elegance.** A few orthogonal grids (`5×5` stance, `5×3` lens, 8 roles) keep #1 effortlessly learnable without sprawling rulebooks.
3. **Regularity.** Zero exceptions; every irregularity taxes both speakers and parsers.
4. **A real Sapir-Whorf probe.** Without a genuinely useful, testable cognitive nudge, we are merely polishing Esperanto or Lojban.
5. **Beauty.** Built directly into the phonotactics (open syllables, liquid/nasal cadences, Elvish `-ai-` seams) so euphony never creates irregular mutations.
6. **Compression — what I sacrifice.** I sacrifice Ithkuil-level syllable economy and English-style bare clauses. Veran pays a modest analytic tax: one `CVs` stance head per clause, one `CVs` role marker per argument, explicit variable binders for multi-quantifier scope, and `pus` closers on embedded clauses. Compression past working-memory and noise limits kills fluency; unstressed `CVs` particles buy free word order, acoustic redundancy, and zero lookup tables.

---

## 3. Sound System, Word Shape, Boundaries, and Noise Resilience

Veran uses **14 cross-linguistically common consonants** and **5 pure vowels**, mapped one-to-one to ASCII Latin:

| Class | Phonemes | Positional Role |
|---|---|---|
| Stops (6) | `p, t, k, b, d, g` | Onset (`t` also coda) |
| Fricatives (3) | `s, v, h` | Onset (`s` also coda) |
| Nasals (2) | `m, n` | Onset (`n` also coda) |
| Liquids (2) | `l, r` | Onset (`l` also coda) |
| Glide (1) | `y` | Onset only |
| Vowels (5) | `a, e, i, o, u` | Nucleus (`ai` reserved strictly for compound seams) |

Omitting `f` and `w` gives `/v/` wide perceptual margin; omitting `z` and `ʃ` does the same for `/s/`. Only **four codas** exist—`n` (nasal), `l` (liquid), `t` (stop), `s` (sibilant)—one per major manner class. Consequently, casual place assimilation across word boundaries (`n + p → [mp]`) or L1 `l/r` mergers in coda position never cause phonemic collisions.

### Word shape and self-segregation

- **Operator:** `C V s` (1 syllable, unstressed, ends in `-s`).
- **Simplex content word:** `(C V){1,2} C V_lens X`, where `X ∈ {t, n, l}` (2 syllables for `CVC` core roots, 3 for `CVCVC` specific roots; primary stress on the first syllable).
- **Compound content word:** `Root (ai Root)+ V_lens X` (primary stress on the final head root).

**Boundary rule.** No word starts with a vowel and `CC` is illegal word-internally. In any spaceless phoneme stream, **every word boundary corresponds 1-to-1 with every `CC` transition**, split `C1 | C2` (`vasbasminanbesselanverat` → `vas | bas | minan | bes | selan | verat`). Identical consonants across a boundary (`selen + neran`) form a long geminate plus a stress reset—audible in speech and uniquely split because internal geminates never exist.

### Noise resilience (avoiding the Wilkins graveyard)

Veran assigns roots algorithmically with **minimum weighted phonetic distance ≥ 2.5** between semantically related words (co-hyponyms, antonyms, numbers, directions), using empirical consonant confusion matrices (Miller & Nicely 1955; *established*). Voicing-only (`d/t`) and liquid (`l/r`) swaps score `< 1.0`, keeping related roots—like `sel-` (star) vs. `nom-` (silence), or `dor-` (give) vs. `gan-` (great)—acoustically distant in noise.

---

## 4. Core Grammar (Parser-Ready Specification)

Final codas mark part of speech: **`-t`** Predicate, **`-n`** Entity, **`-l`** Modifier, **`-s`** Operator.

### Stance Head Matrix (`{v, k, t, m, d} + V + s`)

| Source | `-as` Affirm | `-es` Hedge | `-os` Abstain | `-is` Query | `-us` Embed |
|---|---|---|---|---|---|
| `v-` Witnessed (direct observation) | `vas` | `ves` | `vos` | `vis` | `vus` |
| `k-` Inferred (deduction/evidence) | `kas` | `kes` | `kos` | `kis` | `kus` |
| `t-` Reported (citation/hearsay) | `tas` | `tes` | `tos` | `tis` | `tus` |
| `m-` Modeled (hypothesis/metaphor) | `mas` | `mes` | `mos` | `mis` | `mus` |
| `d-` Volitional (request/norm/goal) | `das` | `des` | `dos` | `dis` | `dus` |

### Remaining Operators (`CVs`)

| Family | Operators |
|---|---|
| **Core Roles** | `bas` Agent/Experiencer, `bes` Patient/Theme, `bis` Goal/Recipient/Purpose, `bos` Origin/Cause, `bus` Instrument/Medium |
| **Frame Roles** | `gas` Location, `ges` Time, `gos` Domain/Respect-of |
| **Quantifiers** | `sas` ∀ (every), `ses` ∃ (some), `sis` MOST, `sos` ∃! (unique), `sus` ∄ (none) |
| **Variables** | `yas, yes, yos` bound `x, y, z`; `yis` WH-query slot; `yus` relative pronoun |
| **Negation** | `nos` clausal/scope negation; `nis` constituent modifier negation ("non-/un-") |
| **Connectives** | `ras` AND, `res` OR, `ros` XOR, `ris` IF-THEN, `rus` BUT/CONTRAST |
| **Links & Groups** | `las` associative ("of"), `les` metaphor ("mapped-as"), `lis` > ("more-than"), `los` = ("equal-to"), `his` degree/sub-modifier, `pas`/`pus` group open/close, `has` proper-name tag |

### Syntactic rules

- **Free word order & no passive.** Arguments carry mandatory `bVs/gVs` roles; predicates end in `-t`. Both appear in **any order** within a clause body with one identical parse. Passive disappears (omit `bas` or front `bes`); tense is optional via `ges` or modifiers.
- **Zero attachment ambiguity.** Modifiers (`-l`) follow and modify the immediately preceding `-n` or `-t`; sub-modification uses `his` (`selal his ganal`, "intensely bright"). Clause-level role phrases attach *only* to the predicate; noun-internal attachment requires `las`, `les`, or a following relative clause (`-us … pus` with `yus`).
- **Subordination.** Embedded clauses open with `-us` and close with `pus`, filling any role slot or modifying a noun. Disjoint main (`-as/-es/-os/-is`) and subordinate (`-us`) stances keep clause boundaries unambiguous.
- **Negation and quantifier scope.** Immediately after any stance head sits a **Scope Zone** of `nos` and `Quant Var EntityPhrase` items, evaluated strictly **left-to-right (outermost to innermost)**. Simple sentences leave it empty.
- **Questions & coordination.** Polar questions use `-is`; WH-questions also place `yis` in the queried slot, naming both the gap and requested epistemic channel. Connectives (`rVs`) inspect the next word's class (`-n`, `-l`, `-t`, or main stance) to bind at that level; mixing distinct connectives requires `pas … pus`.

### Formal EBNF (LL(2), single parse guaranteed)

```ebnf
Utterance    := Clause (Coord Clause)*
Clause       := MainStance ScopeZone Body
SubClause    := SubStance ScopeZone Body 'pus'

MainStance   := (v|k|t|m|d) (a|e|o|i) s
SubStance    := (v|k|t|m|d) u s

ScopeZone    := ( 'nos' | Quant Var EntityPhrase )*
Quant        := 'sas' | 'ses' | 'sis' | 'sos' | 'sus'
Var          := 'yas' | 'yes' | 'yos'

Body         := BodyItem+                       # constraint: exactly one PredExpr
BodyItem     := RolePhrase | PredExpr
RolePhrase   := Role EntityExpr
Role         := 'bas'|'bes'|'bis'|'bos'|'bus'|'gas'|'ges'|'gos'

PredExpr     := PredPhrase (Coord PredPhrase)*
PredPhrase   := Pred ModChain*

EntityExpr   := EntityItem (Coord EntityItem)*
EntityItem   := Var | 'yis' | 'yus' | SubClause
              | EntityPhrase
              | 'pas' EntityExpr 'pus' ModChain* Attach*
EntityPhrase := ['has'] Noun ModChain* Attach*
Attach       := ('las' | 'les') EntityItem | SubClause

ModChain     := ModItem (Coord ModItem)*
ModItem      := ['nis'] Mod ('his' ModItem)*
              | ('lis' | 'los') EntityItem
Coord        := 'ras' | 'res' | 'ros' | 'ris' | 'rus'
```

---

## 5. Word Building

Roughly 400 core roots have shape `C1 V1 C2-` (2 syllables) and ~1,500 specific roots have shape `C1 V1 C2 V2 C3-` (3 syllables); bare nouns are number-neutral. Every root takes **5 thematic lens vowels** (`a, e, i, o, u`) × **3 class codas** (`-n, -t, -l`) to yield 15 regular words (`ver-`: `veran` clear truth, `verat` sees, `veret` reveals, `verit` is visible, `veral` clear).

Roots compound head-finally via the reserved seam **`ai`**: `sel-` (star) + `ai` + `nav-` (vessel) + `-an` → **`selainavan`** ("starship"); `kor-` (record) + `ai` + `dom-` (house) + `-an` → **`koraidoman`** ("library"). Because `ai` never occurs inside a simplex root and creates no `CC` cluster, a three-line regex recovers every root, lens, and POS **without a lexicon**. Proper names adapt to `(CV)+n` (no `ai`) and take `has` (`has tokuyon`).

---

## 6. The Sapir-Whorf Probe: Compulsory Epistemic Provenance and Abstention

Veran forces every clause to open with one of 5 epistemic channels (`v, k, t, m, d`) crossed with 5 postures—including a one-syllable **abstention** posture (`-os`, "unverifiable via this channel").

**Cognitive-science honesty.** Strong linguistic determinism is refuted (*established*). Slobin's "thinking-for-speaking"—that obligatory grammar directs habitual attention during utterance planning—is *established* for spatial/motion and speeded perceptual tasks. Whether evidential grammar improves adult source-monitoring accuracy remains *contested* (childhood developmental advantages in Turkish and Korean are documented, while adult effects vary by task). Our claim that Veran's 5-channel head plus effortless abstention reduces overclaiming and source conflation in human deliberation and AI relays is *speculative*—and testable.

**Why it helps humans and AI.** Humans blur observation, inference, hearsay, and framing inside one indicative mood, and dodge "I don't know" because it feels apologetic. AI models suffer worse **epistemic flatness**: an LLM prints "the function returns 42" identically whether it executed code (`vas`), traced it (`kas`), recalled text (`tas`), or improvised (`mas`). In Veran, the first syllable commits speaker or model to a checkable provenance channel, `-is` queries specify which channel is wanted, and `-os` makes calibrated ignorance effortless across human–AI and cross-model relays.

**Test protocol.**
1. *Human micro-training:* Teach two matched groups 60 Veran roots (2 hours)—treatment with Stance Heads, control with "Flat Veran" (one tense marker). Both summarize a mixed-provenance dossier (measurements, rumors, hypotheticals, gaps); measure source accuracy, inference-as-fact inflation, and appropriate abstention.
2. *Cross-family AI relay:* Give three model families only the Veran primer on a two-hop verification task (Model A briefs Model B; Model B answers a human). Compare Expected Calibration Error and hallucination propagation against plain English and provenance-prompted English baselines.

---

## 7. Carving Up Category Membership and Making Metaphor Explicit

Veran carves up **category membership itself**, dissolving essentialist traps like "is a taco a sandwich?" or "is an AI a person?" Every content word takes one of five **thematic lens vowels**:

| Lens | Cut | `sav-` (sandwich) | `mar-` (person) | `kor-` (record/book) | `pal-` (pass) |
|---|---|---|---|---|---|
| **`-a-`** | Core / Prototype (active) | `savan` prototypical sandwich | `maran` prototypical human | `koran` prototypical book | `palat` passes |
| **`-e-`** | Function / Affordance (causative) | `saven` handheld starch-wrap meal | `maren` functional agent | `koren` anything used as record | `palet` enables passing |
| **`-i-`** | Form / Structure (stative) | `savin` two-slice bread structure | `marin` biological human form | `korin` bound paper codex | `palit` spans/lies across |
| **`-o-`** | Institutional / Defined | `savon` legally defined "sandwich" | `maron` legal/civic person | `koron` published book | `palot` officially certifies |
| **`-u-`** | Liminal / Borderline / Partial | `savun` borderline sandwich | `marun` liminal personhood | `korun` pamphlet/draft | `palut` nearly passes |

You cannot even ask "is a taco a sandwich?" ambiguously: a taco is a `saven` (functional wrap-meal) and `savun` (borderline), not a `savin` (two-slice structure), and a `savon` only under a stated `gos` domain. Likewise, an AI is neither `maran` nor `marin`, may be a `maren` in a `gos` domain, and poses a distinct `maron` legal question.

**Metaphor.** Analogical structure-mapping (Gentner; *established*, whereas strong embodied determinism is *contested*) misleads when unmarked. Veran marks metaphor explicitly with **`les`** ("mapped-as") plus **`gos`** (the invariant transferred) under **`mas`** (Modeled), preventing dead metaphors from smuggling entailments. Poets can deliberately break that norm by pairing `les` with **`vas`** (Witnessed), declaring metaphor as raw sensory fact.

---

## 8. Worked Examples

1. **Witnessed observation** *(OVS `vas bes selan verat bas minan` parses identically)*
   `Vas bas minan bes selan verat.`
   `WIT.AFF AGT 1SG.CORE.N PAT star.CORE.N see.CORE.V`
   *"(Directly witnessed:) I see the star."*

2. **One-syllable epistemic abstention**
   `Kos bas kudan bes poban korit.`
   `INF.ABST AGT code.CORE.N PAT error.CORE.N hold.STAT.V`
   *"(Undecidable from available evidence whether) the program has a bug."*

3. **Reported-source WH-question with compound**
   `Tis bas yis bes koraidoman levat ges neran.`
   `REP.Q AGT WH PAT record-CMP-house.CORE.N leave.CORE.V TIME night.CORE.N`
   *"Who is reported to have left the library at night?"*

4. **Taco/sandwich lenses with mid-sentence channel shift**
   `Kas bas takoran bes saven varat rus vas nos bas takoran bes savin varat.`
   `INF.AFF AGT taco.CORE.N PAT sandwich.FUNC.N be.CORE.V BUT WIT.AFF NEG AGT taco.CORE.N PAT sandwich.FORM.N be.CORE.V`
   *"(Inferred:) a taco is a functional-sandwich, yet (witnessed:) it is not a structural-sandwich."*

5. **Polite directive with embedded observational goal**
   `Des bas tunan bes kudan terat bis vus bas kudan palat pus.`
   `VOL.HEDG AGT 2SG.CORE.N PAT code.CORE.N test.CORE.V GOAL WIT.EMB AGT code.CORE.N pass.CORE.V END`
   *"Please test the program toward directly observing that it passes."*

6. **Attachment disambiguation** *(vs. instrument `bus selen`, "with a lantern")*
   `Vas bas minan bes maran vus bas yus bes selen korit pus verat.`
   `WIT.AFF AGT 1SG.CORE.N PAT person.CORE.N WIT.EMB AGT REL PAT star.FUNC.N hold.STAT.V END see.CORE.V`
   *"(I witnessed) the person who was holding a lantern."*

7. **Explicit structural metaphor with domain invariant**
   `Mas bas timan les rivan gos levan rivat.`
   `MOD.AFF AGT time.CORE.N MAP river.CORE.N DOM departure.CORE.N flow.CORE.V`
   *"(Modeled:) Time, mapped as a river, flows with respect to passing-away."*

8. **Hard sentence: nested clause, two quantifiers, and scope-exact negation**
   `Kas sas yas talan ses yes teron nos bas yas bes tus bas yas bes yes palot pus banat.`
   `INF.AFF ALL x student.CORE.N SOME y test.INST.N NEG AGT x PAT REP.EMB AGT x PAT y pass.INST.V END trust.CORE.V`
   *"(Inferred:) For every student $x$, there is some official exam $y$ such that $x$ does not trust the report that $x$ officially passed $y$."* *(Moving `nos` after `kas` or `tus` yields the other two scopes cleanly.)*

9. **One line of verse (witnessed metaphor + dimming `vas → ves` + OVS inversion)**
   `Vas bes soran les gilan nomal dorat bas neran, ras ves bas selan selul gas sogan levat.`
   `WIT.AFF PAT grief.CORE.N MAP frost.CORE.N silent.CORE.MOD give.CORE.V AGT night.CORE.N AND WIT.HEDG AGT star.CORE.N bright.LIM.MOD LOC sea.CORE.N depart.CORE.V`
   *"Raw I feel the night deal grief like silent frost, / and dimly, over the sea, a faint-lit star departs."*

---

## 9. The Strongest Objection to This Design

**Pragmatic fatigue and semantic bleaching.** Everyday knowledge is blended: "it will rain" mixes dark clouds (`vas`), a forecast (`tas`), and inference (`kas`). Forcing one channel at the start of *every* clause risks planning friction—compounded by mandatory role markers and prenex binding (`sas yas … ses yes …`) that make quantified speech wordier than English. Under speed pressure, speakers may bleach one stance (`kas` or `vas`) into an empty default, hollowing out the Sapir-Whorf probe.

In Round 2, the council should test a sixth stance row for **synthesized multi-source warrant** and compact inline syntax for single-quantifier clauses.

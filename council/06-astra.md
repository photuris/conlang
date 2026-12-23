# Astra · Final review

## Errors and fixes

1. **Dependence checks leak through apposition.** The grammar requires “exactly one `al` word in the same clause” for each key. The checker accepts `ar al parne ix il narye ox karyo sanya.` There is no `al karyo`. Traverse nouns under `ix` within the current stretch. Also reject `ar al kani ux al parne ol karyo ox parne nara.` It marks the book both fixed and per child. Allow `ox` only on `il`.

2. **The handoff blames a bug for itself.** In `ur ol makonkalte ho taha.`, the first noun is the bug. The topic rule binds `ho` to it. For “I reason that one particular bug causes it,” name the failed event explicitly. `ur ol makonkalte taha on ul parpe ak fansi lapa.` passes. Also change “You can see that I behave like something thinking” to “I observe myself behaving like a thinker.” The speaker supplies `or`.

3. **“`ok` is unused on purpose.”** Both `or ok mafa.` and `ok or mafa.` pass. Enumerate the four denials wherever the parser tests for final `k`. Also, `or we. marko parta.` passes despite the mandatory pause. Check each punctuated segment separately.

4. **“Denying them gives” still and already.** Suppose it never rained. Then “it stopped raining” is false, yet denying that doesn’t imply continued rain. Make prior rain a presupposition that survives negation, or define both combinations as idioms.

5. **“8,474 legal sentences.”** I reran the enumeration. All 8,474 token sequences had one parse. Of those, 8,052 passed `problems()` and 7,759 also contained exactly one sentence. Report all three counts. The merger simulation flips particle codas only and skips 550 inputs. State those limits.

6. **“Correct sentences”** measures parser acceptance. Rename it “Messages passing the checker.” Replace the README’s “Models can learn it from the primer and understand each other in it” with the actual result. Given the primer and lexicon, three language-model pairs scored a combined 70/72 on set B multiple choice. On set A, Luna fell from 4/12 to 3/12 valid messages after revision. In the separate categorization test, language models agreed less by respect (78%) than on plain judgments (88%).

7. **“English cannot be the reason.”** Rotating a color wheel cannot exclude English category effects. Compare matched shade pairs before and after training against a control group with different boundaries.

8. **My dissent** is recorded accurately. Design’s “a warning that she’ll be moved” repeats the very error I flagged. Say “permission to move her.” Include demonstratives and pronoun exceptions in the description of compulsory choices.

## Score

7/10. The project checks passed, including 503 tests. Human comprehension remains untested.

## Decision

**Don't sign.** The checker accepts a dependence key with no referent, and the worked handoff silently changes what caused what. Both undermine the central promise to machine readers.

## Re-review

**8.5/10. Sign.** The revised checker rejects my invalid keys, fixed picks with `ox`, both uses of `ok` and the broken sentence boundary. I tried nested `ix`, repeated heads, linked settings, relative clauses and denials. The keys stayed in scope. The handoff now names the failed test. My dissent is fair. The remaining corrections affect examples and reporting. The first draft’s dependence rule works in the cases I tested.

### Corrections

- The primer glosses `il el fasko` as “some water, not always the same.” That requires variation. In `ar al parne il el fasko narsa.`, every child may drink the same amount. Say “some water, possibly the same amount for all.”
- “One `-a` word per clause” contradicts `ur al narye kanka ax talontaya.` Teach one predicate group. Exempt particles from “Stress the last vowel of every word.”
- “Another legal sentence” overstates the merger simulation. The 66 and 144 count alternative parses. Of 2,450 inputs, 547 failed additional rules. Applying `problems()` to originals and alternatives left 1,903 inputs with 42 collisions with pauses and 98 without. I reproduced both counts independently.

### Next iteration

Specify whether bare pronouns establish topics. Front the bug to remove doubt in `uk or makonkalto we parta. um ho ye nanya.` Test whether people interpret `il` as permission. All 516 tests passed. Human comprehension remains untested.

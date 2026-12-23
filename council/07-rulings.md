# Round 5 rulings

Scores: Neon 8.5/10, signed. Astra 7/10, did not sign. After the fixes below, Astra re-reviewed at 8.5/10 and signed.

Both reviews were right about the defects below, and all are fixed. Each checker fix has a test.

| Found by | Defect | Fix |
| --- | --- | --- |
| Astra | `ox` could point at a word that never had `al`, through `ix` | Nouns after `ix` are checked |
| Astra | `ol … ox` said "fixed" and "varies" at once | Only `il` takes `ox` |
| Astra | The handoff text said a bug caused itself | Rewritten, naming what the bug causes |
| Astra | `ok` was accepted, and a sentence could run across a full stop | Both refused |
| Astra | "Still" and "already" did not follow from plain negation | Stated as background that denial leaves standing |
| Astra | "Correct sentences", "English cannot be the reason", "a warning that she'll be moved" | Reworded |
| Neon | Mixed `ax` and `ex` between qualities | Refused |
| Neon | Linked qualities and settings confused the `al` check | Fixed |
| Neon | The butterfly text used the speaker's own `ir` for someone else's mind | Retold in the first person |
| Neon | `il` with no `al` near it was undefined | Defined as "some one" |
| Neon | Its hedge dissent was missing | Added to the design notes |

**Not changed.** Neon notes that a denial after the predicate still denies the predicate, so "I saw it, not because he left" cannot be one sentence. That is the cost of a rule with no exceptions. The grammar now says so and shows the two-sentence form.

## Added after the council: stress

Decided on 2026-12-23 by the project's owner after listening to samples. Astra and Neon have not reviewed it.

- Speech keeps the last-vowel stress from `03-decisions.md`.
- Pronouns become light. Stressing them put beats side by side.
- Song and verse may stress the vowel before the last.

The owner first compared `ranko-final-stress.wav` with `ranko-early-stress.wav`, in which pronouns are stressed, and found the first "alien" and the second "natural". After hearing the `-light-pronouns` samples, the owner said "it sounds much better" and accepted the three points above.

# Round 6 rulings

Scores for the draft with the new stress rule: Astra 8.5/10, signed. Neon 9/10, signed. Each wrote without seeing the other's review.

| Found by | Defect | Fix |
| --- | --- | --- |
| Both | The speech tool crashed on a name with no written vowel | It now says why it cannot stress the name |
| Both | It moved the stress of names in verse, against the grammar | Names keep one stress. The tool still has to guess it, as the last vowel |
| Both | "Two stresses never collide" is false beside a name | Limited to Nulsa words |
| Both | Sentences with two pronouns in `-a` were not covered | Every one of them is stressed |
| Astra | Mixing the two patterns in a line can also collide | One pattern per line |
| Astra | "Nothing longer" in the primer was loose | Reworded |
| Astra | The example extractor missed second sentences on a line, so three were neither tested nor counted | All are now tested, and the count was redone |
| Astra | "Sounds more natural" was one listener's view | Attributed |
| Neon | `il el fasko`, "possibly the same amount for all", reads like `ol` | "Which may or may not differ from child to child", which also keeps Astra's round 5 point that `il` does not require a difference |

Both confirmed the fixes and signed at 9/10. With Opus, that makes draft 1 unanimous.

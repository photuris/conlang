# Closing Round: Gemini 4 Neon

## Checker fixes

My `ak or ha.` leak and Opus's `or ak ol karyo.` leak both hold (now properly refused), and two denials making a yes (`or ak uk ha.`) works cleanly.

**One subtle `take_back()` bug (`src/conlang/grammar.py:316–318`, mirrored in `nulsa.mjs`):**
`ar al parne il karyo ox parne ak nara. as ol karyo? or ak ol karyo. ar rafe.` **passes `[0]`**, letting `ar rafe.` strand `ox parne`! Because `take_back()` appends the restored `il karyo ox parne` at the *end* of `said` (past `ak`), `said` already fails `clause_problems(said)`, so `if p not in old` suppresses the stranded `ox parne` error on `ar rafe.`. **Fix:** Restore pieces in place via `complete()` (or preserve `before`'s order) rather than appending past `ak`.

## New words & docs

No objections—Experiment 9 vindicated `sasta` (*wait*), `tanunranka` (*shovel*), `salsunranka` (*foot*), `ralpanmafa` (*snow*), `rawunpanta` (*window*), and `nartonnansa` (*thunder*). `docs/primer.md` and `docs/words.md` read clearly and honestly.

## Verdict

**Score: 9.5 / 10.** **Signature stands** once the two-line `take_back()` ordering fix lands.

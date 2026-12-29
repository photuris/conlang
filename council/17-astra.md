# Astra’s final review

## 8/10. I withhold my signature pending two checker fixes

Both original blockers are gone. I reran the two-setting dialogue in both orders, the equivalent full sentence, `ak or ha`, `or ak ha` and rejection after two short questions. Python and the browser module agree. Both also accept these two errors.

1. `ar parne ol karyo nara. as lalo? or ak uk ha. ar al parne.` A particular book. A song? Already! Every child. The last reply inherits bare `lalo` and needs a choice. Change “already” to “yes” and both checkers correctly refuse it. Any string of denials on bare `ha` currently restores the book. Limit rollback to a genuine negative answer. See `docs/grammar.md:142`, `src/conlang/grammar.py:301`, `site/src/js/nulsa.mjs:441`.
2. `ar we al kani ux il karyo ox kani nara. as xi tampi ux? ar rati ux.` Asking “when?” lets night replace day while the old “per day” survives. Omit the question and both checkers demand clarification. An intervening `xi` mustn't exempt a new time from checking the earlier `al`. Require a full sentence if the distinction is uncertain. See `docs/grammar.md:158`, `src/conlang/grammar.py:372`, `site/src/js/nulsa.mjs:396`.

## Roots

Accept `nasta`, `rarma` and `nafa`. Flag two pairs under the project's consonant-cluster distance rule. In triage `or wi rarti ranko sarka.` says my right hand hurts. Substitute `ralpi` and my cold hand hurts. On stage `or he lalti masa.` means speaking with dignity, `or he larpi masa.` pretending to speak. These merit listener tests. I tested forms, not listeners.

## Copy

- `docs/texts.md:22` asks when the child was sick. Add `mali` before `marpa` on line 21 for onset. At line 27 use `am we ha.` Borrowed `ye` still points to the person originally addressed, but an explicit “I” makes the commitment clear.
- `docs/grammar.md:198` leaves the object open. Use `or parne ul marko parta. or ak paste.` for “Only the child saw this bird.”
- `docs/words.md:121` gives only “dirty”. A dirty hand is `nafontarsi ranko`.
- `site/src/index.html:88` overpromises. “Keep the opener. You can leave out the action and repeat just the part you missed.” At `site/src/js/home.mjs:320` specify the **main** predicate. `or en mafa.` contains an inner one.

**Dissent to print.** Shame can accompany guilt, fear can misjudge danger, and a lack of wonder can be contentment. Teach those compounds as conventions.

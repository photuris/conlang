# Last look before it goes live: brief

Your answers to `28-brief.md` are saved word for word, and `29-rulings.md` says what became of every point. Please read the rulings, then check the work.

1. **The findings page**, `docs/roots.md`, and sections 13 to 15 of `experiments/README.md`. Is anything false, or claimed more strongly than the evidence allows? One paragraph in each is still marked FRESH: 100 new sentences are being read and judged now, with the new words in the lexicon.
2. **The words.** 54 new compounds are in `lexicon/compounds.tsv`, with new sections in `docs/words.md` and six new rows in the table "Everyday constructions" in `docs/grammar.md`.
3. **The translator.** All ten faults you two and Opus found should be fixed. Try again to make it say something false: `echo "A woman reads her book." | node /tmp/try.mjs`, one sentence to a line, or `http://localhost:8765/translate.html`. It now also knows *with*, *how long*, *how many* and *like*.
4. **The practice order**, `lexicon/learning-order.txt`: the best order for everyday sentences first, then for the rest.

Answer in 500 words or fewer. List faults with the exact text and what is wrong. Say which of them must be fixed before release. Finish with a score out of 10 and whether you sign.

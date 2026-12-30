# Say it without the root

Nulsa is a constructed language with 230 roots. For each root we want to know whether the language could do without it. Read `docs/words.md` and `docs/grammar.md`, and use `docs/lexicon.md` as the word list. Do not open `council/` or any other file in `experiments/`. Do not start other agents.

For every root in the input file, write the **best** stand-in you can: a compound or a short phrase that a newcomer is most likely to understand, built only from the **other** published roots.

- The root itself may not appear anywhere in the stand-in, with any vowels.
- Try hard. Picture a listener who has never heard your phrase. Prefer a picture that points to one thing over a definition that fits many.
- "Opposite of" (`tarsa`) is allowed where the opposite is itself a root.
- If nothing works, still give your best attempt.

**Output.** Write one tab-separated file with the header `root	standin	literal	loses` and one row per root, in the same order.

- `standin`: the Nulsa, in its dictionary form, such as `lankontarsa`.
- `literal`: what the parts say in plain English, word for word and with no hint of the answer, such as `opposite of long`. Someone will be asked to guess the meaning from this line alone. Never use the root's own English meaning, a synonym of it or a word made from it.
- `loses`: in a few words, what the stand-in gets wrong or leaves out. Empty if nothing.

When you have finished, run `uv run python experiments/root_worth.py standins YOUR_FILE` and correct every row it complains about. Repeat until it prints `ok`.

Your final message should be one line: how many stand-ins you think a newcomer would understand.

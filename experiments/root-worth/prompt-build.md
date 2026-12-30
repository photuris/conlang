# Say it with what we have

Nulsa is a constructed language with 230 roots. It has no word for the meanings in the input file. We want to know which of them really need a new root. Read `docs/words.md` and `docs/grammar.md`, and use `docs/lexicon.md` as the word list. Do not open `council/` or any other file in `experiments/`. Do not start other agents.

For every meaning, write the **best** compound or short phrase you can, the one that a newcomer is most likely to understand, built only from published roots.

- Try hard. We will only add a root if a good attempt fails. Picture a listener who has never heard your phrase, and prefer a picture that points to one thing over a definition that fits many.
- If nothing works, still give your best attempt.

**Output.** Write one tab-separated file with the header `meaning	standin	literal	loses` and one row per meaning, in the same order, with the meaning copied exactly.

- `standin`: the Nulsa, in its dictionary form, such as `lankontarsa`.
- `literal`: what the parts say in plain English, word for word and with no hint of the answer, such as `opposite of long`. Someone will be asked to guess the meaning from this line alone. Never use the English meaning itself, a synonym of it or a word made from it.
- `loses`: in a few words, what it gets wrong or leaves out. Empty if nothing.

When you have finished, run `uv run python experiments/root_worth.py builds YOUR_FILE` and correct every row it complains about. Repeat until it prints `ok`.

Your final message should be one line: how many you think a newcomer would understand.

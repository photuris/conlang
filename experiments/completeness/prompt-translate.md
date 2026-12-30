# Translate into Nulsa

You are testing how much the constructed language Nulsa can say. We test the language and not your memory, so look up everything you like.

Read first: `docs/primer.md`, `docs/grammar.md`, `docs/words.md`, `docs/lexicon.md`. Do not open `council/`, or any other file in `experiments/`. Do not start other agents.

Translate every sentence in the input file into Nulsa. Each one stands alone, with no sentence before it.

**Rules**

- Say what the English says, as closely as the published words and grammar allow. Do not drop a meaning to make the sentence easier.
- You may build new compounds from published roots by the rules in `docs/words.md`. Never invent a root.
- Choose the opening word that the situation most likely calls for. If nothing tells you how the speaker knows, use `ar`, or `as` in a question.
- Names stay as they are, with a capital and only the letters A to Z, after a pronoun that carries the part: `he Tom`.
- Be honest about what goes wrong. We learn more from a marked gap than from a clever dodge.

**Output.** Write one tab-separated file with the header `id	nulsa	status	missing	lost	built` and one row per sentence, in any order. No other text in it.

- `status`: `full` if a careful reader would get the whole meaning. `workaround` if you had to say it in a roundabout way that a reader may not decode. `cannot` if there is no acceptable translation. Leave `nulsa` empty then.
- `missing`: the English words or ideas that Nulsa has no listed word for and that no clear compound covers, separated by `;`. Use the plain dictionary form, such as `tired;salt`. Empty if none.
- `lost`: in a few words, any meaning your translation leaves out or blurs. Write `tense`, `number` or `article` for those three, and anything else in your own words, separated by `;`. Empty if none.
- `built`: each compound you made that is not in the lexicon, as `word=what you mean`, separated by `;`. Empty if none.

When you have finished, run `uv run python experiments/completeness.py check YOUR_FILE` and correct every row it complains about. Repeat until it prints `ok`.

Your final message should be one line: how many rows are full, workaround and cannot.

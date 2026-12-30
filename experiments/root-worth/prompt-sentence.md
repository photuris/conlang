# What does this word mean?

You will read short sentences in the constructed language Nulsa. Most hold a word that is not in its lexicon yet, built from parts that are.

Read first: `docs/primer.md`, `docs/words.md`, `docs/lexicon.md`. Do not open `council/`, `lexicon/`, `site/` or any other file in `experiments/`. Do not start other agents.

**Output.** Write one tab-separated file with the header `key	english	word` and one row per sentence, in the same order. No other text in it.

- `english`: what the whole sentence says, in natural English.
- `word`: if the input names a word, the one everyday English word or short set phrase that it most likely stands for. Take the parts apart, then say what a speaker would most likely mean. Do not write the literal parts. Leave it empty if the input names no word.

Each sentence stands alone. Always give your best guess.

Your final message should be one line: how many rows you wrote.

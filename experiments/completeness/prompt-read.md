# Read Nulsa

You will read sentences in the constructed language Nulsa and say in English what they mean.

Read first: `docs/primer.md`, `docs/grammar.md`, `docs/words.md`, `docs/lexicon.md`. Do not open `council/`, or any other file in `experiments/`. Do not look for the English originals and do not start other agents.

Each sentence stands alone, with no sentence before it. Some hold compounds that are not in the lexicon. Work those out from their parts.

**Output.** Write one tab-separated file with the header `id	english	unsure` and one row per sentence. No other text in it.

- `english`: natural English for what the Nulsa says, as exactly as you can. Say only what is there. If tense or number is not said, pick the most natural English and do not comment. Say how the speaker knows only when it is not `ar` or `as`, in brackets, such as `(I saw it)`.
- `unsure`: each word or part whose meaning you had to guess, with the guess, separated by `;`. Empty if none.

Do not guess what an English original might have been. If a phrase is odd when read literally, give the literal meaning.

Your final message should be one line: how many rows you wrote.

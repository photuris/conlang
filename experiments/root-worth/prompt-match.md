# Did they get it?

In a guessing game, one person describes a word and another guesses it. Each line of the input file has the word that was meant and the guess. Say whether the guess counts.

- `yes`: the guess means the same thing or nearly the same, so the two would understand each other in everyday talk. "Path" for "road", "error" for "mistake", "joyful" for "joy".
- `no`: they would be talking about different things, even if related. "Sunset" for "sun", "vehicle" for "boat", "sick" for "pain".

If the word that was meant lists several meanings, a match with any of them counts. A different part of speech counts, as in "marriage" for "marry". If you hesitate, write `no`. Do this yourself, line by line. Do not write a program, do not read any other file in this repository, and do not start other agents.

**Output.** Write one tab-separated file with the header `key	match` and one row per line, in the same order. No other text in it.

Your final message should be one line: how many yes and how many no.

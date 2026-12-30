# Judge a translation round trip

An English sentence was translated into a constructed language by one person. Another person, who never saw the English, read the result and wrote down what it says. You compare the two English sentences. You do not need the language, so read nothing else in this repository. Do not start other agents, and do not write a program that judges.

The language leaves out tense, number and "the" or "a" on purpose. It has no "he" or "she", and calls both "they" or "that one". It uses the same word for "I" and "we". It may add in brackets how the speaker knows. None of that counts as an error.

**Verdicts**

- `same`: the same thing is said. Different wording is fine.
- `design`: the only differences are the ones listed above, and one of them could matter here, such as past against future.
- `less`: the main point arrives, but a detail is lost, blurred, added or more general, such as "bird" for "robin".
- `wrong`: the main point does not arrive, or the reader would believe something else.

Be strict. If you hesitate between two, choose the worse one. Judge what the second sentence says, not what its writer probably meant.

**Output.** Write one tab-separated file with the header `key	verdict	difference` and one row per pair, in the same order. `difference` names what changed, in at most eight words. Empty for `same`.

Your final message should be one line: how many of each verdict.

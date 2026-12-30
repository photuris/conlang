# Which roots deserve it, what we can't say, and a small translator: brief

The project's owner asked three things on 29 December 2026 and is away while we work. They have approved commits, a push and a site release for whatever we agree on, and will review it later. So prefer what is easy to undo.

1. Can an objective test rank the roots by how much they deserve to be roots? They are "not entirely convinced that every concept listed is a 'core' concept", and wonder whether we left basic ones out. They also ask how many core concepts there are, and call that a philosophical question.
2. Can we translate an existing list of phrases to test how complete the language is?
3. Can the site have a "simple lightweight Google Translate"? Not full English, but "a sensible subset".

Below is a plan for each. Attack it. We will fix the method before anyone sees a result.

## Part 1. Ranking the roots

Five measures, each from a different source, so that no single opinion decides:

| Measure | What it counts | Source |
| --- | --- | --- |
| World | the share of 41 languages that have a single, unbuilt word for the meaning | World Loanword Database (WOLD), 1,460 meanings, CC BY 4.0 |
| Lists | how many published basic-vocabulary lists include it | Concepticon, over 400 lists, open licence |
| Use | how many of the test sentences in Part 2 need it | our own translators |
| Building | how many other words are built on it, in the lexicon and by the translators in Part 2 | ours |
| Irreplaceable | how often a newcomer fails to recognise the best compound that could stand in for it | below |

**Irreplaceable** is test 1 of our root rule, applied to all 230. Two models each write the best compound or short phrase for every root without using that root. Other models see only the literal English of it, such as "opposite of big", and say what everyday word it means. They do not see our roots, so they cannot reason that the word must be something we lack.

Each measure becomes a percentile among the 230. The rank is their plain average. We also print the five columns, so that anyone can weigh them differently.

**What we left out** uses the same outside sources: the meanings that score highest in WOLD and on the lists and have no Nulsa root, compound or obvious phrase, together with every gap that two translators in Part 2 both reported.

**How many core concepts are there?** Published answers differ by a factor of thirty: about 65 (Wierzbicka's semantic primes), 100 or 207 (Swadesh), 850 (Basic English), about 2,000 (learners' dictionaries). We propose to answer with a picture: rank all WOLD meanings and see whether the score has a cliff anywhere. If it has none, "core" is a line somebody draws.

Known weaknesses: WOLD and most lists come from fieldwork, so they favour bodies, animals and weather over *promise* or *reason*. Our use measure depends on the sentences chosen. A language for people and machines may need roots that no list has, such as `farsa`, copy.

## Part 2. What can't we say?

- **Structure:** the 218 "conlang syntax test cases", collected by Gary Shannon from 1,200 textbook sentences by removing repeats. Its licence is unclear, so we would cite sentences by number and not republish the list.
- **Everyday:** 182 sentences drawn at random from the 1,325 English sentences on Tatoeba (CC BY 2.0) that have been translated into the most languages. The top of the list is "How are you?", "What is your name?", "I love you", "Are you very hungry?"

Two models from different families translate all 400 separately. They may use the lexicon, the grammar and the checker, because we are testing the language and not their memory. For each sentence they say what was lost and which word was missing. Models from other families read only the Nulsa and say in English what it means. A judge compares that with the original: same, detail lost, or wrong.

We report the share of sentences that come back the same, and sort every loss into a missing word, missing grammar, a translator's slip or a reader's slip.

## Part 3. The translator

A static page. No server, no language model, no cost, and nothing you type leaves your browser. It knows a small English: the words of our lexicon with common synonyms, and a grammar of simple sentences, questions, requests, denials, *want to*, *can*, *because*, *if*, *that*, *who*.

- **It never guesses.** A word or structure it does not know is named, and nothing is translated.
- **It asks what English leaves out.** English does not say how you know, or whether "every child learns a book" means one book. The page shows those choices as buttons and changes the sentence as you press them. We think this is the best part: the gap between the languages becomes visible.
- **Everything it produces has passed the checker**, and a plain-English reading below says what the Nulsa really claims.

The other way, Nulsa to English, exists already on the front page, word by word.

The alternative is a language model behind the page. It would handle any sentence, cost money for each one, need protection from abuse, and sometimes be wrong with confidence. We propose not to build that without the owner.

## What to answer

Answer without opening another member's answer. Do not edit any file. 900 words or fewer, plus the lists in question 1.

1. **Before you look at any published list**, and from your own judgment:
   a. The 25 published roots that least deserve to be roots, weakest first, each with the best compound or phrase that would replace it.
   b. The 25 meanings we most need and lack, strongest first. Say for each whether a root or a compound should carry it.
   These lists are data. We will compare the three of us with each other and with the measures.
2. Is the ranking sound? What would you change in the measures, the average or the test for "irreplaceable"? What result would fool us?
3. **What do we do with the result?** Three options for a published root that ranks badly: leave it and publish the rank; mark it as "not taught first"; retire it. Published roots have never been removed. And may strong missing meanings get roots now, if they pass our root rule?
4. Is the completeness test sound? What would make its score meaningless?
5. The translator: right scope? What must it refuse? Which single thing would make it delightful, and which would make it embarrassing?
6. Score the plan out of 10, for each part.

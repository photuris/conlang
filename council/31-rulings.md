# Second attack: rulings

Astra 7 and Neon 7. Neither signed. Both were right.

## Every fault was accepted

| Fault | From | What we did |
| --- | --- | --- |
| *He*, *she*, *his* and *her* change their meaning, in a dozen kinds of sentence | both | One general check, `site/src/js/references.mjs`. It walks the finished Nulsa, works out whom every `h-` means, and refuses if the English meant somebody else. It replaces the separate patches from the first attack. |
| "I can eat and sleep" loses *can*, "do not eat and drink" loses *not*, "I want you to stay and sleep" loses the wish | Astra | Sentences are joined only if the first half has nothing that the second would have to share. Otherwise it asks for two sentences. |
| "Must you go?" becomes "you must go" | Neon | Refused |
| "The man sees the woman and she leaves" becomes one thing that he sees | Neon | After verbs such as *see*, two subjects need the word *that*. |
| "Fights with the man" becomes fighting on his side | Neon | Refused |
| The reader said "the one last named" where the grammar says "the man" | Neon | The reader now follows the grammar inside *if* and *that* clauses. |
| The ranking changed when the new words went into the lexicon | Astra | It uses the lexicon as it was during the test. |
| Struck-out stand-ins were still printed, and *choose* was scored though both of its stand-ins were struck out | Astra | Fixed. *Choose* has no value there. |
| "The best order", "never guesses", "six newcomers", "both meant fearless" and two old numbers | both | Corrected |
| The teaching order fits the sentences it was made from | Neon | Said on the page |

All of their sentences are now in the test, 29 of them as sentences that must be refused.

## The fresh sentences

100 everyday sentences that nobody had used, after the 54 new words. At least one translation of 75 arrives, against 127 of 182 before. That could be chance. The page says so.

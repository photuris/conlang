# Mawi

Mawi makes you say what each choice in a promise may depend on. Two syllables can turn a guarantee of the same bed for your whole hospital stay into permission to move you every night.

## Why I want to speak it

Imagine arriving at the ward with a child who has finally fallen asleep. The clerk says there’s a bed for her every night. You have one question about that promise. In Mawi you can hear the answer before the clerk gets to the verb.

I considered making speakers mark how they know a claim. The clerk could truthfully say “I checked the roster myself” and leave you with exactly the same question. I also tried putting all the work on quantifier order. That handles the ward beautifully. It breaks down at school, where each child keeps a book all week and the whole class shares a room that can change each day. Put children first and the room can depend on the child. Put days first and the book can depend on the day. I want to be able to make both guarantees in one breath.

The name *mawi* means “fit.” I’d rank the brief this way.

| Rank | Criterion | What I’d give up |
| --- | --- | --- |
| 1 | Logical system | Some conversational ellipsis. A missing promise can cost someone a night’s sleep. |
| 2 | Regularity | Even a one-word predicate takes an audible closing particle. |
| 3 | A testable cognitive effect | I’ll spend precious short words on a bet we could lose. |
| 4 | Beauty | I’ll take longer roots for the sound of vowels linked by liquids and glides. |
| 5 | Elegance | I’ll tolerate a redundant syllable if its loss exposes a damaged sentence. |
| 6 | Compression | A timetable can take a breath and a half. |

## Hearing the seams

Use five steady vowels *a e i o u* and nine consonants. Write *y* for the opening sound of English *yes*. Every word starts with *p t k s m n* followed by one vowel. A particle ends there. A root adds one more syllable beginning with *l w y*. Allow *l* before any vowel, *w* before *a e i*, and *y* before *a o u*. Stress the first syllable of roots. Give particles a light beat. I like the two light touches of the tongue in *malo kula*, “moon, perch.”

Listen for any of the six initial consonants and you’ve found a boundary. Even *sakatanalu* splits as *sa ka ta nalu*. A program discards spacing, splits before those consonants, then checks the two word templates. A stray vowel or unfinished onset fails. This guarantee starts at an accurate sound transcript. Recovering that transcript from a noisy room is a separate experiment.

The templates give 330 roots. Draw them without semantic families, then assign frequent rivals such as lend and borrow forms differing in at least three of four segments, including the onset. Test candidates in recorded sentences with background chatter and several first-language groups. Reassign the pairs listeners swap most often. Count an omitted dependence marker as a serious error. That’s why a fixed choice has an audible marker of its own.

## What can vary

A speaker lays out the dimensions of a situation with *ka*, then makes selections with *si*. Each gets a short local name. Think of *ta mu se pi nu* as five fingers you can point back to. Pick any unused one. A name stays live through the rest of its expression, including embedded speech. Reuse it once that expression ends.

| Form | Instruction |
| --- | --- |
| *ka ta nalu* | Take every child. Call the child *ta*. |
| *si se pawa so* | Pick one book for the entire arrangement. |
| *si se pawa te ta* | Pick a book by child. Two children may get the same book. |
| *si se pawa te ta te mu* | Pick by child and day. Either input may affect the choice. |

At the ward, let *ta* stand for the child and *mu* for the night. Listen for *si se mila te ta*, “choose bed C by child.” Add *te mu*, “by night,” and the clerk has reserved the right to move her.

Imagine a grid with children down the side and days across the top. Write each chosen book once per row and each chosen room once per column. At each intersection check the single claim “this child reads this book in this room on this day.” A teacher can draw the whole grammar of the promise on a napkin.

More precisely, each selection introduces an existentially quantified function from the listed dimensions to members of its named class. *So* gives it zero inputs. Choose all functions first, then check the body for every tuple of dimension values. A fixed book must exist even if there are no children. A function out of an empty set needs no values.

A block consists of the dimensions and selections at the start of one expression. A *te* list takes distinct dimensions from the current block only. A nested expression runs afresh for each enclosing assignment. To keep a particular book fixed across several children’s reports, choose it outside the reports. Move the choice inside and each report can describe its own book, even an imaginary one.

## How to read a sentence

In this grammar braces mean repetition and parentheses group alternatives. The capitals stand for syntactic categories. ROOT is one two-syllable word.

```text
Sentence   = ("sa" | "ku") Expr
Expr       = {Dimension} {Selection} Body
Dimension  = "ka" Name Sense
Selection  = ("si" | "ki") Name Sense ("so" | "te" Name {"te" Name})
Body       = "no" Expr | "na" Expr Expr | Sense {Role Term} "ko"
Term       = Name | "mi" | "tu" | Sense | "pu" Expr
Sense      = ROOT | "mo" Sense Sense | "pa" Sense Role Sense | "ni" Sense Sense
Name       = "ta" | "mu" | "se" | "pi" | "nu"
Role       = "ma" | "ti" | "su" | "ne" | "po" | "me" | "ke"
```

*Sa* asserts. *Ku* asks whether the expression holds. Replace one outer *si* with *ki* under *ku* to request an actual choice or mapping that works. Reject *ki* anywhere else. A machine answering a timetable question owes you the timetable.

Say the predicate first, then its participants in any order. Close it with *ko*. Each role occurs at most once per predicate. *Ma* marks the actor or experiencer, *ti* the thing described, affected or conveyed, *su* the destination or recipient, *ne* the source, *po* the place, *me* the time and *ke* the means. Omitted roles stay unspecified. *Mi* and *tu* mean speaker and addressee. A bare description in a role picks out the salient instance. If two books are equally salient, the hearer can have a perfect parse and still need to ask which book.

*Pu* turns one expression into a proposition that can fill a role. *No* denies the entire next expression. *Na* requires both following expressions to hold. Put *no* before the dimensions to deny a whole guarantee, or after the selections to require a negative result in every cell. The first word decides each production and every predicate consumes its own *ko*. Reject leftover words, duplicate active names and unbound references.

## Making words and moving meanings

A root names a property or activity. In a description it picks out its bearers or occurrences. *Mo* intersects two descriptions, so *mo pawa suya* is a book that is blue. *Pa* attaches a role to the first description and fills it with an instance of the second. *Pa tolu po sule* is a cabin, a room aboard a ship. Compounds keep their internal word boundaries. No dictionary update can change where an old sentence splits.

I’d divide the idea of **return** by what you find again. *Pale* takes you back to the same patch of ground. *Niwa* brings you back to the same physical thing, wherever it has gone. *Tuyo* brings you back to whoever or whatever now fills the same office. When a ferry terminal moves upriver and the company replaces the boat, three friends saying “I went back” can end up at the old pier, aboard the retired vessel and on the new crossing. Each can give precise directions with a single verb.

*Ni* lets you borrow an image and name the feature that travels. In *ni taya kula*, bird supplies the picture and perching supplies the claim, understood by analogy. Applied to the moon, I see a little weight balanced on a narrow point. Another reader might see a moment of stillness before flight. The grammar identifies the comparison and leaves room for that disagreement.

## Worked speech

Each space separates morphemes. Capital letters A through E gloss the five local names in order. The examples take their tense from context.

| Mawi | Morpheme gloss | English |
| --- | --- | --- |
| sa siyo ma mi ti mo pawa suya ko | ASSERT read ACT I THEME INTERSECT book blue END | I’m reading the blue book. |
| ku pilu ma tu ti kowa ko | ASK open ACT you THEME door END | Did you open the door? |
| sa ka ta nalu si se pawa so siyo ma ta ti se ko | ASSERT EACH A child PICK C book FIX read ACT A THEME C END | There’s one book all the children read. |
| sa ka ta nalu si se pawa te ta siyo ma ta ti se ko | ASSERT EACH A child PICK C book BY A read ACT A THEME C END | Each child reads at least one book. |
| ku ka ta nalu ki se pawa te ta siyo ma ta ti se ko | ASK EACH A child WHICH C book BY A read ACT A THEME C END | Which book does each child read? |
| sa ka ta nalu ka mu keli si se pawa te ta si pi tolu te mu siyo ma ta ti se po pi me mu ko | ASSERT EACH A child EACH B day PICK C book BY A PICK D room BY B read ACT A THEME C PLACE D TIME B END | Each child sticks to one book across all days. Everyone uses the same reading room on any given day. |
| sa no ka ta nalu pilu ma ta ti kowa ko | ASSERT NEG EACH A child open ACT A THEME door END | Not every child opened the door. |
| sa ka ta nalu no pilu ma ta ti kowa ko | ASSERT EACH A child NEG open ACT A THEME door END | No child opened the door. |
| sa no ka ta nalu meya ma ta ti pu si mu kowa so pilu ma ta ti mu ko ko | ASSERT NEG EACH A child say ACT A THEME CONTENT PICK B door FIX open ACT A THEME B END END | Not every child said they’d opened a door. |
| sa ni taya kula ma malo po newe ko | ASSERT IMAGE bird perch ACT moon PLACE mast END | *Like a bird the moon perches on the mast.* |

## The wager

**Established.** Adults can distinguish denying a universal claim from making a universal negative. Musolino and Lidz studied how context affects interpretations of quantifiers under negation. [Why children aren’t universally successful with quantification (2006)](https://doi.org/10.1515/LING.2006.026)

**Contested.** How far a habit of speaking carries into reasoning when people are silent remains disputed. **Speculative.** Regularly naming the inputs to a choice will help people notice when a plan quietly swaps something they were counting on keeping.

Randomly assign learners to Mawi or a matched version using ordinary ordered quantifiers and explicit equality clauses. Teach both groups to express the same plans. Match practice time and record training failures. A week later show silent animations of hospital shifts. Have people accept or reject bed assignments by touch against a pictorial request for a fixed bed. Include schedules with enough beds every night but no bed available throughout one patient’s stay. Score false acceptances first, then speed and false rejections. Include easy schedules to catch blanket refusal.

A model could check the two input lists against a proposed booking before calling a reservation tool. Test that benefit with human–model pairs and pairs of models from different families. Give them alternating turns as planner and checker. Pass only the utterance between them. Have the receiver construct a grid, then change one cell and ask the sender whether the promise survived. Compare with plain English on the same grids. Score illegal changes accepted and syllables spent per successful exchange. A gain confined to written exchanges would support a communication benefit and leave the cognitive bet unpaid.

## The objection I fear

People may discover what can vary halfway through explaining a plan. Mawi makes them decide up front. Worse, *te ta* permits a different book per child while a hurried listener might hear a requirement to give everyone a different book. If teachers routinely reject a plan where every child takes a turn reading the same copy, the language has created the very planning error it was meant to prevent. I’d put that trial first.

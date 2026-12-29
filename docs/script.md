# Lunya, the Nulsa script

A word in Lunya is one line. A root starts above the line and finishes below it, like a shore and its reflection. The vowels are what the line does on the way.

![Night river, by Neon, in the slanted hand](../assets/script/night-river.svg)

*Lanya* is a thread or a line. Change its first vowel to `u`, "by function", and *lunya* is whatever does the work of a line. The language got its name the same way.

You never have to use it. Latin letters stay correct everywhere, and Nulsa converts both ways with nothing lost. That includes names, if they are spelled with plain A to Z.

## Consonants

Bright is the letter above the line. Dim is the same letter below it, turned over like a reflection.

![The thirteen consonants, above the line and below it](../assets/script/consonants.svg)

| | Shape | | Shape |
| --- | --- | --- | --- |
| p | arch | l | loop |
| t | post | r | saddle: a high peak, a sag, a lower peak |
| k | sail: a slope up, then straight down | x | hourglass |
| m | leaf | w | bowl, floating |
| n | step, then a post | y | ring on a post |
| f | flag | h | ring, floating |
| s | breaking wave | | |

Sounds that are easy to confuse by ear look nothing alike: *l* is a loop and *r* a saddle, *m* a leaf and *n* a step, *s* a curl and *x* a crossing.

## Vowels

![The five vowels](../assets/script/vowels.svg)

Each vowel is a small picture of its [core sense](grammar.md#the-vowels). `e`, out of, rises from the line. `u`, toward, dips. `i`, like, is a tick that is the same above as below. `o`, of, closes a loop. `a`, the whole, leaves the line alone.

So `a` is silent on paper. The line goes straight from one consonant to the next, and the vowels you see are the ones that say something. Here is one root in all five respects:

![kanka, kenka, kinka, konka, kunka](../assets/script/turns.svg)

## Words

You can tell what kind of word you are looking at before you read it.

![A root, a particle, a pronoun, a compound and a name](../assets/script/shapes.svg)

- **Root.** The first consonant stands above, the middle one or two hang below. Two consonants together turn round at the line.
- **Particle.** A vowel, then its one consonant below.
- **Pronoun.** Its one consonant above, then a vowel.
- **Compound.** The line carries on and goes above again for the next root. That step up also spells the joining *n*, so the *n* is not drawn.
- **Name.** Letter by letter, with every consonant above the line. A name has no reflection.

Look at the consonants to tell. Vowels cross the line in every kind of word.

### To read a word

1. Read the letters from left to right.
2. When a consonant below comes straight after one above, say `a` between them.
3. When a consonant stands above again, a new root begins. Say `n` first. If no vowel is drawn before it, say `an`.
4. When a word starts with a consonant below, say `a` first.
5. When a word ends on a consonant, add `a`. Particles are the exception: `or` is just `or`.

Names need none of these rules. Every letter is written.

## Names

A dot under a letter makes it a capital. In a name `a` has to be written: it is a flat stretch of line with a dot above. Eight letters are only for names, and they are home letters with dots on top:

![b d g q v z c j](../assets/script/foreign.svg)

## Marks and numbers

One dot on the line ends a sentence. A dot above and a dot below ask. A stroke with a dot under it exclaims. The comma curls down. Numbers keep their usual digits.

## By hand

Use any pen, with even pressure. Start at the left and follow the line. Go up a post and back down the same way. Most roots are one stroke. Lift for the tick of `i`, the bowl of `w`, the ring of `h` and the dots of a name, and add them when the word is finished.

Lean the letters if you like. Upright and slanted are the same letters.

In a hurry, let the corners round off. Keep these: which side of the line you are on, the closed loops of `l`, `o`, `y` and `h`, the point of `m`, and the turn between two letters below.

## On a screen

Install [Nulsa-Regular.ttf](../assets/font/Nulsa-Regular.ttf) for upright and [Nulsa-Italic.ttf](../assets/font/Nulsa-Italic.ttf) for slanted. Pick the font *Nulsa* and type in Latin letters: `or marko we parta.` The font joins them. The text underneath is still Latin, so copying, searching and screen readers work as before.

For a web page there are `.woff2` files of about 8 KB:

```css
@font-face {
  font-family: Nulsa;
  src: url("Nulsa-Regular.woff2") format("woff2");
}
```

Use 20 px or more for reading. Lunya is compact: "Night river" takes about three fifths of the width it needs in Noto Sans at the same size. To save one line as a picture:

```sh
uv run python -m conlang.script "or marko we parta." line.svg
```

## Known limits

- Nobody has written it by hand yet. The council drew it, and [only language models have read it](../experiments/script/README.md).
- A silent `a` has a price. If you miss a small `e` or `u`, you read `a`, and the word is still legal. One reader in the test often did.
- *L* and *y* are both loops. Below the line, look for the crossing of `l` and the post of `y`.
- In a name, a few neighbours such as `Ww` touch. They stay readable.
- The font has no hyphen, apostrophe or quotation mark. Your program borrows those from another font.

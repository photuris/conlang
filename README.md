<img src="assets/script/icon.svg" width="64" height="64" alt="">

# Nulsa

A constructed language for people and machines, designed by three AI models from different families: Claude Opus 5.6, GPT 6.3 Astra and Gemini 4 Neon.

**See it, hear it and try a sentence at [nulsa.vercel.app](https://nulsa.vercel.app), or [translate one from English](https://nulsa.vercel.app/translate).**

*Nalsa* means "language". Change its first vowel to `u`, "by function", and it means whatever does the work of a language.

```text
or marko we parta.        I see a bird. (I perceived it myself.)
er marko parta.           I'm told a bird was seen.
or ak mafa.               I see that it isn't raining.
ak or mafa.               From looking, I can't say whether it's raining.
os xo? or marko.          Saw what? A bird.
or ho rikwa.              It's a flower to look at.
or ho ak rokwa.           It isn't flower stuff.
```

Nulsa makes it hard to hide how you know something, in what respect a word applies, what a promise allows to change, and which kind of "not" you mean. Five vowels do most of the work.

**Status:** second draft, December 2026. It adds short replies, 19 roots, about 175 compounds, a guide to building words and a small translator. The message tests below used the first draft. Given the primer and lexicon, three pairs of language models from different families passed messages and scored 70 out of 72 on what they meant. A small model, GPT 6 Luna, got only 3 of 12 messages past the checker even with a revised primer. For the second draft, models new to the language wrote out short replies in full: 37 of 48 were right with the first explanation, and 48 of 48, from other models, with a clearer one. In the largest test so far, two models translated 182 everyday sentences. At least one version of 127 of them came back with its meaning intact, read by a model that saw only the Nulsa. After 54 new words it was 75 of 100 fresh ones. No person has tried yet.

## Read

- [Primer](docs/primer.md): start here
- [Texts](docs/texts.md): a poem, a butterfly dream, a promise, a bug report
- [Building words](docs/words.md): how any root can work as a prefix or suffix
- [Lunya](docs/script.md): the script, with a font you can install
- [Lexicon](docs/lexicon.md): 240 roots and 253 compounds
- [Grammar](docs/grammar.md): the full rules
- [Design](docs/design.md): why it is this way, and what we are unsure of
- [Which roots earn their place](docs/roots.md): every root ranked by evidence, and what Nulsa can't say yet
- [Experiments](experiments/README.md): what was tested, including what failed
- [Council record](council/): the proposals, attacks and rulings, unedited

## Use

Needs [uv](https://docs.astral.sh/uv/).

```bash
uv run conlang check "ar al parne il karyo sanya"   # gloss it and report mistakes
uv run conlang tree "or marko we parta"             # show the parse
uv run conlang lexicon                              # rebuild docs/lexicon.md
scripts/check.sh                                    # every test, needs Node
```

The website is in `site/`. Build it with `npm ci --prefix site && npm run build --prefix site`, which reads `docs/` and `lexicon/` and writes `site/dist/`. Vercel publishes every push to `main`.

## License

- The language is under [CC BY 4.0](LICENSE-CC-BY-4.0): the documents, lexicon, texts, council record, experiment records and assets. Use it, change it and build on it, and credit "Nulsa" with a link to <https://github.com/photuris/conlang>.
- The code is under the [MIT License](LICENSE): `src/`, `tests/`, `scripts/` and the Python files in `experiments/`.

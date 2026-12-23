# Nulsa

A constructed language and its tools. The language is the product. The code checks it.

- `docs/grammar.md` and `src/conlang/grammar.py` must agree. Change both or neither.
- `site/src/js/nulsa.mjs` is a browser copy of `words.py` and `grammar.py`. Change them together. A test compares the two.
- Every Nulsa example in `docs/` that starts with an opener is parsed by `tests/test_docs.py`.
- `docs/lexicon.md` is generated. Edit `lexicon/roots.tsv` or `lexicon/compounds.tsv`, then run `uv run conlang lexicon`.
- `lexicon/roots.tsv` is the source of truth for roots. Do not rerun `python -m conlang.vocabulary` on a published vocabulary: it reassigns every word.
- `council/` and the reply files in `experiments/` are records. Add to them, do not rewrite them.
- Report failed experiments as plainly as successful ones, and say that the subjects were language models.
- Run `scripts/check.sh` before saying anything is done.

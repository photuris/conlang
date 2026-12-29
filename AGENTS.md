# Nulsa

A constructed language and its tools. The language is the product. The code checks it.

- `docs/grammar.md` and `src/conlang/grammar.py` must agree. Change both or neither.
- `site/src/js/nulsa.mjs` is a browser copy of `words.py` and `grammar.py`. Change them together. A test compares the two.
- Every Nulsa example in `docs/` that starts with an opener is parsed by `tests/test_docs.py`.
- `docs/lexicon.md` is generated. Edit `lexicon/roots.tsv` or `lexicon/compounds.tsv`, then run `uv run conlang lexicon`.
- `src/conlang/script.py` is the source of truth for the script. After a change, run `uv run python -m conlang.font` and `uv run python -m conlang.plates`, and commit what they write.
- `lexicon/roots.tsv` is the source of truth for roots. Do not rerun `python -m conlang.vocabulary` on a published vocabulary: it reassigns every word.
- Add new roots at the end of `lexicon/meanings.txt` and `lexicon/roots.tsv`. Experiment 2 finds words by their position.
- `council/` and the reply files in `experiments/` are records. Add to them, do not rewrite them.
- Report failed experiments as plainly as successful ones, and say that the subjects were language models.
- Run `scripts/check.sh` before saying anything is done.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

When the user types `/graphify`, use the installed graphify skill or instructions before doing anything else.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- Dirty graphify-out/ files are expected after hooks or incremental updates; dirty graph files are not a reason to skip graphify. Only skip graphify if the task is about stale or incorrect graph output, or the user explicitly says not to use it.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

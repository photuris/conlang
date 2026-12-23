# Round 3 task: vocabulary seeds

The vocabulary is computer-assembled from words the council nominates. Every root is three segments that matter: a first consonant, a middle, and nothing else. The vowels belong to the grammar. So a nomination is a consonant skeleton with a real word behind it as a memory hook.

**Input:** `lexicon/meanings.txt`, 212 meanings. Use the meaning text exactly as written there, up to each semicolon.

**Output:** a tab-separated file, one line per meaning, no header:

```text
meaning<TAB>first<TAB>middle<TAB>language<TAB>source word
```

- `first` is one of `p t k m n s l r f`.
- `middle` is one of `p t k m n s l r f h w y x` or `mp nt nk ns ny lp lt lk lm ls ly rp rt rk rm rn rs ry sp st sk kw`.
- Squeeze the source word to fit: turn *b d g v z* into *p t k f s*, use `x` for *sh*, drop extra consonants and all vowels. Swahili *moto* (fire) gives `m`, `t`.
- Nominate only words you are confident exist with that meaning. If you have no confident word, invent a skeleton that sounds right and write `coined` as the language and `-` as the source.
- Spread your nominations over your languages. Avoid giving words in the same line of `meanings.txt` similar skeletons.
- Think about how the word sounds. This should be a language someone would want to sing in.

**Language areas**, so that the vocabulary is not another Romance blend:

| Member | Area |
| --- | --- |
| Astra | Africa and the Middle East, South Asia, China and mainland Southeast Asia |
| Neon | Japan and Korea, Turkic, Uralic, Austronesian and Pacific, the Americas, Australia |
| Opus | Indo-European of Europe and Iran, Basque, Georgian, plus sign-like coinages |

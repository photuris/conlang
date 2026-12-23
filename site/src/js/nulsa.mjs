// A browser copy of src/conlang/words.py and grammar.py.
// site/test/grammar.test.mjs checks that the two always agree.

export const ONSETS = 'ptkmnslrf';
const CLUSTERS = (
  'mp nt nk ns ny lp lt lk lm ls ly rp rt rk rm rn rs ry sp st sk kw'
).split(' ');
export const MEDIALS = [...'ptkmnslrfhwyx', ...CLUSTERS];
const DENIALS = ['ak', 'ek', 'ik', 'uk'];
const WHICH = ['al', 'il', 'ol', 'ul'];
const ROLES = 'eou';

const medial = [...MEDIALS].sort((a, b) => b.length - a.length).join('|');
const ROOT = `[${ONSETS}][aeiou](?:${medial})[aeiou]`;
const KINDS = [
  ['name', /^[A-Z][A-Za-z]*$/],
  ['pronoun', /^[wyhx][aeiou]$/],
  ['particle', /^[aeiou][rsmlnxk]$/],
  ['word', new RegExp(`^${ROOT}(?:n${ROOT})*$`)],
];

export function classify(text) {
  const kind = KINDS.find(([, pattern]) => pattern.test(text))?.[0];
  if (!kind) throw new Error(`not a possible word: '${text}'`);

  return { text, kind };
}

export const read = (text) => (text.match(/[A-Za-z]+/g) ?? []).map(classify);

export function rootsOf(text) {
  const found = [];
  let rest = text;
  while (rest) {
    const [root] = rest.match(new RegExp(`^${ROOT}`));
    found.push(root);
    rest = rest.slice(root.length).replace(/^n/, '');
  }

  return found;
}

export const skeleton = (root) => `${root[0]}-${root.slice(2, -1)}`;

const ending = (word) => word.text.at(-1);
const isTree = (part) => 'parts' in part;
const then = (first, rule) => first.flatMap(
  ([left, j]) => rule(j).map(([right, k]) => [[...left, ...right], k]),
);
const maybe = (first, rule) => [...first, ...then(first, rule)];

function many(first, rule) {
  const result = [...first];
  for (let last = then(first, rule); last.length; last = then(last, rule)) {
    result.push(...last);
  }

  return result;
}

class Parser {
  constructor(words) {
    this.words = words;
    this.cache = new Map();
  }

  node(name, i, rule) {
    const key = `${name} ${i}`;
    if (!this.cache.has(key)) {
      this.cache.set(key, rule().map(([parts, j]) => [[{ name, parts }], j]));
    }

    return this.cache.get(key);
  }

  word(i, test) {
    const word = this.words[i];

    return word && test(word) ? [[[word], i + 1]] : [];
  }

  particle(i, ...texts) {
    return this.word(i, (w) => texts.includes(w.text));
  }

  kind(i, kind, endings) {
    return this.word(
      i,
      (w) => w.kind === kind && endings.includes(ending(w)),
    );
  }

  pronoun(i, endings) {
    return maybe(
      this.kind(i, 'pronoun', endings),
      (j) => this.word(j, (w) => w.kind === 'name'),
    );
  }

  endsSentence(start) {
    let i = start;
    while (DENIALS.includes(this.words[i]?.text)) i += 1;
    const word = this.words[i];

    return !word || (word.kind === 'particle' && 'rsm'.includes(ending(word)));
  }

  close(i) {
    const found = this.particle(i, 'ux');
    if (found.length) return found;

    return this.endsSentence(i) ? [[[], i]] : [];
  }

  linked(part, i) {
    return ['ax', 'ex'].reduce((found, link) => {
      const joined = then(part(i), (j) => this.particle(j, link));
      const again = (j) => then(this.particle(j, link), part);

      return [...found, ...many(then(joined, part), again)];
    }, part(i));
  }

  quality(i) {
    const unit = (j) => [
      ...this.kind(j, 'word', 'i'),
      ...this.pronoun(j, 'i'),
    ];

    return this.node('quality', i, () => this.linked(unit, i));
  }

  qualities(i) {
    return many([[[], i]], (j) => this.quality(j));
  }

  pick(i) {
    const amount = (j) => this.particle(j, 'el');

    return [...maybe(this.particle(i, ...WHICH), amount), ...amount(i)];
  }

  setting(i) {
    return this.node('setting', i, () => {
      const start = maybe([[[], i]], (j) => this.pick(j));
      const first = then(start, (j) => this.quality(j));

      return then(
        then(first, (j) => this.qualities(j)),
        (j) => this.particle(j, 'ux'),
      );
    });
  }

  per(i) {
    return this.node('per', i, () => then(this.particle(i, 'ox'), (j) => [
      ...this.kind(j, 'word', 'eiou'),
      ...this.pronoun(j, ROLES),
    ]));
  }

  inner(name, i, ...openers) {
    return this.node(name, i, () => then(
      then(this.particle(i, ...openers), (j) => this.sourced(j)),
      (j) => this.close(j),
    ));
  }

  namely(i) {
    return this.node('namely', i, () => then(
      this.particle(i, 'ix'),
      (j) => this.noun(j),
    ));
  }

  noun(i) {
    return this.node('noun', i, () => {
      const start = maybe([[[], i]], (j) => this.pick(j));
      const named = then(then(start, (j) => this.qualities(j)), (j) => [
        ...this.kind(j, 'word', ROLES),
        ...this.pronoun(j, ROLES),
      ]);
      const varied = many(named, (j) => this.per(j));
      const related = maybe(varied, (j) => this.inner('which', j, 'in'));
      const explained = then(related, (j) => this.namely(j)).filter(
        ([parts]) => role({ name: 'noun', parts })
          === role(parts.at(-1).parts[1]),
      );

      return [...related, ...explained];
    });
  }

  phrase(i) {
    return this.node('phrase', i, () => this.linked(
      (j) => this.noun(j),
      i,
    ).filter(([parts]) => new Set(parts.filter(isTree).map(role)).size === 1));
  }

  predicate(i) {
    const does = (j) => this.node('does', j, () => then(
      this.qualities(j),
      (k) => [...this.kind(k, 'word', 'a'), ...this.pronoun(k, 'a')],
    ));

    return this.node('predicate', i, () => this.linked(does, i));
  }

  item(i) {
    return [
      ...this.phrase(i),
      ...this.predicate(i),
      ...this.setting(i),
      ...this.inner('subclause', i, 'an', 'en', 'on', 'un'),
      ...then(this.particle(i, ...DENIALS), (j) => this.item(j)),
    ];
  }

  clause(i) {
    const item = (j) => this.item(j);

    return this.node('clause', i, () => many(item(i), item).filter(
      ([parts]) => parts.filter((p) => p.name === 'predicate').length === 1,
    ));
  }

  opener(i) {
    return this.node('opener', i, () => {
      const one = this.kind(i, 'particle', 'rsm');
      const linked = then(one, (j) => this.particle(j, 'ax'));

      return [...one, ...then(linked, (j) => this.opener(j))];
    });
  }

  opening(i) {
    const start = many([[[], i]], (j) => this.particle(j, ...DENIALS));

    return then(start, (j) => this.opener(j));
  }

  sourced(i) {
    return [
      ...this.clause(i),
      ...then(this.opening(i), (j) => this.clause(j)),
    ];
  }

  sentence() {
    return then(this.opening(0), (j) => this.clause(j))
      .filter(([, j]) => j === this.words.length)
      .map(([parts]) => ({ name: 'sentence', parts }));
  }
}

function heads(noun) {
  const from = noun.name === 'setting'
    ? noun.parts.filter(isTree).at(-1)
    : noun;

  return from.parts
    .filter((w) => w.kind === 'word' || w.kind === 'pronoun')
    .map((w) => w.text);
}

function role(noun) {
  return heads(noun)[0].at(-1);
}

const startsWith = (noun, text) => noun.parts[0].text === text;
const keysOf = (noun) => noun.parts
  .filter((p) => p.name === 'per')
  .map((p) => p.parts[1].text);

function picked(noun) {
  const own = noun.parts.flatMap(
    (p) => (p.name === 'quality' ? p.parts : [p]),
  );

  return own.some((w) => WHICH.includes(w.text) || w.kind === 'pronoun');
}

function ownNouns(item) {
  if (item.name === 'setting') return [item];
  if (item.name !== 'phrase' && item.name !== 'namely') return [];
  const nouns = item.parts.filter(isTree);

  return [
    ...nouns,
    ...nouns.flatMap((n) => n.parts)
      .filter((p) => p.name === 'namely')
      .flatMap(ownNouns),
  ];
}

function clauseProblems(parts) {
  const stretches = [[]];
  parts.forEach((part) => {
    if (isTree(part)) stretches.at(-1).push(...ownNouns(part));
    else stretches.push([]);
  });
  const found = stretches.flatMap((stretch) => {
    const ranged = stretch.filter((n) => startsWith(n, 'al')).flatMap(heads);

    return stretch.flatMap((noun) => keysOf(noun).flatMap((key) => [
      ...(ranged.filter((w) => w === key).length === 1 ? [] : [
        `ox ${key}: must match exactly one al word in this stretch`,
      ]),
      ...(startsWith(noun, 'il') ? [] : [
        `ox ${key}: only an il noun can vary`,
      ]),
    ]));
  });
  const nouns = stretches.flat();
  if (nouns.some((n) => startsWith(n, 'al'))) {
    found.push(...nouns
      .filter((n) => n.name === 'noun' && !picked(n))
      .map((n) => `${heads(n)[0]}: say ol or il, this clause has al`));
  }

  return found;
}

export function problems(tree) {
  return [
    ...(tree.name === 'clause' ? clauseProblems(tree.parts) : []),
    ...tree.parts.filter(isTree).flatMap(problems),
  ];
}

/** Check a text. Gives the number of parses and any broken rules. */
export function check(text) {
  const segments = text.split(/[.?!]/).filter((s) => s.trim());
  const choices = segments.map((s) => new Parser(read(s)).sentence());
  const parses = segments.length
    ? choices.reduce((n, trees) => n * trees.length, 1)
    : 0;

  return {
    parses,
    problems: parses === 1 ? choices.flat().flatMap(problems) : [],
  };
}

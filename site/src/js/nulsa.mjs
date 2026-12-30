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
const SETTINGS = ['setting', 'doubted'];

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

  piece(i) {
    return [
      ...this.phrase(i),
      ...this.setting(i),
      ...this.inner('subclause', i, 'an', 'en', 'on', 'un'),
    ];
  }

  item(i) {
    return [
      ...this.piece(i),
      ...this.predicate(i),
      ...then(this.particle(i, ...DENIALS), (j) => this.item(j)),
    ];
  }

  clause(i) {
    const item = (j) => this.item(j);

    return this.node('clause', i, () => many(item(i), item).filter(
      ([parts]) => parts.filter((p) => p.name === 'predicate').length === 1,
    ));
  }

  reply(i) {
    const piece = (j) => this.piece(j);

    return this.node('reply', i, () => many(
      then(this.denials(i), piece),
      piece,
    ));
  }

  opener(i) {
    return this.node('opener', i, () => {
      const one = this.kind(i, 'particle', 'rsm');
      const linked = then(one, (j) => this.particle(j, 'ax'));

      return [...one, ...then(linked, (j) => this.opener(j))];
    });
  }

  denials(i) {
    return many([[[], i]], (j) => this.particle(j, ...DENIALS));
  }

  opening(i) {
    return then(this.denials(i), (j) => this.opener(j));
  }

  sourced(i) {
    return [
      ...this.clause(i),
      ...then(this.opening(i), (j) => this.clause(j)),
    ];
  }

  sentence() {
    const whole = (name, rule) => then(this.opening(0), rule)
      .filter(([, j]) => j === this.words.length)
      .map(([parts]) => ({ name, parts }));

    return [
      ...whole('sentence', (j) => this.clause(j)),
      ...whole('short', (j) => this.reply(j)),
    ];
  }
}

function heads(noun) {
  const from = SETTINGS.includes(noun.name)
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
  if (SETTINGS.includes(item.name)) return [item];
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
    const ranged = stretch.filter(
      (n) => startsWith(n, 'al') && n.name !== 'doubted',
    ).flatMap(heads);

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

function* clausesIn(tree) {
  if (tree.name === 'clause') yield tree;
  for (const part of tree.parts.filter(isTree)) yield* clausesIn(part);
}

/** The kind of piece: its ending, its opening word or ux. */
function slot(part) {
  if (part.name === 'phrase') return `-${role(part.parts[0])}`;
  if (SETTINGS.includes(part.name)) return 'ux';

  return part.name === 'subclause' ? part.parts[0].text : '';
}

const asks = (setting) => setting.parts.flatMap(
  (p) => (isTree(p) ? p.parts : [p]),
).some((w) => w.kind === 'pronoun' && w.text[0] === 'x');

const alike = (a, b) => JSON.stringify(a) === JSON.stringify(b);

/** Doubt an al setting once a new one arrives. People can tell a time from a
 * place. This check cannot, so it lets no ox rely on the old setting, and
 * still asks for ol or il. */
const loosen = (part) => (slot(part) === 'ux' && startsWith(part, 'al')
  ? { ...part, name: 'doubted' }
  : part);

/** A setting only fills an open question or repeats itself here. */
function replaces(piece, old) {
  if (!slot(piece) || slot(piece) !== slot(old)) return false;

  return slot(piece) !== 'ux' || asks(old) || alike(piece, old);
}

/** Put each piece in place of its like, or in front if it has none. */
function complete(said, reply) {
  const news = reply.some((p) => slot(p) === 'ux' && !asks(p)
    && !said.some((old) => alike(p, old)));
  const whole = news ? said.map(loosen) : [...said];
  const added = reply.filter((piece) => {
    const places = said.flatMap((p, i) => (replaces(piece, p) ? [i] : []));
    const rivals = reply.filter((p) => slot(p) === slot(piece));
    const same = slot(piece) ? said.findIndex((p) => alike(p, piece)) : -1;
    const lone = places.length === 1 && rivals.length === 1 ? places[0] : -1;
    const place = same < 0 ? lone : same;
    if (place >= 0) whole[place] = piece;

    return place < 0;
  });

  return [...added, ...whole];
}

/** Pieces that could go in more than one place. */
function unplaced(said, reply) {
  const count = (parts, name) => parts.filter((p) => slot(p) === name).length;
  const found = [...new Set(reply.map(slot))].filter((name) => (
    name && name !== 'ux' && count(said, name)
      && count([...said, ...reply], name) > 2
  )).map((name) => `${name}: two of these, so say the whole sentence`);

  return found;
}

const isPredicate = (part) => part.name === 'predicate';

/** Is the only -a word ha, which stands for what was asked? */
function isAnswer(items) {
  const words = items.filter(isPredicate)
    .flatMap((p) => p.parts.filter(isTree))
    .map((does) => does.parts.at(-1).text);

  return words.length === 1 && words[0] === 'ha';
}

/** Two denials cancel out: ak uk is already, and ak ek is still. */
const denies = (parts) => parts.filter((p) => !isTree(p)).length % 2 === 1;

/** Drop what a question brought in, or only the pieces refused. */
function takeBack(said, before, refused) {
  const slots = refused.map(slot).filter(Boolean);
  const kept = said.filter((p) => ![...slots, ''].includes(slot(p))
    && !before.some((old) => alike(p, old)));

  return slots.length ? complete(before, kept) : before;
}

/** Hidden choices, with each short reply read in full. */
function problems(sentences) {
  const found = [];
  let said = [];
  let before = [];
  sentences.forEach(({ name, parts }) => {
    const opening = parts.slice(0, -1);
    const items = parts.at(-1).parts;
    const borrows = name === 'short' || isAnswer(items);
    const pieces = items.filter((p) => !isPredicate(p));
    const refused = denies(opening) || denies(pieces);
    const asked = ending(opening.at(-1).parts[0]) === 's';
    const whole = borrows ? complete(said, pieces) : items;
    const old = borrows ? clauseProblems(said) : [];
    found.push(
      ...(borrows ? unplaced(said, pieces) : []),
      ...clauseProblems(whole).filter((p) => !old.includes(p)),
      ...items.filter(isTree).flatMap((item) => [...clausesIn(item)])
        .flatMap((clause) => clauseProblems(clause.parts)),
    );
    if (borrows && refused) said = takeBack(said, before, pieces);
    else {
      before = borrows && asked ? said : whole;
      said = whole;
    }
  });

  return found;
}

/** The one tree of each sentence, or nothing if a sentence has none. */
export function trees(text) {
  const segments = text.split(/[.?!]/).filter((s) => s.trim());
  const choices = segments.map((s) => new Parser(read(s)).sentence());

  return choices.every((found) => found.length === 1) ? choices.flat() : [];
}

/** Check a text. Counts parses and short replies, and lists broken rules. */
export function check(text) {
  const segments = text.split(/[.?!]/).filter((s) => s.trim());
  const choices = segments.map((s) => new Parser(read(s)).sentence());
  const parses = segments.length
    ? choices.reduce((n, trees) => n * trees.length, 1)
    : 0;
  const sentences = parses === 1 ? choices.flat() : [];

  return {
    parses,
    short: sentences.filter((s) => s.name === 'short').length,
    problems: problems(sentences),
  };
}

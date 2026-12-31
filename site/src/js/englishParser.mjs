// Parses a small part of English. Every rule returns all the ways it can
// match, so a sentence with two meanings gives two clauses.
import { rootsOf } from './nulsa.mjs';

const PRONOUNS = {
  i: 'w', we: 'w', you: 'y', he: 'h', she: 'h', it: 'h', they: 'h',
};
const OBJECTS = {
  me: 'w', us: 'w', you: 'y', him: 'h', her: 'h', it: 'h', them: 'h',
};
const OWNERS = {
  my: 'w', our: 'w', your: 'y', his: 'h', her: 'h', its: 'h', their: 'h',
};
const GENDER = {
  he: 'm', him: 'm', his: 'm', himself: 'm',
  she: 'f', her: 'f', herself: 'f',
  it: 'n', its: 'n', itself: 'n',
  they: 'p', them: 'p', their: 'p', themselves: 'p',
};
const SELVES = {
  myself: 'w',
  ourselves: 'w',
  yourself: 'y',
  yourselves: 'y',
  himself: 'h',
  herself: 'h',
  itself: 'h',
  themselves: 'h',
};
const EVERYONE = {
  everybody: ['narya', 'al'],
  everyone: ['narya', 'al'],
  everything: ['rarka', 'al'],
  nobody: ['narya', 'no'],
  'no one': ['narya', 'no'],
  nothing: ['rarka', 'no'],
  somebody: ['narya', 'a'],
  someone: ['narya', 'a'],
  something: ['rarka', 'a'],
  anybody: ['narya', 'any'],
  anyone: ['narya', 'any'],
  anything: ['rarka', 'any'],
};
const WHICH = {
  every: 'al', each: 'al', all: 'al', this: 'ul', that: 'ul', these: 'ul',
  those: 'ul', some: 'el', no: 'no', any: 'any', a: 'a', an: 'a', the: 'the',
};
const DIGITS = {
  0: 'nalya', 1: 'fanya', 2: 'rarsa', 3: 'kalma', 4: 'tawa', 5: 'pampa',
  6: 'saxa', 7: 'saspa', 8: 'makwa', 9: 'larta',
};
const NUMBERS = (
  'zero one two three four five six seven eight nine ten eleven twelve '
  + 'thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'
).split(' ');
// Verbs that take another verb: "want to go", "start eating".
const BEFORE_VERB = {
  want: 'nahi', try: 'lansi', need: 'tari', begin: 'mali', start: 'mali',
  continue: 'sarmi', learn: 'nari', hope: 'tami', choose: 'rani',
};
// Feelings and times are no place to be: "in love", "on time".
const NO_PLACE = [
  'tampa', 'kana', 'rata', 'fasa', 'larya', 'palontampa', 'lawa', 'tarma',
  'marna', 'sarka', 'nansa', 'kapa', 'fawa', 'mara', 'maha', 'raha', 'panka',
  'lapa', 'mala', 'nata', 'fata', 'marsa', 'kanonmala',
];
const DOES = { do: '', does: '', did: 'past' };
const BE = {
  am: '', is: '', are: '', was: 'past', were: 'past', be: '',
};
// At the start of a sentence every word has a capital, so names are few.
const NAMES = new Set((
  'Tom Mary John Anna Jack Maria David Sarah Peter Alice Ali Ahmed Fatima '
  + 'Carlos Ana Ivan Olga Yuki Wei Priya Omar Leila Kofi Amina Astra Neon Opus'
).split(' '));
/** Words the grammar itself uses. */
const SMALL = new Set([
  ...[PRONOUNS, OBJECTS, OWNERS, SELVES, EVERYONE, WHICH, DOES, BE]
    .flatMap(Object.keys),
  ...NUMBERS,
  ...(
    'not to of for about from and or because if so that who which what where '
    + 'when why how with much can could will shall must may have has had been '
    + 'there let letus should enough too allowed '
    + 'please very than many few yet anymore any more never no longer still '
    + 'already almost only seem seems always often going whether say tell be '
    + 'one but'
  ).split(' '),
]);
const CONTRACTIONS = [
  [/\bcan't\b/gi, 'can not'], [/\bcannot\b/gi, 'can not'],
  [/\bwon't\b/gi, 'will not'], [/n't\b/gi, ' not'], [/'m\b/gi, ' am'],
  [/'re\b/gi, ' are'], [/'ll\b/gi, ' will'], [/'ve\b/gi, ' have'],
  // "Let us go" can also ask for leave. "Let's go" can't.
  [/\blet's\b/gi, 'letus'],
  [/\b(it|he|she|that|there|what|who|where)'s\b/gi, '$1 is'],
  [/'s\b/gi, " 's"],
];

/** Enough, and too much. */
export const AMOUNTS = ['tarpi', 'maponnami'];
const LOSES = 'I would lose part of this. Use “must” or “may” without '
  + '“always”, “never” or “still”.';

export function tokens(sentence) {
  const plain = CONTRACTIONS.reduce(
    (text, [from, to]) => text.replace(from, to),
    sentence.replace(/[\u2018\u2019]/g, "'"),
  );

  return plain.match(/'s|[A-Za-z]+|\d+|,|[^\s]/g) ?? [];
}

const then = (first, rule) => first.flatMap(
  ([left, j]) => rule(left, j),
);
/** Did a question or a "that I saw" find the place it asks about? */
const usesGap = (clause) => ['o', 'u', 'e'].some((v) => clause[v]?.gap)
  || Boolean(clause.on && usesGap(clause.on));
const map = (found, change) => found.map(([value, j]) => [change(value), j]);
export const role = (word, vowel) => word.slice(0, -1) + vowel;
/** In "Tom lets him stay", him is not Tom. */
const notSubject = (who) => ({ ...who, isObject: true });

function number(value) {
  if (value > 999) return null;
  const words = [...String(value)].map((digit) => DIGITS[digit]);

  return role(words.join('n'), 'i');
}

const isAlive = (noun) => noun.type === 'name' || (noun.word
  && ['narya', 'parna', 'fampa', 'rafa', 'rarma', 'manya', 'marka', 'paska']
    .includes(rootsOf(noun.word).at(-1)));

export class English {
  constructor(words, index) {
    this.words = words;
    this.low = words.map((w) => w.toLowerCase());
    this.index = index;
    this.reached = 0;
  }

  at(i, ...texts) {
    const found = texts.some((text) => {
      const parts = text.split(' ');

      return parts.every((part, k) => this.low[i + k] === part);
    });
    if (found) this.reached = Math.max(this.reached, i + 1);

    return found;
  }

  /** Entries for the one, two or three words that start here. */
  look(i, kind, ...wanted) {
    return [3, 2, 1].flatMap((size) => {
      const text = this.low.slice(i, i + size).join(' ');
      const found = i + size <= this.low.length
        ? this.index.get(text) ?? []
        : [];

      return found
        .filter((e) => e.kind === kind
          && (!wanted.length || wanted.includes(e.form)))
        .map((entry) => {
          this.reached = Math.max(this.reached, i + size);

          return [entry, i + size];
        });
    });
  }

  /** "Zoe sleeps" and "Zoe is ..." hold a name. "Turn left" doesn't. */
  looksNamed(i) {
    const next = this.low[i];
    const isHelper = ["'s", 'can', 'will', 'has', 'must', 'may', 'does',
      'did', 'and', 'or'].includes(next) || (next in BE && next !== 'be');

    return isHelper || this.look(i, 'verb', 's').length > 0;
  }

  isName(i) {
    const word = this.words[i];
    if (!word || !/^[A-Z][a-zA-Z]*$/.test(word) || word === 'I') return false;
    const isKnown = this.index.has(this.low[i]) || SMALL.has(this.low[i]);

    if (i > 0) return true;

    return !isKnown && (NAMES.has(word) || this.looksNamed(i + 1));
  }

  name(i) {
    if (!this.isName(i)) return [];
    this.reached = Math.max(this.reached, i + 1);

    return [[{ type: 'name', name: this.words[i], first: i === 0 }, i + 1]];
  }

  number(i) {
    const word = this.low[i] ?? '';
    const value = /^\d+$/.test(word) ? Number(word) : NUMBERS.indexOf(word);
    const text = value >= 0 && number(value);
    if (!text) return [];
    this.reached = Math.max(this.reached, i + 1);

    return [[text, i + 1]];
  }

  qualities(i) {
    const none = [[[], i]];
    // "Enough food" is an amount, and noun() reads it.
    const some = this.look(i, 'quality', 'base').filter(
      ([entry]) => entry.nulsa !== 'tarpa',
    ).flatMap(
      ([entry, j]) => map(this.qualities(j), (rest) => [entry, ...rest]),
    );

    return [...none, ...some];
  }

  /** "of birds", "for a child": joined to the noun before it. */
  link(noun, i) {
    const joins = { of: 'o', about: 'o', for: 'u', from: 'e' };
    const vowel = joins[this.low[i]];
    // Joins run from the left, so a compound can't take one more in front.
    if (!vowel || rootsOf(noun.word).length > 1) return [];
    this.at(i, this.low[i]);
    const start = this.at(i + 1, 'a', 'an', 'the') ? i + 2 : i + 1;
    const isThe = this.at(i + 1, 'the');

    return [
      ...this.look(start, 'noun'), ...this.look(start, 'mass'),
    ].map(([entry, j]) => [{
      ...noun,
      word: `${role(entry.nulsa, vowel)}n${noun.word}`,
      notes: [...noun.notes, entry.note],
      hidesThe: noun.hidesThe || isThe,
    }, j]);
  }

  relative(noun, i) {
    const topic = {
      type: 'pronoun', base: 'h', own: true, isMany: Boolean(noun.plural),
    };
    const opened = this.at(i, 'who', 'that', 'which');
    const start = opened ? i + 1 : i;
    const asSubject = opened ? this.finite(start, topic) : [];
    const asObject = then(
      this.subject(start),
      (subject, j) => this.finite(j, subject, topic),
    ).filter(([clause]) => usesGap(clause));
    const place = this.place(i).map(([where, j]) => [
      { subject: topic, place: where, kind: 'place' }, j,
    ]);

    return [...asSubject, ...asObject, ...place].map(
      ([clause, j]) => [{ ...noun, relative: clause }, j],
    );
  }

  /** A noun phrase in any part of the sentence. */
  noun(i, { bare = false } = {}) {
    const word = this.low[i];
    const starts = [];
    if (word in OWNERS) starts.push([
        { owner: { base: OWNERS[word], gender: GENDER[word], said: word } },
        i + 1,
      ]);
    if (word in WHICH) starts.push([{ which: WHICH[word] }, i + 1]);
    if (this.at(i, 'all the', 'all of the')) {
      starts.push([{ which: 'al' }, this.at(i, 'all the') ? i + 2 : i + 3]);
    }
    if (this.isName(i) && this.low[i + 1] === "'s") {
      starts.push([{ owner: { base: 'h', name: this.words[i] } }, i + 2]);
    }
    if (this.at(i, 'how many', 'how much')) {
      starts.push([{ count: 'xi mansi' }, i + 2]);
    }
    starts.push([{}, i]);
    const counted = starts.flatMap(([start, j]) => [
      [start, j],
      ...map(this.number(j), (count) => ({ ...start, count })),
      ...(this.at(j, 'many') ? [[{ ...start, count: 'panyi' }, j + 1]] : []),
      ...(this.at(j, 'few', 'a few')
        ? [[{ ...start, count: 'panyontarsi' }, j + 1]] : []),
      ...(this.at(j, 'enough') && !Object.keys(start).length
        ? [[{ count: 'tarpi' }, j + 1]] : []),
      ...(this.at(j, 'too many', 'too much') && !Object.keys(start).length
        ? [[{ count: 'maponnami' }, j + 2]] : []),
    ]);
    const plain = then(counted, (start, j) => then(
      this.qualities(j),
      (qualities, k) => [
        ...this.look(k, 'noun'), ...this.look(k, 'mass'),
      ].filter(([entry]) => (
        // "bird" needs a word like "a" before it. "birds" and "water" don't.
        // "A glass" isn't glass, and "a light" isn't light.
        entry.kind === 'mass' ? !['a', 'al'].includes(start.which)
          : bare || entry.form === 'plural' || Object.keys(start).length > 0
      )
        // "Enough big houses" and "big enough houses" would look alike.
        && !(qualities.length && AMOUNTS.includes(start.count)))
      .map(([entry, end]) => [{
        type: 'noun',
        word: entry.nulsa,
        label: entry.english,
        plural: entry.form === 'plural',
        qualities: qualities.map((q) => role(q.nulsa, 'i')),
        notes: [entry.note, ...qualities.map((q) => q.note)],
        ...start,
      }, end]),
    ));
    if (i > starts[0][1] - 1) this.reached = Math.max(this.reached, i);
    const linked = then(
      plain,
      (noun, j) => [[noun, j], ...this.link(noun, j)],
    );
    const owned = then(linked, (owner, j) => (this.at(j, "'s")
      ? map(this.noun(j + 1, { bare: true }), (thing) => ({
        ...thing, ownedBy: owner,
      }))
      : []));

    return [...linked, ...owned];
  }

  full(i, options) {
    return then(this.noun(i, options), (noun, j) => [
      [noun, j], ...this.relative(noun, j),
    ]);
  }

  one(i, pronouns) {
    const word = this.low[i];
    const found = [];
    if (word in pronouns) {
      found.push([{
        type: 'pronoun',
        base: pronouns[word],
        gender: GENDER[word],
        said: word,
      }, i + 1]);
    }
    if (pronouns === OBJECTS && word in SELVES) {
      found.push([{
        type: 'pronoun',
        base: SELVES[word],
        gender: GENDER[word],
        said: word,
        own: true,
      }, i + 1]);
    }
    if (['this', 'that'].includes(word)) {
      found.push([{
        type: 'noun',
        word: 'rarka',
        label: 'thing',
        which: 'ul',
        qualities: [],
        notes: [],
      }, i + 1]);
    }
    const pair = this.low.slice(i, i + 2).join(' ');
    const whole = [pair, word].find((text) => text in EVERYONE);
    if (whole) {
      const [noun, which] = EVERYONE[whole];
      found.push([{
        type: 'noun',
        word: noun,
        label: noun === 'narya' ? 'person' : 'thing',
        which,
        qualities: [],
        notes: [],
      }, i + whole.split(' ').length]);
    }
    found.forEach(([, j]) => { this.reached = Math.max(this.reached, j); });

    return [...found, ...this.name(i), ...this.full(i)];
  }

  joined(i, pronouns) {
    return then(this.one(i, pronouns), (first, j) => {
      const link = { and: 'ax', or: 'ex' }[this.low[j]];
      const rest = link ? this.joined(j + 1, pronouns) : [];

      // "all the doors and windows" means all of both.
      const spread = (second) => (['al', 'ul'].includes(first.which)
        && second.plural && !second.which && !second.owner && !second.count
        ? { ...second, which: first.which } : second);

      return [[first, j], ...map(rest, (second) => ({
        type: 'pair', link, items: [first, spread(second)],
      }))];
    });
  }

  /** "Only the child". Next to a verb, "only" can point at anything. */
  only(i, pronouns) {
    if (!this.at(i, 'only')) return [];

    return this.one(i + 1, pronouns)
      // "Only two" is no more than two. Larni says two and nothing else.
      .filter(([n]) => !n.count
        && !['al', 'no', 'any', 'el'].includes(n.which))
      .map(([noun, j]) => [{ ...noun, only: true }, j]);
  }

  subject(i) {
    return [...this.joined(i, PRONOUNS), ...this.only(i, PRONOUNS)];
  }

  /** An object, or the gap a question or "that I saw" leaves behind. */
  object(i, gap) {
    return [
      ...this.joined(i, OBJECTS),
      ...this.only(i, OBJECTS),
      ...(gap ? [[{ ...gap, gap: true }, i]] : []),
    ];
  }

  place(i) {
    return this.look(i, 'place').flatMap(([entry, j]) => (
      this.joined(j, OBJECTS)
        .filter(([noun]) => !NO_PLACE.includes(noun.word)
          && !['no', 'any', 'el'].includes(noun.which)
          // "Broken by the child" doesn't mean near the child.
          && !(this.low[i] === 'by' && isAlive(noun))
          && noun.type !== 'pair' && !noun.own && !noun.relative
          && !noun.ownedBy && !noun.qualities?.length && !noun.count)
        .map(([noun, k]) => [{ word: entry.nulsa, noun }, k])
    ));
  }

  /** Adverbs, times and places after the verb, in any order. */
  tail(i) {
    const one = [
      ...map(this.look(i, 'manner', 'base'), (e) => ({
        manner: role(e.nulsa, 'i'),
      })),
      ...map(this.look(i, 'setting'), (e) => ({
        setting: e.nulsa, notes: [e.note],
      })),
      ...map(this.everyTime(i), (setting) => ({ setting })),
      ...map(this.place(i), (place) => ({ place })),
      ...(this.at(i, 'yet') ? [[{ yet: true }, i + 1]] : []),
      ...(this.at(i, 'anymore') ? [[{ anymore: true }, i + 1]] : []),
      ...(this.at(i, 'any more') ? [[{ anymore: true }, i + 2]] : []),
    ];

    return [[[], i], ...then(one, (item, j) => (
      map(this.tail(j), (rest) => [item, ...rest])
    ))];
  }

  everyTime(i) {
    if (!this.at(i, 'every', 'each', 'this')) return [];
    const which = this.low[i] === 'this' ? 'ul' : 'al';
    const times = ['kana', 'rata', 'fasa', 'palontampa', 'kanonmala',
      'saspankanontalta', 'karmontampa', 'ralpontampa'];

    return this.look(i + 1, 'noun', 'base')
      .filter(([entry]) => times.includes(entry.nulsa))
      .map(([entry, j]) => [`${which} ${role(entry.nulsa, 'i')} ux`, j]);
  }

  clauseAfter(i, gap) {
    const start = this.at(i, 'that') ? i + 1 : i;

    // "I saw Tom and he smiled" doesn't say that I saw them both smile.
    return gap ? [] : this.clause(start).filter(
      ([clause]) => start > i || clause.subject?.type !== 'pair',
    );
  }

  /** "With my friend" makes two people do it. "With a knife" doesn't. */
  company(i, gap, entry) {
    // To fight with somebody is to fight against them.
    const isAgainst = entry.nulsa === 'safa';
    if (gap || isAgainst || !this.at(i, 'with')) return [];
    const people = ['narya', 'parna', 'fampa', 'rafa', 'rarma'];
    const isPerson = (noun) => noun.type === 'name'
      || (noun.type === 'pronoun' && !noun.own)
      || people.includes(rootsOf(noun.word ?? 'maka').at(-1));

    return map(
      this.one(i + 1, OBJECTS).filter(([noun]) => isPerson(noun)),
      (noun) => ({ with: noun }),
    );
  }

  /** What follows a verb, by the frames in its entry. */
  complements(entry, i, gap) {
    const home = {
      type: 'noun', word: 'narpa', qualities: [], notes: ['Said as “house”.'],
    };
    const to = (j) => [
      ...(this.at(j, 'to')
        ? this.object(j + 1, gap).filter(([n]) => !n.gap) : []),
      ...(this.at(j, 'home') ? [[home, j + 1]] : []),
    ];
    // "for a child" joins the noun before it. "for my child" can't.
    const forWhom = (j) => (this.at(j, 'for')
      ? this.joined(j + 1, OBJECTS).filter(([n]) => (
        n.type !== 'noun' || n.owner || ['the', 'ul', 'al'].includes(n.which)
      )) : []);
    const alone = () => [[{}, i], ...this.company(i, gap, entry)];
    const rules = {
      e: () => [...alone(), ...(entry.nulsa === 'sasta'
        ? [] : map(forWhom(i), (u) => ({ u })))],
      o: () => [[{}, i]],
      W: () => [[{}, i]],
      // "Eat every day" is about when, and not about what.
      eo: () => (entry.frame.split('+').includes('e')
        && this.everyTime(i).length ? [] : then(this.object(i, gap), (o, j) => [
        [{ o }, j], ...map(forWhom(j), (u) => ({ o, u })),
      ])),
      eu: () => [...alone(), ...then(to(i), (u, j) => [
        [{ u }, j],
        ...map(this.company(j, gap, entry), (found) => ({ ...found, u })),
      ])],
      oe: () => map(this.object(i, gap), (e) => ({ e })),
      eou: () => [
        ...then(this.object(i, gap), (o, j) => [
          // "Show me" shows something to me.
          [o.type === 'pronoun' && !o.gap && ['partontaha', 'farma', 'masa',
            'farnunfarma', 'salkenfarma'].includes(entry.nulsa)
            ? { u: o } : { o }, j],
          ...map(to(j), (u) => ({ o, u })),
        ]),
        ...then(this.joined(i, OBJECTS), (u, j) => (
          map(this.object(j, gap), (o) => ({ u, o }))
        )),
      ],
      euo: () => then(this.joined(i, OBJECTS), (u, j) => [
        ...map(this.object(j, gap), (o) => ({ u, o })),
        ...map(this.clauseAfter(j, gap), (on) => ({ u, on })),
      ]),
      that: () => map(this.clauseAfter(i, gap), (on) => ({ on })),
      // "Let him sleep", "allow him to sleep". "Let's sleep" is a request.
      lets: () => (gap ? [] : then(this.joined(i, OBJECTS), (who, j) => {
        const isLet = entry.english === 'let';
        if (!isLet && !this.at(j, 'to')) return [];

        return map(
          this.verb(isLet ? j : j + 1, 'base', notSubject(who)),
          (on) => ({ on }),
        );
      })),
    };

    return entry.frame.split('+').flatMap((frame) => map(
      rules[frame](),
      (found) => ({ ...found, frame }),
    ));
  }

  /** A verb and everything after it. Form is base, ing, part or finite. */
  verb(i, form, subject, gap) {
    const wanted = {
      many: ['base', 'past'], one: ['s', 'past'],
    }[form] ?? [form];
    const early = [[[], i], ...map(
      this.look(i, 'manner', 'base'),
      (e) => [{ manner: role(e.nulsa, 'i') }],
    )];
    const main = then(early, (before, j) => then(
      this.look(j, 'verb', ...wanted),
      (entry, k) => then(
        this.complements(entry, k, gap),
        // After "that ...", a time or place belongs to the inner clause.
        (found, m) => map(found.on ? [[[], m]] : this.tail(m), (after) => ({
          ...found,
          subject,
          kind: 'verb',
          word: entry.nulsa.split(' ').at(-1),
          // Part of the word, as in "lati lawa". Nothing may split them.
          fixed: entry.nulsa.split(' ').slice(0, -1),
          notes: [entry.note],
          past: entry.form === 'past',
          tail: [...before, ...after],
          ...(found.with && { together: true }),
        })),
      ),
    ));
    const chained = this.look(i, 'verb', ...wanted).flatMap(([entry, j]) => {
      const word = BEFORE_VERB[entry.english];
      if (!word) return [];
      const next = [
        ...(this.at(j, 'to') ? this.verb(j + 1, 'base', subject, gap) : []),
        ...(['mali', 'sarmi'].includes(word)
          ? this.verb(j, 'ing', subject, gap) : []),
        ...(this.at(j, 'to be') ? this.state(j + 2, subject, gap) : []),
      ];
      const same = map(next, (clause) => ({
        ...clause,
        past: entry.form === 'past',
        helpers: [word, ...(clause.helpers ?? [])],
      }));
      const other = entry.english === 'want' && !gap
        ? then(this.joined(j, OBJECTS), (who, k) => (this.at(k, 'to')
          ? map(this.verb(k + 1, 'base', notSubject(who)), (on) => ({
            subject,
            on,
            kind: 'verb',
            frame: 'that',
            word: 'naha',
            notes: [],
            past: entry.form === 'past',
            tail: [],
          }))
          : []))
        : [];

      return [...same, ...other];
    });

    return [...main, ...chained];
  }

  /** What follows "is": a quality, a noun, a place or a deed. */
  state(i, subject, gap) {
    const base = { subject, notes: [], tail: [] };
    const end = (found) => then(found, (clause, j) => map(
      this.tail(j),
      (tail) => ({ ...clause, tail }),
    ));
    const degree = { very: 'mawi', too: 'maponnami' }[this.low[i]];
    if (degree) this.at(i, this.low[i]);
    const qualities = this.look(degree ? i + 1 : i, 'quality', 'base').map(
      ([e, j]) => [{
        ...base,
        kind: 'state',
        word: e.nulsa,
        frame: e.frame,
        notes: [e.note],
        helpers: degree ? [degree] : [],
      }, j],
    ).flatMap(([clause, j]) => [
      [clause, j],
      ...(!degree && clause.word !== 'tarpa' && this.at(j, 'enough')
        ? [[{ ...clause, helpers: ['tarpi'] }, j + 1]] : []),
    ]);
    const minded = then(
      qualities.filter(([c]) => c.word === 'tarma'),
      (clause, j) => (this.at(j, 'of')
        ? map(this.object(j + 1, gap), (o) => ({ ...clause, o })) : []),
    );
    const glad = then(
      qualities.filter(([c]) => ['kapa', 'marna'].includes(c.word)),
      (clause, j) => (this.at(j, 'to')
        ? map(this.verb(j + 1, 'base', subject), (why) => ({
          ...clause, back: ['en', why],
        })) : []),
    );
    const compared = this.look(i, 'quality', 'more').flatMap(([e, j]) => (
      this.at(j, 'than')
        ? map(this.joined(j + 1, { ...PRONOUNS, ...OBJECTS }), (o) => ({
          ...base,
          kind: 'verb',
          frame: 'eo',
          word: 'nama',
          o,
          notes: [e.note],
          helpers: [role(e.nulsa, 'i')],
        }))
        : []
    ));
    const nouns = this.noun(i)
      .filter(([n]) => !n.ownedBy && [undefined, 'a', 'the'].includes(n.which))
      .map(([noun, j]) => [{
        ...base, kind: 'state', frame: 'o', is: noun, notes: noun.notes,
      }, j]);
    const names = map(this.name(i), (is) => ({
      ...base, kind: 'state', frame: 'o', is,
    }));
    const places = map(this.place(i), (place) => ({
      ...base, kind: 'place', place,
    }));
    const settings = map(this.look(i, 'setting'), (e) => ({
      ...base,
      kind: 'verb',
      frame: 'o',
      word: 'kaya',
      tail: [{ setting: e.nulsa, notes: [e.note] }],
    }));

    return [
      ...glad,
      ...end([
        ...qualities, ...minded, ...compared, ...nouns, ...names, ...places,
      ]),
      ...settings,
      ...this.verb(i, 'ing', subject, gap),
    ];
  }

  /** Words between a helping verb and the main one. */
  middle(i) {
    const list = [
      ['not', { no: 'ak' }], ['never', { no: 'ak', never: true }],
      ['no longer', { no: 'ek' }], ['still', { no: 'ak ek' }],
      ['already', { no: 'ak uk' }], ['almost', { helper: 'kaski' }],
      ['only seem to', { no: 'ik' }], ['only seems to', { no: 'ik' }],
      ['always', { setting: 'al tampi ux' }],
      ['often', { setting: 'panyi tampi ux' }],
    ];

    return [[{}, i], ...list.filter(([text]) => this.at(i, text))
      .map(([text, found]) => [found, i + text.split(' ').length])];
  }

  /** The predicate once a helping verb has been read. */
  helped(helper, i, subject, gap) {
    return then(this.middle(i), (mid, j) => {
      const same = (clause) => ({
        ...clause, ...mid, past: helper === 'past',
      });
      if (helper === 'be') {
        const going = this.at(j, 'going to')
          ? this.verb(j + 2, 'base', subject, gap) : [];

        const allowed = this.at(j, 'allowed to')
          ? this.verb(j + 2, 'base', subject, gap) : [];

        return [
          ...map(this.state(j, subject, gap), (c) => ({ ...c, ...mid })),
          ...map(going, (c) => ({ ...c, ...mid, future: true })),
          ...map(allowed, (c) => ({
            ...c,
            force: mid.no ? 'em ak' : 'ak em ak',
            isAllowed: true,
            refuse: Object.keys(mid).some((key) => key !== 'no')
              || ![undefined, 'ak'].includes(mid.no) ? LOSES : undefined,
          })),
        ];
      }
      if (helper === 'have') {
        const been = this.at(j, 'been')
          ? this.state(j + 1, subject, gap) : [];

        return map(
          [...this.verb(j, 'part', subject, gap), ...been],
          (c) => ({ ...c, ...mid, past: true }),
        );
      }
      const base = [
        ...this.verb(j, 'base', subject, gap),
        ...(this.at(j, 'be') ? this.state(j + 1, subject, gap) : []),
      ];
      if (helper === 'should') {
        // "Ak paspi" only denies the advice. This advises against it.
        return map(base, (c) => (Object.keys(mid).length ? {
          kind: 'verb',
          word: 'paspa',
          on: { ...c, ...mid },
          should: c,
          notes: [],
          tail: [],
        } : {
          ...c, should: c, helpers: ['paspi', ...(c.helpers ?? [])],
        }));
      }
      const force = {
        can: (c) => ({ ...c, helpers: ['kati', ...(c.helpers ?? [])] }),
        will: (c) => ({ ...c, future: true }),
        must: (c) => ({ ...c, force: mid.no ? 'em ak' : 'em' }),
        may: (c) => ({
          ...c,
          force: 'ak em ak',
          refuse: mid.no && '“May not” can forbid or only doubt. Say “must '
            + 'not” or “will probably not”.',
        }),
      }[helper];
      if (force) {
        const isDuty = ['must', 'may'].includes(helper);
        const plain = isDuty ? {} : mid;
        const isMore = isDuty && Object.keys(mid).some((key) => key !== 'no');
        if (isMore) {
          return map(base, (c) => ({ ...c, refuse: LOSES }));
        }

        return mid.no && mid.no !== 'ak' && plain !== mid
          ? []
          : map(base, (c) => ({ ...force({ ...c }), ...plain }));
      }

      return map(base, same);
    });
  }

  /** Helping verbs: what each one is called above. */
  helper(i) {
    const word = this.low[i];
    if (word === "'s") return [['be', i + 1, '']];
    if (word in DOES) return [[DOES[word] || 'do', i + 1]];
    if (word in BE && word !== 'be') return [['be', i + 1, BE[word]]];
    const same = {
      can: 'can', could: 'can', will: 'will', shall: 'will', must: 'must',
      may: 'may', should: 'should', have: 'have', has: 'have', had: 'have',
    }[word];

    return same ? [[same, i + 1]] : [];
  }

  /** Does this subject go with "sleep", and not with "sleeps"? */
  isMany(subject) {
    if (subject.type === 'pair') return subject.link === 'ax';
    if (subject.type === 'pronoun') {
      return subject.isMany ?? !['he', 'she', 'it', 'who', 'what'].includes(
        subject.said,
      );
    }

    return Boolean(subject.plural);
  }

  /** A verb that agrees with its subject, with or without a helper. */
  finite(i, subject, gap) {
    const helped = this.helper(i).flatMap(([helper, j, tense]) => (
      this.helped(helper, j, subject, gap).map(([c, k]) => [
        tense ? { ...c, past: true } : c, k,
      ])
    ));
    const plain = then(this.middle(i), (mid, j) => (
      mid.no === 'ak' && !mid.never ? [] : map(
        this.verb(j, this.isMany(subject) ? 'many' : 'one', subject, gap),
        (c) => ({ ...c, ...mid }),
      )
    ));
    const duty = this.at(i, 'have to', 'has to')
      ? map(this.verb(i + 2, 'base', subject, gap), (c) => ({
        ...c, force: 'em',
      }))
      : [];
    const noDuty = this.at(i, 'do not have to', 'does not have to')
      ? map(this.verb(i + 4, 'base', subject, gap), (c) => ({
        ...c, force: 'ak em',
      }))
      : [];

    return [...helped, ...plain, ...duty, ...noDuty];
  }

  there(i) {
    if (!this.at(i, 'there is', 'there are', 'there was', 'there were')) {
      return [];
    }
    const no = this.at(i + 2, 'not') ? 'ak' : undefined;

    const what = this.joined(no ? i + 3 : i + 2, {})
      .filter(([noun]) => noun.relative?.kind !== 'place');

    return then(what, (subject, j) => map(
      this.tail(j),
      (tail) => ({
        subject,
        kind: 'verb',
        frame: 'o',
        word: 'kaya',
        notes: [],
        no,
        // "Not enough water" denies the "enough".
        isLate: Boolean(no),
        tail,
        past: ['was', 'were'].includes(this.low[i + 1]),
      }),
    ));
  }

  clause(i) {
    const early = [[[], i], ...then(
      [
        ...map(this.look(i, 'setting'), (e) => ({
          setting: e.nulsa, notes: [e.note],
        })),
        ...map(this.everyTime(i), (setting) => ({ setting })),
        ...map(this.place(i), (place) => ({ place })),
      ],
      (item, j) => [[
        [{ ...item, isFirst: true }], this.at(j, ',') ? j + 1 : j,
      ]],
    )];

    return then(early, (before, j) => [
      ...then(this.subject(j), (subject, k) => this.finite(k, subject)),
      ...this.there(j),
    ].map(([clause, k]) => [
      { ...clause, tail: [...before, ...clause.tail] }, k,
    ]));
  }

  /** A clause with "because", "if" or "so that" on either side. */
  whole(i) {
    const words = { because: 'en', if: 'an', 'so that': 'un' };
    const key = Object.keys(words).find((text) => this.at(i, text));
    const first = key ? then(
      this.clause(i + key.split(' ').length),
      (part, j) => map(
        this.clause(this.at(j, ',') ? j + 1 : j),
        (main) => ({ ...main, front: [words[key], part] }),
      ),
    ) : [];
    const after = then(this.clause(i), (main, j) => {
      const next = Object.keys(words).find((text) => this.at(j, text));

      return next ? map(
        this.clause(j + next.split(' ').length),
        (part) => ({ ...main, back: [words[next], part] }),
      ) : [];
    });

    return [...first, ...this.clause(i), ...after];
  }

  question(i) {
    const xo = { type: 'pronoun', base: 'x', said: 'who' };
    const asked = (clause) => ({
      ...clause,
      opener: 's',
      ...(clause.force && {
        refuse: 'Nulsa can’t ask with “must” or “may” yet.',
      }),
    });
    const inverted = (j, gap, extra) => this.helper(j).flatMap(
      ([helper, k, tense]) => {
        const no = this.at(k, 'not');

        return then(
          this.subject(no ? k + 1 : k),
          (subject, m) => this.helped(helper, m, subject, gap),
        ).filter(([c]) => !gap || usesGap(c)).map(([c, m]) => [asked({
          ...c,
          ...(no && { no: 'ak' }),
          past: Boolean(c.past || tense),
          tail: [...(extra ? [{ setting: extra }] : []), ...c.tail],
        }), m]);
      },
    );
    const found = inverted(i);
    if (this.at(i, 'who', 'what')) {
      found.push(...map(
        this.finite(i + 1, xo).filter(([c]) => !c.is),
        asked,
      ));
      found.push(...inverted(i + 1, xo));
      if (this.at(i + 1, 'is', 'are', 'was', 'were')) {
        found.push(...map(this.subject(i + 2), (subject) => asked({
          subject,
          kind: 'state',
          frame: 'o',
          word: 'xa',
          notes: [],
          tail: [],
        })));
      }
    }
    if (this.at(i, 'which', 'what')) {
      found.push(...then(this.noun(i + 1, { bare: true }), (noun, j) => {
        const which = { ...noun, owner: { base: 'x' } };

        return [
          ...map(this.finite(j, which), asked), ...inverted(j, which),
        ];
      }));
    }
    if (this.at(i, 'how long')) {
      found.push(...inverted(i + 2, null, 'xi tamponmansi ux'));
    }
    if (this.at(i, 'how many', 'how much')) {
      found.push(...then(this.noun(i), (noun, j) => [
        ...map(this.finite(j, noun), asked), ...inverted(j, noun),
      ]));
    }
    if (this.at(i, 'when')) {
      found.push(...inverted(i + 1, null, 'xi tampi ux'));
    }
    if (this.at(i, 'why')) found.push(...inverted(i + 1, null, 'en xa ux'));
    if (this.at(i, 'where')) {
      found.push(...inverted(i + 1, null, 'xi paxi ux'));
      if (this.at(i + 1, 'is', 'are')) {
        found.push(...map(this.subject(i + 2), (subject) => asked({
          subject,
          kind: 'verb',
          frame: 'o',
          word: 'kaya',
          notes: [],
          tail: [{ setting: 'xi paxi ux' }],
        })));
      }
    }

    return found;
  }

  /** "Go home", "don't fall", "let's eat". */
  request(i) {
    const you = { type: 'pronoun', base: 'y' };
    const asked = (clause) => ({ ...clause, opener: 'um' });
    const no = this.at(i, 'do not');
    const never = this.at(i, 'never');
    const start = i + (no ? 2 : Number(never));
    const mid = { ...(no && { no: 'ak' }), ...(never && { no: 'ak', never }) };
    const us = this.at(i, 'letus', 'let us') ? this.verb(
      this.at(i, 'letus') ? i + 1 : i + 2,
      'base',
      { type: 'pronoun', base: 'w' },
    ) : [];
    const be = this.at(start, 'be') ? this.state(start + 1, you) : [];

    const front = i === 0 && this.at(i, 'if')
      ? then(this.clause(1), (part, j) => map(
        this.request(this.at(j, ',') ? j + 1 : j),
        (main) => ({ ...main, front: ['an', part] }),
      )) : [];

    return map(
      [...this.verb(start, 'base', you), ...be],
      (c) => asked({ ...c, ...mid }),
    ).concat(map(us, asked), front);
  }

  /** "I don't know if it is raining" denies the knowing. */
  unknown(i) {
    const starts = [
      'i do not know if', 'i do not know whether', 'i can not say if',
      'i can not say whether', 'i can not tell if', 'i can not tell whether',
    ];
    const start = starts.find((text) => this.at(i, text));

    return start ? map(
      this.clause(i + start.split(' ').length),
      (clause) => ({ ...clause, unknown: true }),
    ) : [];
  }

  sentence(isQuestion) {
    const last = this.words.length;
    const please = this.at(0, 'please') ? 1 : 0;
    const polite = this.low.at(-1) === 'please';
    let end = polite ? last - 1 : last;
    if (this.low[end - 1] === ',') end -= 1;
    if (polite) this.reached = Math.max(this.reached, 1);
    const found = isQuestion
      ? this.question(0)
      : [
        ...(please || polite ? [] : [...this.unknown(0), ...this.whole(0)]),
        ...this.request(please),
      ];

    const whole = found.filter(([, j]) => j === end).map(([clause]) => clause);
    // "It's cold" can be the weather, with nothing being cold.
    const weather = ['karma', 'ralpa', 'tarka', 'rawa'];
    const isAir = (c) => c.subject?.said === 'it' && c.kind === 'state'
      && weather.includes(c.word);

    return [
      ...whole.filter(isAir).map((c) => ({ ...c, frame: 'W' })), ...whole,
    ];
  }
}

/** Turns one clause into Nulsa. Collects what it had to leave out or ask. */

/** Words we have no entry for. */
export function unknownWords(english) {
  const known = new Set([...english.index.keys()].flatMap(
    (text) => text.split(' '),
  ));

  return english.words.filter((word, i) => (
    /^[A-Za-z]/.test(word) && !SMALL.has(english.low[i])
      && !known.has(english.low[i]) && !english.isName(i)
  ));
}

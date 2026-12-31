// Reads Nulsa back in plain English. It works from the parsed Nulsa alone and
// never sees what somebody typed, so it can show a wrong translation.
import { rootsOf, trees } from './nulsa.mjs';
import {
  ing, more, past, plural,
} from './englishForms.mjs';
import { RESPECTS } from './words.mjs';

const PLACES = {
  taspa: 'in',
  farka: 'on or above',
  rara: 'under',
  laha: 'near',
  kampa: 'outside',
};
const TIMES = [
  'kana', 'rata', 'fasa', 'tampa', 'palontampa', 'kanonmala', 'karmontampa',
  'ralpontampa', 'saspankanontalta',
];
const CLAIMS = {
  a: '', e: 'I’m told ', i: 'I feel or remember that ',
  o: 'I perceived that ', u: 'I reckon ',
};
const KNOWING = {
  a: 'I’m not claiming that ',
  e: 'Nobody has told me whether ',
  i: 'I don’t feel or remember whether ',
  o: 'From what I perceived, I can’t say whether ',
  u: 'I can’t work out whether ',
};
const BASES = {
  a: '',
  e: ' (Going by what you’ve heard.)',
  i: ' (Going by what you feel or remember.)',
  o: ' (Going by what you’ve perceived.)',
  u: ' (Going by what you reckon.)',
};
const FORCE = {
  am: 'I hereby declare that ', im: 'Imagine that ', om: 'I wish: ',
  um: 'Please: ',
};
const CONTROL = {
  nahi: 'want', lansi: 'try', tari: 'need', mali: 'begin', sarmi: 'continue',
  nari: 'learn', tami: 'hope', rani: 'choose', larpi: 'pretend',
};
/** How much of a thing, or of a quality. */
const AMOUNTS = {
  panya: 'many', panyontarsa: 'few', tarpa: 'enough', maponnama: 'too much',
};
/** Helpers that the English verb says for itself. */
const HELPERS = ['kati', 'sari', 'malki', 'kaski', 'mawi', 'paspi'];
const LINKS = {
  a: 'that is also', e: 'from', i: 'like', o: 'of', u: 'for',
};
const JOINS = { ax: 'and', ex: 'or' };
const OPENS = {
  en: 'because', an: 'if', un: 'so that', on: 'that',
};
const DIGITS = [
  'nalya', 'fanya', 'rarsa', 'kalma', 'tawa', 'pampa', 'saxa', 'saspa',
  'makwa', 'larta',
];

const plain = (word) => `${word.slice(0, -1)}a`;
const isTree = (part) => 'parts' in part;
const texts = (parts) => parts.filter((p) => !isTree(p)).map((p) => p.text);
const withArticle = (text) => `${/^[aeiou]/.test(text) ? 'an' : 'a'} ${text}`;

/** Makes the reader for one word list. */
export function reader(rows) {
  const entries = new Map();
  // Some English words mean two things. "Shown" is a word that doesn't.
  const clear = rows.map((r) => ({ ...r, english: r.shown || r.english }));
  clear.forEach((row) => {
    entries.set(row.nulsa, [...(entries.get(row.nulsa) ?? []), row]);
  });
  const find = (word, ...kinds) => entries.get(word)?.find(
    (row) => kinds.includes(row.kind),
  );
  const settings = new Map(
    rows.filter((r) => r.kind === 'setting').reverse()
      .map((r) => [r.nulsa, r.shown || r.english]),
  );

  /** The dictionary form without respects, and a remark naming them. */
  function bare(word) {
    const roots = rootsOf(plain(word));
    const remarks = roots.map((r) => RESPECTS[r[1]]).filter(Boolean);
    const links = roots.map((r) => r.at(-1));

    return {
      word: roots.map((r, i) => `${r[0]}a${r.slice(2, -1)}${links[i]}`)
        .join('n'),
      remark: remarks.length ? ` (${remarks.join(', ')})` : '',
    };
  }

  function count(word) {
    if (word === 'mansi') return '';
    const digits = rootsOf(plain(word)).map((r) => DIGITS.indexOf(r));

    return digits.includes(-1) ? '' : digits.join('');
  }

  function nounName(word) {
    const known = find(word, 'noun', 'mass');
    if (known) return { name: known.english, isMass: known.kind === 'mass' };
    const quality = find(word, 'quality');
    if (quality) return { name: `${quality.english} thing` };
    const verb = find(word, 'verb');
    if (verb) return { name: `${ing(verb.english)}`, isMass: true };
    const roots = rootsOf(word);
    if (roots.length < 2) return { name: `“${word}”`, isMass: true };
    const last = nounName(roots.at(-1));
    const first = word.slice(0, -roots.at(-1).length - 1);
    const link = LINKS[first.at(-1)];

    const other = nounName(plain(first));
    const whose = other.isMass ? other.name : withArticle(other.name);

    return { ...last, name: `${last.name} ${link} ${whose}` };
  }

  function person(base, isSubject, topic, ending) {
    if (base === 'w') return isSubject ? 'I' : 'me';
    if (base === 'y') return 'you';
    if (base === 'x') {
      return { e: 'who', u: 'whom' }[ending]
        ?? (isSubject ? 'who or what' : 'what');
    }

    return topic ?? 'the one last named';
  }

  function owner(word, name, topic) {
    if (name) return `${name}’s`;

    const whose = topic === 'itself'
      ? 'its own' : `${topic ?? 'the one last named'}’s`;

    return { w: 'my', y: 'your', x: 'which', h: whose }[word[0]];
  }

  class Clause {
    constructor(context) {
      this.context = context;
    }

    quality(tree, { before = true } = {}) {
      const words = tree.parts;
      const found = [];
      words.forEach((w, i) => {
        if (w.kind === 'name') return;
        if (w.kind === 'particle') {
          found.push(JOINS[w.text]);
        }
        else if (w.kind === 'pronoun') {
          const next = words[i + 1];
          found.push(owner(
            w.text,
            next?.kind === 'name' && next.text,
            this.context.topic,
          ));
        }
        else {
          const { word, remark } = bare(w.text);
          if (word === 'mansa' && words[i - 1]?.text === undefined
            && this.asksHowMany) {
            found.push('many or how much');

            return;
          }
          const known = find(word, 'quality') ?? find(word, 'noun', 'mass');
          const name = count(w.text) || AMOUNTS[word]
            || known?.english || nounName(word).name;
          found.push(`${name}${remark}`);
        }
      });

      return before ? found.join(' ') : found;
    }

    noun(tree) {
      const { parts } = tree;
      const others = parts.filter(
        (p) => p.name !== 'quality' || p.parts[0].text !== 'larni',
      );
      if (others.length < parts.length) {
        const found = this.noun({ ...tree, parts: others });

        return {
          ...found,
          text: `only ${found.text}`,
          subject: `only ${found.subject}`,
        };
      }
      const which = texts(parts).filter((t) => /^[aeiou]l$/.test(t));
      const qualities = parts.filter((p) => p.name === 'quality');
      this.asksHowMany = /\bxi mansi\b/.test(
        qualities.flatMap((q) => q.parts).map((p) => p.text).join(' '),
      );
      const head = parts.find((p) => ['word', 'pronoun'].includes(p.kind));
      const name = parts.find((p) => p.kind === 'name');
      if (head.kind === 'pronoun') {
        if (name) this.context.setTopic(name.text);
        const isHere = head.text[0] === 'h' && !name;
        const isGap = isHere && this.context.gap && !this.hasGap;
        if (isGap) this.hasGap = true;
        const topic = this.context.gap ? 'itself' : this.context.topic;

        return {
          text: name?.text ?? person(head.text[0], false, topic, head.text[1]),
          subject: name?.text
            ?? person(head.text[0], true, topic, head.text[1]),
          base: name ? 'n' : head.text[0],
          isGap,
        };
      }
      const { word, remark } = bare(head.text);
      const { name: noun, isMass } = nounName(word);
      const words = qualities.map((q) => this.quality(q)).join(' ')
        .replace('which many or how much', 'how many or how much').split(' ')
        .filter(Boolean);
      const isOwned = qualities.some(
        (q) => q.parts.some((p) => p.kind === 'pronoun'),
      );
      const number = qualities.flatMap((q) => q.parts)
        .map((p) => (p.kind === 'word' ? count(p.text) || (
          bare(p.text).word in AMOUNTS && 'many') : ''))
        .find(Boolean);
      const isPlural = number && number !== '1' && !isMass;
      const [first, ...rest] = noun.split(' ');
      const shown = isPlural
        ? [find(word, 'noun')?.forms || plural(first), ...rest].join(' ')
        : noun;
      const phrase = [...words, shown].join(' ')
        .replace(/too much(?= )/, isPlural ? 'too many' : 'too much') + remark;
      const picks = {
        al: `every ${phrase}`,
        ul: `this ${phrase}`,
        ol: `one ${phrase}, always the same,`,
        il: `${isMass || isPlural || isOwned ? phrase : withArticle(phrase)}, `
          + 'which may differ,',
        el: `some ${phrase}`,
      };
      const pick = which.find((w) => w !== 'el') ?? which[0];
      if (pick === 'il' && which.includes('el')) {
        picks.il = `some ${phrase}, which may differ,`;
      }
      if (pick === 'ol' && which.includes('el')) {
        picks.ol = `some fixed ${phrase}, always the same,`;
      }
      if (pick === 'il' && this.isDenied) picks.il = `any ${phrase}`;
      const single = isMass || number || isOwned ? phrase : withArticle(phrase);
      this.context.setTopic(isOwned ? phrase : `the ${noun}`);
      const inner = parts.find((p) => p.name === 'which');
      const relative = inner ? ` that ${this.relative(inner)}` : '';
      const text = `${pick ? picks[pick] : single}${relative}`;

      return {
        text,
        subject: text,
        base: isPlural ? 'many' : 'n',
        pick,
        phrase,
        isAmount: qualities.flatMap((q) => q.parts).some(
          (p) => p.kind === 'word' && bare(p.text).word in AMOUNTS,
        ),
      };
    }

    relative(tree) {
      const inner = tree.parts.find((p) => p.name === 'clause');

      return new Clause({
        gap: true, topic: 'itself', setTopic() {},
      }).read(inner);
    }

    phrase(tree) {
      const nouns = tree.parts.filter(isTree).map((n) => this.noun(n));
      const link = JOINS[texts(tree.parts)[0]];
      if (nouns.length === 1) return nouns[0];

      return {
        text: nouns.map((n) => n.text).join(` ${link} `),
        subject: nouns.map((n) => n.subject).join(` ${link} `),
        base: link === 'and' ? 'many' : nouns.at(-1).base,
      };
    }

    /** "in a house", from a word that ends in a place. */
    place(word, qualities) {
      const roots = rootsOf(plain(word));
      const where = PLACES[bare(roots.at(-1)).word];
      if (!where) return '';
      if (roots.length === 1) {
        const near = qualities[0]?.parts.find((p) => p.kind === 'pronoun');
        if (!near) return '';
        const name = qualities[0].parts.find((p) => p.kind === 'name');

        return `${where} ${name?.text
          ?? person(near.text[0], false, this.context.topic)}`;
      }
      if (roots.at(-2).at(-1) !== 'o') return '';
      const inner = plain(word).slice(0, -roots.at(-1).length - 1);
      const { name, isMass } = nounName(bare(plain(inner)).word);
      const own = qualities.map((q) => this.quality(q)).join(' ');
      if (own) return `${where} ${own} ${name}`;

      return `${where} ${isMass ? name : withArticle(name)}`;
    }

    setting(tree) {
      const words = texts(tree.parts);
      const qualities = tree.parts.filter((p) => p.name === 'quality');
      const flat = tree.parts.flatMap((p) => (isTree(p) ? p.parts : [p]))
        .map((p) => p.text).join(' ');
      const which = words.find((w) => /^[aeiou]l$/.test(w));
      const last = qualities.at(-1).parts.at(-1);
      const rest = qualities.slice(0, -1);
      const { word } = bare(last.text);
      const place = last.kind === 'word' ? this.place(last.text, rest) : '';
      const pick = {
        al: 'every', ul: 'this', ol: 'one fixed', il: 'a', el: 'some',
      }[which];
      if (place) {
        return pick ? place.replace(/^(\S+) an? /, `$1 ${pick} `) : place;
      }
      if (settings.has(flat)) return settings.get(flat);
      if (flat === 'xi tampi ux') return 'at what time';
      if (flat === 'xi tamponmansi ux') return 'for how long';
      if (flat === 'xi paxi ux') return 'in what place';
      const { name } = nounName(word);
      const own = rest.map((q) => this.quality(q)).join(' ');
      if (TIMES.includes(word)) {
        return [pick ?? 'at a', own, name].filter(Boolean).join(' ');
      }

      return `(${[pick, own, name].filter(Boolean).join(' ')})`;
    }

    /** The English verb whose frame has the parts this clause has. */
    verbFor(word, found) {
      const verbs = (entries.get(word) ?? []).filter((r) => r.kind === 'verb');
      const has = ['e', 'o', 'u'].filter((v) => found[v]).join('');
      const sorted = (letters) => [...letters].sort().join('');
      const fits = (row) => row.frame.split('+').some(
        (f) => (['that', 'lets'].includes(f) ? found.on
          : [f, f.replace('u', '')].some((g) => sorted(g) === sorted(has))),
      );

      return verbs.find(fits) ?? verbs[0];
    }

    /** The verb phrase: its head verb, the rest, and which part leads. */
    predicate(does, found) {
      const head = does.parts.filter((p) => !isTree(p));
      const last = head.find((p) => p.kind !== 'name');
      const name = head.find((p) => p.kind === 'name');
      const qualities = does.parts.filter((p) => p.name === 'quality');
      const { e, o, u } = found;
      const be = { verb: 'be' };
      if (last.kind === 'pronoun') {
        const what = name?.text ?? {
          x: 'what', w: 'me', y: 'you', h: 'so',
        }[last.text[0]];

        return { ...be, rest: what, lead: o ?? e };
      }
      const { word, remark } = bare(last.text);
      const place = this.place(last.text, qualities);
      if (place && !find(word, 'noun')) {
        return { ...be, isWhere: true, rest: place, lead: o ?? e };
      }
      const helpers = qualities.flatMap((q) => q.parts).map((p) => p.text);
      // "Lati lawa", love slightly, is how to say like.
      const pair = `${helpers.at(-1)} ${word}`;
      const isPair = entries.has(pair);
      const verb = this.verbFor(isPair ? pair : word, found);
      const quality = find(word, 'quality');
      const noun = find(word, 'noun', 'mass');
      const isGiven = verb?.frame.includes('u');
      const to = u && !u.isGap ? `${isGiven ? 'to' : 'for'} ${u.text}` : '';
      const isSelf = (n) => ['w', 'y'].includes(n.base) && n.base === e?.base;
      const self = { w: 'myself', y: 'yourself' };
      const object = (n) => {
        if (!n || n.isGap) return '';

        return isSelf(n) && n !== e ? self[n.base] : n.text;
      };
      const say = (...words) => words.filter(Boolean).join(' ') + remark;
      const used = isPair ? [helpers.at(-1)] : [];
      const frames = verb?.frame.split('+') ?? [];
      if (word === 'nama') {
        const by = find(plain(helpers.at(-1) ?? ''), 'quality');

        return {
          ...be,
          used: by ? [helpers.at(-1)] : [],
          rest: say(by ? more(by.english) : 'more', 'than', object(o), to),
          lead: e,
        };
      }
      if (word === 'kaya') {
        return found.where
          ? { ...be, isWhere: true, rest: say(to), lead: o }
          : { ...be, isThere: true, rest: say(object(o), to), lead: o };
      }
      if (frames[0] === 'W' && !e && !o) {
        return { ...be, rest: `${ing(verb.english)}${remark}`, isIt: true };
      }
      const mindful = quality?.frame === 'e';
      if (word === 'paspa' && !e && !o && found.on) {
        return { ...be, rest: 'advisable', isIt: true };
      }
      const described = noun && helpers.some((w) => !(w in CONTROL)
        && ![...HELPERS, 'pansi'].includes(w)
        && find(plain(w), 'quality'));
      if (quality && !described && (mindful ? e : o && !(e && verb))) {
        // Nulsa says "the door is open" and "the door opens" the same way.
        const isThird = !['w', 'y', 'many'].includes(o?.base);
        const deed = !mindful && frames.includes('o')
          ? `(or ${isThird ? plural(verb.english) : verb.english})` : '';

        return {
          ...be,
          rest: say(
            quality.english,
            mindful && o && `of ${object(o)}`,
            to,
            deed,
          ),
          lead: mindful ? e : o,
          isQuality: true,
        };
      }
      if (verb && e) {
        const [first, ...more2] = verb.english.split(' ');

        return {
          verb: first,
          row: verb,
          rest: say(...more2, object(o), to),
          lead: e,
          used,
        };
      }
      if (verb && o && frames.includes('o')) {
        return { verb: verb.english, row: verb, rest: say(to), lead: o };
      }
      if (verb && o) {
        const [first, ...more2] = verb.english.split(' ');
        const part = verb.forms.split(' ')[1] ?? past(first);

        return { ...be, rest: say(part, ...more2, to), lead: o };
      }
      if (quality && !described) {
        return {
          ...be, rest: say(quality.english), isIt: true, isQuality: true,
        };
      }
      if (noun || !verb) {
        const { name: called, isMass } = nounName(word);
        const own = qualities.map((q) => this.quality(q)).join(' ');
        const isOwned = qualities.some(
          (q) => q.parts.some((p) => p.kind === 'pronoun'),
        );
        const whole = [own, called].filter(Boolean).join(' ');

        return {
          ...be,
          used: helpers,
          rest: say(isMass || isOwned ? whole : withArticle(whole)),
          lead: o ?? e,
          isIt: !o && !e,
        };
      }

      return { ...be, rest: ing(verb.english), isThere: true };
    }

    finite(said, qualities, allDenials, often) {
      const { force } = this.context;
      const denials = force === 'may' ? allDenials.slice(1) : allDenials;
      const { lead, used = [] } = said;
      let { verb, rest, row } = said;
      const words = qualities.flatMap((q) => q.parts)
        .filter((p) => p.kind === 'word').map((p) => p.text)
        .filter((w) => !used.includes(w));
      const degree = said.isQuality
        && { maponnami: 'too', tarpi: 'enough' }[words.find((w) => (
          ['maponnami', 'tarpi'].includes(w)))];
      const manners = words.filter((w) => !(w in CONTROL)
        && !HELPERS.includes(w)
        && !(degree && ['maponnami', 'tarpi'].includes(w)));
      const tail = manners.map((w) => {
        const known = find(plain(w), 'manner');
        if (w === 'raxi') return 'together';
        if (w === 'faski') return 'with water';

        return known?.english ?? `in a ${nounName(plain(w)).name} way`;
      });
      if (words.includes('mawi')) {
        if (said.isQuality) rest = `very ${rest}`;
        else tail.push('greatly');
      }
      if (degree) rest = degree === 'too' ? `too ${rest}` : `${rest} enough`;
      rest = [rest, ...tail].filter(Boolean).join(' ');
      words.filter((w) => w in CONTROL).reverse().forEach((w) => {
        rest = `to ${verb} ${rest}`.trim();
        verb = CONTROL[w];
        row = undefined;
      });
      const isBe = verb === 'be';
      const base = lead?.isGap ? 'n' : lead?.base;
      const isFirst = base === 'w';
      const isMany = base === 'y' || base === 'many';
      const am = isFirst ? 'am' : isMany && 'are';
      const is = am || 'is';
      const third = !isFirst && !isMany;
      const does = third ? 'does' : 'do';
      const has = verb === 'have' ? 'has' : plural(verb);
      const now = third ? has : verb;
      const no = denials.join(' ');
      const almost = words.includes('kaski') ? 'almost ' : '';
      // "Ak paspi" only denies the advice. "Should not" would say more.
      if (words.includes('paspi') && no) {
        return `${is} under ${no === 'ak' ? 'no' : `(${no})`} advice to `
          + `${verb} ${rest}`;
      }
      const modal = [
        force === 'must' && force,
        words.includes('paspi') && 'should',
        words.includes('sari') && 'will',
        words.includes('kati') && 'can',
      ].filter(Boolean);
      const adverb = often ? `${often} ` : {
        ek: 'no longer ', 'ak ek': 'still ', 'ak uk': 'already ',
      }[no] ?? '';
      const not = { ak: 'not ', uk: 'not yet ' }[no] ?? '';
      if (this.context.isRequest && ['w', 'y'].includes(base)) {
        const never = often === 'never'
          ? 'never ' : no && { ak: 'don’t ', ek: 'no longer ' }[no];

        return `${base === 'w' ? 'let’s ' : ''}${never ?? ''}${verb} ${rest}`;
      }
      if (force === 'may') return `${is} allowed to ${not}${verb} ${rest}`;
      if (no === 'ik') {
        return `only ${third ? 'seems' : 'seem'} to ${verb} ${rest}`;
      }
      if (modal.length) {
        const last = { can: 'be able to', will: 'later' }[modal[1]];
        const first = [modal[0], last].filter(Boolean).join(' ');

        return `${first} ${not}${adverb}${almost}${verb} ${rest}`;
      }
      if (words.includes('malki')) {
        const was = isMany ? 'were' : 'was';
        if (isBe) return `${was} ${not}${adverb}${almost}${rest}`;
        const did = row?.forms.split(' ')[0] || past(verb);

        return not
          ? `did ${not}${verb} ${rest}`
          : `${adverb}${almost}${did} ${rest}`;
      }
      if (isBe) return `${is} ${not}${adverb}${almost}${rest}`;

      return not
        ? `${does} ${not}${almost}${verb} ${rest}`
        : `${adverb}${almost}${now} ${rest}`;
    }

    read(tree) {
      const denials = [];
      const found = {};
      const early = [];
      const late = [];
      let predicate;
      let isAlways = false;
      tree.parts.forEach((part) => {
        this.isDenied = denials.length > 0;
        if (!isTree(part)) denials.push(part.text);
        else if (part.name === 'predicate') predicate = part;
        else if (part.name === 'phrase') {
          const noun = this.phrase(part);
          const ending = part.parts[0].parts.find(
            (p) => ['word', 'pronoun'].includes(p.kind),
          ).text.at(-1);
          noun.isAfterNo = this.isDenied;
          found[ending] = found[ending]
            ? { ...noun, text: `${found[ending].text} and ${noun.text}` }
            : noun;
        }
        else if (part.name === 'setting') {
          // Under a denial, "every night" belongs after the "not".
          const setting = this.setting(part);
          if (setting === 'always' && !denials.length) isAlways = true;
          else (denials.length ? late : early).push(setting);
        }
        else {
          const word = part.parts[0].text;
          const inner = part.parts.find((p) => p.name === 'clause');
          // A noun inside "if ..." is named first too, so it sets the topic.
          const outer = this.context;
          const context = {
            ...outer, gap: false, force: '', isRequest: false,
          };
          context.setTopic = (text) => {
            outer.setTopic(text);
            context.topic = outer.topic;
          };
          const isWhy = part.parts.length === 3 && word === 'en'
            && inner.parts.length === 1
            && inner.parts[0].parts[0].parts[0].text === 'xa';
          const text = isWhy
            ? 'why' : `${OPENS[word]} ${new Clause(context).read(inner)}`;
          if (word === 'on') found.on = text;
          else if (denials.length || !predicate) early.push(text);
          else late.push(text);
        }
      });
      found.where = tree.parts.some((p) => p.name === 'setting');
      const all = predicate.parts.filter((p) => p.name === 'does')
        .map((does) => {
          const said = this.predicate(does, found);
          const qualities = does.parts.filter((p) => p.name === 'quality');
          const { lead } = said;
          const isNot = denials.join() === 'ak';
          // "Every child does not" would be ambiguous. This says which.
          const isNone = isNot && lead?.pick === 'al' && !lead.isAfterNo;
          const isNotAll = isNot && lead?.pick === 'al' && lead.isAfterNo;
          if (isNone) lead.subject = `no ${lead.phrase}`;
          if (isNotAll) lead.subject = `not every ${lead.phrase}`;
          // "Not enough water is here" isn't "enough water is not here".
          const isFewer = isNot && lead?.isAmount && lead.isAfterNo
            && !said.isThere;
          if (isFewer) lead.subject = `not ${lead.subject}`;
          const isNever = isAlways && isNot;
          const no = isNone || isNotAll || isFewer || isNever
            ? [] : denials;
          const often = isAlways && (isNever ? 'never' : 'always');

          return { said, text: this.finite(said, qualities, no, often) };
        });
      const { said } = all[0];
      const joined = all.map(({ text }) => text)
        .join(` ${JOINS[texts(predicate.parts)[0]]} `);
      let lead = said.lead?.isGap ? '' : said.lead?.subject;
      if (this.context.isRequest && ['w', 'y'].includes(said.lead?.base)) {
        lead = '';
      }
      if (said.isIt) lead = 'it';
      if (said.isThere) lead = 'there';
      // "A bird is near the house", but a reason in front stays there.
      const isReason = (part) => /^(because|if|so that) /.test(part);
      if (this.context.isRequest) late.unshift(...early.splice(0));
      if (said.isWhere) {
        const places = early.filter((part) => !isReason(part));
        early.splice(0, early.length, ...early.filter(isReason));
        late.unshift(...places);
      }
      const start = early.length ? `${early.join(', ')}, ` : '';
      const text = [lead ?? (said.lead ? '' : 'someone or something'), joined,
        found.on, ...late].filter(Boolean).join(' ');

      return `${start}${text}`.replace(/\s+/g, ' ');
    }
  }

  function sentence(tree, context) {
    const openers = tree.parts.filter((p) => p.name === 'opener');
    const before = texts(tree.parts);
    const opener = openers[0].parts[0].text;
    const [source, type] = opener;
    const clause = tree.parts.at(-1);
    const only = clause.parts.filter(isTree);
    const isAnswer = only.length === 1 && only[0].name === 'predicate'
      && only[0].parts[0].parts.at(-1).text === 'ha';
    const isDenied = texts(clause.parts)[0] === 'ak';
    const isRequired = opener === 'em';
    let force = isRequired && !before.length ? 'must' : '';
    if (isRequired && before.join() === 'ak' && isDenied) force = 'may';
    const fresh = {
      topic: context.topic,
      force,
      isRequest: opener === 'um',
      setTopic(text) {
        if (!this.isSet) {
          this.topic = text;
          this.isSet = true;
        }
      },
    };
    const said = isAnswer
      ? `${texts(clause.parts).includes('ak') ? 'no' : 'yes'}`
      : new Clause(fresh).read(clause);
    Object.assign(context, { topic: fresh.topic });
    const tidied = said.replace(/,+(?=\s*$)/, '').replace(/,(\s*,)+/g, ',')
      .replace(/ ,/g, ',').trim();
    const capital = (text) => text[0].toUpperCase() + text.slice(1);
    const no = before.join(' ');
    if (type === 'r') {
      if (!no) return `${capital(`${CLAIMS[source]}${tidied}`)}.`;
      const soon = no === 'uk' ? 'So far: ' : '';
      if (no !== 'ak' && no !== 'uk') return '';

      return `${soon}${KNOWING[source]}${tidied}.`;
    }
    if (type === 's') return `${capital(tidied)}?${BASES[source]}`;
    if (opener === 'em') {
      if (no === 'ak' && !force) return `It isn’t required that ${tidied}.`;

      return no && no !== 'ak' ? '' : `${capital(tidied)}.`;
    }
    if (no) return '';
    if (fresh.isRequest && !/^(what|who|this|every|one|the|a) /.test(tidied)) {
      return `Please ${tidied}.`.replace('Please let’s', 'Let’s');
    }

    return `${FORCE[opener]}${tidied}.`;
  }

  /** Each sentence in English, or nothing if part of it can't be read. */
  return function readAloud(text) {
    const found = trees(text);
    const context = {};
    const lines = found.map((tree) => (
      tree.name === 'sentence' ? sentence(tree, context) : ''
    ));

    return lines.every(Boolean) ? lines : [];
  };
}

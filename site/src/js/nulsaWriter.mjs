// Writes a parsed English clause in Nulsa, or says why it can't.
import { AMOUNTS, role } from './englishParser.mjs';
import { rootsOf } from './nulsa.mjs';
import { References, strip } from './references.mjs';

/** "Him" or "they", but not "himself". */
const isThey = (n) => n?.type === 'pronoun' && n.base === 'h' && !n.own;
/** "Their book", but not "Tom's book". */
const isTheirs = (n) => n?.owner?.base === 'h' && !n.owner.name;

/** "A woman reads her book": her own, or somebody else's? Try both. */
export function owners(clause) {
  if (clause.should && clause.on) return owners(clause.on);
  const { subject, tail = [] } = clause;
  const isOpen = [clause.o, clause.u, ...tail.map((t) => t.place?.noun)]
    .some(isTheirs);

  return isOpen && !['pronoun', undefined].includes(subject?.type)
    ? [false, true] : [false];
}

const ADVICE = '“Should” can be advice or a guess here. For a guess, say '
  + '“probably”.';
const MODAL = '“Must”, “may” and “have to” only work in a sentence of their '
  + 'own here.';

/** Would "only" shut out something else in Nulsa than it does in English? */
function shiftsOnly({ subject, o, u, e, tail = [], ...clause }) {
  const others = [o, u, e].filter((n) => n?.only);
  // "It's better if only Tom doesn't go" sends everybody else.
  if (clause.should?.subject.only && clause.on) return true;
  if (!subject?.only && !others.length) return false;
  const isEvery = clause.setting?.startsWith('al ') || tail.some((t) => (
    t.setting?.startsWith('al ') || t.place?.noun.which === 'al'
  ));
  const denies = clause.no || [subject, o, u, e].some((n) => n?.which === 'no');

  return Boolean((subject?.only && others.length) || others.length > 1
    || clause.with || clause.force || clause.back || clause.never
    || clause.frame === 'W'
    // "Only Tom sleeps every night" is about the habit, not about each night.
    || (subject?.only && isEvery)
    || (others.length
      && (denies || clause.helper || clause.helpers?.length)));
}

export const SHIFTED = 'With the rest of this sentence, “only” could shut out '
  + 'different things. Say it in two sentences.';

const PEOPLE = ['narya', 'parna', 'fampa', 'rafa', 'rarma'];
/** Can the subject be given a duty or advice? */
const isSomebody = ({ subject, frame }) => subject?.said !== 'it'
  && frame !== 'W' && (!['noun', 'name'].includes(subject?.type)
    || ['narya', 'parna', 'rafa'].includes(subject.word));
/** "Is happy" and "is here", but not "sleeps". */
const isStatic = ({ frame, kind, word }) => frame === 'W' || kind !== 'verb'
  || word === 'kaya';

/** Reasons to refuse a clause that would come out as something else. */
export function refusal(clause) {
  const { subject, no } = clause;
  if (clause.refuse) return clause.refuse;
  if (shiftsOnly(clause)) return SHIFTED;
  const nouns = [subject, clause.o, clause.u, clause.e].filter(Boolean);
  if (no && ['al', 'no'].includes(subject?.which)) {
    return '“Every … not” can mean two things. Say “no child …” or “some '
      + 'children don’t …”.';
  }
  const denials = nouns.filter((n) => n.which === 'no').length + Boolean(no);
  if (denials > 1) {
    return 'Two denials in one sentence. Say it with one.';
  }
  const loose = nouns.flatMap((n) => [n, ...(n.items ?? [])]);
  if (loose.some((n) => n.which === 'any') && !denials
    && clause.opener !== 's') {
    return '“Any” can mean every one or some one. Say “every” or “a”.';
  }
  const hidden = nouns.flatMap((n) => [n.ownedBy, ...(n.items ?? [])]);
  if (hidden.some((n) => n?.which === 'no')) {
    return 'I would lose the “no”. Say it with “not”.';
  }
  const { force = '', tail = [], should } = clause;
  if (force && clause.unknown) return MODAL;
  const isPerson = isSomebody(clause);
  const isState = isStatic(clause);
  if (should) {
    const { subject: who, tail: rest } = should;
    const isGuess = isStatic(should) || !(isSomebody(should)
      || who.type === 'name' || PEOPLE.includes(rootsOf(who.word).at(-1)))
      || rest.some((t) => ['kalsi', 'saryi', 'kaski'].includes(t.manner));
    if (isGuess) return ADVICE;
    if (denials) {
      return 'Put the “not” in a statement: “the child should not …”.';
    }
  }
  // "If you should see Tom" is no advice.
  if ([clause.front, clause.back].some((p) => p?.[0] === 'an' && p[1].should)) {
    return 'Leave out “should” after “if”.';
  }
  if (force && clause.past) {
    return 'I can only say “must” and “may” about now.';
  }
  if (force === 'ak em ak' && (isState || !(isPerson || clause.isAllowed))) {
    return '“May” can be permission or chance. Say which.';
  }
  if (force && isState) {
    return '“Must” can be a duty or a guess. Say which.';
  }
  if (force.includes('ak') && ['al', 'no'].includes(subject?.which)) {
    return 'I can’t join “every” or “no” to this without changing what it '
      + 'means.';
  }
  const manners = tail.map((t) => t.manner).filter(Boolean);
  const isLike = clause.fixed?.[0] === 'lati';
  if ((manners.length > 1 || isLike)
    && manners.some((m) => AMOUNTS.includes(m))) {
    return 'I can’t join “enough” or “too much” to “like”, “fast” or “well” '
      + 'yet.';
  }
  const late = tail.some((t) => t.yet || t.anymore);
  if (late && no !== 'ak') {
    return 'I would lose “yet” or “any more”. Say it with “not”.';
  }

  const { on } = clause;
  if (clause.frame === 'lets'
    && [on.subject, on.o, on.u, on.e].some((n) => n?.which === 'no')) {
    return 'To let nobody do it is not to let anybody. Say “I don’t let a '
      + 'child …”.';
  }

  const inner = [clause.on, clause.front?.[1], clause.back?.[1],
    ...nouns.map((n) => n.relative)];

  return inner.filter(Boolean).map((part) => (
    part.force ? MODAL : refusal(part)
  )).find(Boolean) ?? '';
}

export class Writer {
  constructor({
    source = 'a', picks = [], before = false, isOthers = false, named,
  } = {}) {
    this.source = source;
    this.picks = picks;
    this.before = before;
    // "A woman reads his book": is it her own, or somebody else's?
    this.isOthers = isOthers;
    this.choices = [];
    this.notes = new Set();
    this.unsaid = new Set();
    this.references = new References();
    this.named = named;
  }

  pronoun(word, vowel, more = {}) {
    const { base, name } = word;
    if (name) {
      return `${base}${vowel} ${name}${
        this.references.mark({ ...more, kind: 'noun', name })}`;
    }
    if (base !== 'h') return `${base}${vowel}`;

    return `h${vowel}${this.references.mark({
      ...word, ...more, kind: 'h', canBeInside: this.isInside,
    })}`;
  }

  /** A clause that describes a noun. In it, h- is that noun. */
  inside(noun, write, isSubject) {
    const outside = this.isInside;
    this.isInside = isSubject;
    const open = this.references.mark({ kind: 'open', noun });
    const text = `in${open} ${write()} ux${
      this.references.mark({ kind: 'close' })}`;
    this.isInside = outside;

    return text;
  }

  noun(noun, vowel, scope = {}) {
    const { inAl, denied, isSubject } = scope;
    if (noun.only && noun.type !== 'noun') {
      return `larni ${this.noun({ ...noun, only: false }, vowel, scope)}`;
    }
    if (noun.type === 'pronoun') {
      return this.pronoun(noun, vowel, { isSubject });
    }
    if (noun.type === 'name') {
      if (noun.first) this.notes.add(`“${noun.name}” is taken as a name.`);

      return this.pronoun(
        { base: 'h', name: noun.name },
        vowel,
        { isSubject },
      );
    }
    if (noun.type === 'pair') {
      return noun.items.map((item) => this.noun(item, vowel, scope))
        .join(` ${noun.link} `);
    }
    noun.notes.filter(Boolean).forEach((note) => this.notes.add(note));
    if ((noun.which === 'the' && !inAl) || noun.hidesThe) {
      this.unsaid.add('“the” or “a”');
    }
    if (noun.plural && !noun.count && noun.which !== 'al') {
      this.unsaid.add('one or more than one');
    }
    // "No child sleeps" is al ... ak. "I see no child" is just ak.
    const plain = {
      no: isSubject ? 'al' : '', any: '', a: '', the: '',
    };
    let which = plain[noun.which] ?? noun.which ?? '';
    const some = which === 'el' && inAl ? 'el' : '';
    if (some) which = '';
    if (inAl && !which && noun.which === 'the') which = 'ol';
    if (inAl && !which && !noun.owner && denied) which = 'il';
    if (inAl && !which && !noun.owner) {
      const id = this.choices.length;
      which = this.picks[id] ?? '';
      this.choices.push({ word: noun.word, pick: which });
    }
    const parts = [
      which,
      some,
      noun.only && 'larni',
      noun.owner && this.pronoun(noun.owner, 'i', { isOwner: true }),
      noun.count,
      ...noun.qualities,
      `${role(noun.word, vowel)}${this.references.mark({
        kind: 'noun',
        word: noun.word,
        label: noun.label,
        // "Everyone loves their mother" is one person at a time, too.
        isMany: noun.plural || ['al', 'no', 'any'].includes(noun.which)
          || noun.label === 'person',
        isSubject,
        hasOwner: isTheirs(noun),
      })}`,
      noun.ownedBy && this.inside(
        noun,
        () => `${this.noun(noun.ownedBy, 'e')} ho ralya`,
      ),
      noun.relative && this.inside(
        noun,
        () => this.clause(noun.relative),
        noun.relative.subject?.own,
      ),
    ];

    return parts.filter(Boolean).join(' ');
  }

  /** "I went with Tom" is "I and Tom went jointly". */
  withCompany(clause) {
    if (!clause.with) return clause;

    return {
      ...clause,
      subject: {
        type: 'pair', link: 'ax', items: [clause.subject, clause.with],
      },
      helpers: [...(clause.helpers ?? []), 'raxi'],
    };
  }

  place({ word, noun }, vowel) {
    if (noun.type !== 'noun') {
      return `${this.noun(noun, 'i')} ${role(word, vowel)}`;
    }
    const inside = `${role(noun.word, 'o')}n${role(word, vowel)}`;
    noun.notes.filter(Boolean).forEach((note) => this.notes.add(note));
    if (noun.which === 'the') this.unsaid.add('“the” or “a”');

    return [
      noun.which === 'al' || noun.which === 'ul' ? noun.which : '',
      noun.owner && this.pronoun(noun.owner, 'i', { isOwner: true }),
      inside,
    ].filter(Boolean).join(' ');
  }

  predicate(clause) {
    if (clause.kind === 'place') return this.place(clause.place, 'a');
    if (!clause.is) return clause.word;
    if (clause.is.type === 'name') {
      return this.pronoun({ base: 'h', name: clause.is.name }, 'a');
    }
    const { owner, count, qualities, word } = clause.is;
    if (clause.is.which === 'the') this.unsaid.add('“the” or “a”');

    return [
      owner && this.pronoun(
        owner,
        'i',
        { isOwner: true, isPredicate: true },
      ),
      count,
      ...qualities,
      word,
    ].filter(Boolean).join(' ');
  }

  clause(given) {
    this.references.enter();
    const text = this.words(given);
    this.references.leave();

    return text;
  }

  words(given) {
    // A predicate can't say "this" or "every", so "is in this house" has to
    // be "exists in this house".
    const isPicked = given.kind === 'place'
      && ['al', 'ul'].includes(given.place.noun.which);
    const clause = isPicked ? {
      ...given,
      kind: 'verb',
      frame: 'o',
      word: 'kaya',
      tail: [{ place: given.place }, ...(given.tail ?? [])],
    } : this.withCompany(given);
    const { subject, tail = [], helpers = [], fixed = [] } = clause;
    (clause.notes ?? []).concat(tail.flatMap((t) => t.notes ?? []))
      .filter(Boolean).forEach((note) => this.notes.add(note));
    if (clause.past && !this.before) this.unsaid.add('that it is in the past');
    const isBare = ['pronoun', undefined].includes(subject?.type);
    // h- means the first noun said. After the subject it is the subject.
    const isOwn = !isBare && !this.isOthers;
    const said = tail.map((t) => ({
      text: t.setting ?? (t.place && `${this.place(t.place, 'i')} ux`),
      isFirst: t.isFirst,
      isTheirs: isTheirs(t.place?.noun),
    })).filter(({ text }) => text);
    // "I don't sleep every night" denies the "every", so it comes later.
    const parties = [subject, clause.o, clause.u, clause.e];
    const denies = Boolean(clause.no)
      || parties.some((n) => n?.which === 'no');
    const isLate = ({ text, isFirst }) => denies && !clause.never
      && !isFirst && text.startsWith('al ');
    const late = said.filter(isLate).map(({ text }) => text);
    const settings = [
      clause.never && 'al tampi ux',
      clause.setting,
      ...said.filter((s) => !isLate(s) && !(s.isTheirs && isOwn))
        .map(({ text }) => text),
    ].filter(Boolean);
    const theirs = said.filter((s) => !isLate(s) && s.isTheirs && isOwn)
      .map(({ text }) => text);
    const nouns = [subject, clause.o, clause.u, clause.e].filter(Boolean)
      .flatMap((n) => (n.type === 'pair' ? n.items : [n]));
    const denied = nouns.some((n) => n.which === 'no');
    const inAl = [...settings, ...theirs, ...late].some(
      (s) => s.startsWith('al '),
    ) || nouns.some((n) => n.which === 'al') || subject?.which === 'no';
    const scope = { inAl, denied: denied || Boolean(clause.no) };
    const frame = clause.frame ?? 'o';
    const vowel = ['that', 'lets'].includes(frame) ? 'e' : frame[0];
    const isWeather = frame === 'W';
    const who = subject && !isWeather ? this.noun(
      subject,
      vowel,
      { ...scope, isSubject: true },
    ) : '';
    const others = ['o', 'u', 'e'].filter((v) => clause[v]).map((v) => ({
      noun: clause[v], text: this.noun(clause[v], v, scope),
    }));
    // "Him" has to come before any noun, and so does somebody else's fish.
    const isOther = ({ noun }) => isThey(noun) || (!isOwn && isTheirs(noun));
    const early = [
      ...others.filter((o) => isThey(o.noun)),
      ...others.filter((o) => isOther(o) && !isThey(o.noun)),
    ].map((o) => o.text);
    const no = clause.no ?? (denied ? 'ak' : '');
    const time = [
      clause.past && this.before && 'malki', clause.future && 'sari',
    ];
    const manners = tail.map((t) => t.manner);

    return [
      clause.front && `${clause.front[0]} ${this.clause(clause.front[1])} ux`,
      ...settings,
      ...(isBare ? [] : early),
      !clause.isLate && who,
      ...theirs,
      no && clause.back && this.back(clause),
      this.no(clause, no),
      clause.isLate && who,
      ...late,
      ...(isBare ? early : []),
      ...others.filter((o) => !isOther(o)).map((o) => o.text),
      ...time,
      clause.helper,
      ...helpers,
      ...manners,
      ...fixed,
      this.predicate(clause),
      clause.on && `on ${this.clause(clause.on)} ux`,
      !no && clause.back && this.back(clause),
    ].filter(Boolean).join(' ');
  }

  back({ back: [word, clause] }) {
    return `${word} ${this.clause(clause)} ux`;
  }

  no({ tail = [] }, no) {
    if (no !== 'ak') return no;
    if (tail.some((t) => t.yet)) return 'uk';

    return tail.some((t) => t.anymore) ? 'ek' : no;
  }

  sentence(clause) {
    let opener = `${this.source}${clause.opener === 's' ? 's' : 'r'}`;
    if (clause.opener === 'um') opener = 'um';
    if (clause.force) opener = clause.force;
    if (clause.unknown) opener = `ak ${opener}`;
    const marked = `${opener} ${this.clause(clause)}`;
    const { trouble, before } = this.references.audit(marked, this.named);
    this.trouble = trouble;
    this.named = before;
    const text = strip(marked);
    // "ux" may be dropped at the very end, unless it closes a time or place.
    const end = clause.on || (clause.back && !clause.no) || clause.front;

    return `${end && !clause.front ? text.replace(/( ux)+$/, '') : text}.`;
  }
}

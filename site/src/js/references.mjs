// Whom does each h- point to? Nulsa has one word for he, she, it and they. It
// means the first one named in the sentence, or else in the sentence before,
// and in a describing clause the thing described. The writer marks every noun
// and every h-, and this file walks the finished sentence to see if each one
// still means what the English said.
import { rootsOf } from './nulsa.mjs';

const MARK = /\u0002(\d+)\u0003/g;
const LIVING = [
  'narya', 'parna', 'fampa', 'rafa', 'rarma', 'manya', 'marka', 'paska',
  'talta', 'kufa', 'faha', 'nanta',
];

const INSIDE = 'Inside “who …” or “that …”, the Nulsa for he, she or they '
  + 'means the thing being described. Name the person.';
const SAME = 'Nulsa has one word for he, she, it and they, so two of these '
  + 'would be the same one. Name one of them.';

export const strip = (text) => text.replace(MARK, '');

const ANIMALS = ['manya', 'marka', 'paska', 'talta'];
// Enough to see that Tom isn't "she". Any other name could be either.
const NAMES = {
  m: 'Tom John Jack David Peter Ali Ahmed Carlos Ivan Omar Kofi'.split(' '),
  f: 'Mary Anna Maria Sarah Alice Fatima Ana Olga Priya Leila Amina'
    .split(' '),
};

/** Can an English "he", "she", "it" or "they" mean this? */
function fits(noun, { gender, isOwner }) {
  if (!gender) return true;
  if (gender === 'p') return Boolean(noun.isMany);
  if (noun.name) {
    if (gender === 'n') return false;
    const known = Object.keys(NAMES).find((g) => NAMES[g].includes(noun.name));

    // "Zoe reads her book" is offered both ways, so nobody is misled.
    return known ? known === gender : Boolean(isOwner);
  }
  if (noun.word.startsWith('fahan')) return gender === 'f';
  if (noun.word.startsWith('nantan')) return gender === 'm';
  const last = rootsOf(noun.word).at(-1);
  if (gender === 'n') return ANIMALS.includes(last) || !LIVING.includes(last);

  return LIVING.includes(last);
}

const clash = (a, b) => Boolean(a.gender && b.gender && a.gender !== b.gender);

const wrong = (ref, target) => (ref.own
  ? `“${ref.said}” would mean somebody else here. Say who you mean.`
  : `“${ref.said}” would mean ${target.name ?? `the ${target.label}`} here. `
    + 'In Nulsa it points to the first one named. Say who you mean.');

export class References {
  constructor() {
    this.refs = [];
    this.clauses = [];
    this.total = 0;
  }

  enter() {
    this.total += 1;
    this.clauses.push(this.total);
  }

  leave() { this.clauses.pop(); }

  mark(ref) {
    this.refs.push({
      ...ref, clause: this.clauses.at(-1), outer: this.clauses.at(-2),
    });

    return `\u0002${this.refs.length - 1}\u0003`;
  }

  /** What is wrong, and whom the next sentence could mean by h-. */
  audit(text, before) {
    const inside = [];
    const outer = [];
    const nouns = [];
    const subjects = new Map();
    const said = [];
    let topic;
    const trouble = [...text.matchAll(MARK)].map(([, n]) => {
      const ref = this.refs[n];
      if (ref.kind === 'open') inside.push(ref.noun);
      else if (ref.kind === 'close') inside.pop();
      else if (ref.kind === 'noun') {
        if (ref.isSubject) subjects.set(ref.clause, ref);
        if (inside.length) return '';
        topic ??= ref;
        nouns.push(ref);
      }
      const target = inside.at(-1) ?? topic ?? 'last';
      if (ref.kind === 'h') {
        const found = this.twice(ref, target, subjects, said);
        if (found) return found;
      }
      if (ref.kind !== 'h') return '';
      if (inside.length) return this.within(ref, inside.at(-1));
      if (topic) {
        // "Tom lets him stay" and "Tom wants him to stay" are two people.
        const isOther = ref.isObject && subjects.get(ref.outer) === topic;
        if (isOther) return wrong(ref, topic);

        return outer.length ? SAME : this.named(ref, topic, nouns.slice(1));
      }
      const found = this.unnamed(ref, outer, before);
      outer.push(ref);

      return found;
    }).find(Boolean);

    return {
      trouble: trouble || this.unclear(outer, nouns),
      before: topic ? { topic, nouns } : before,
    };
  }

  /** "He sees him" is two people. "He sees himself" is one. */
  twice(ref, target, subjects, said) {
    if (ref.isOwner) return '';
    const isSelf = /sel(f|ves)$/.test(ref.said ?? '');
    const subject = subjects.get(ref.clause);
    if (isSelf) return subject === target ? '' : wrong(ref, subject ?? {});
    const isAgain = !ref.own && said.includes(ref.clause);
    said.push(ref.clause);
    if (ref.isSubject) subjects.set(ref.clause, target);

    return isAgain ? SAME : '';
  }

  /** In "a man who loves his mother", h- is the man. */
  within(ref, noun) {
    if (ref.own) return '';
    if (!ref.isOwner || !ref.canBeInside) return INSIDE;

    return fits(noun, ref) ? '' : INSIDE;
  }

  /** An h- after a noun means that noun. */
  named(ref, topic, others) {
    if (!fits(topic, ref)) return wrong(ref, topic);
    if (ref.own) return '';
    const isSameClause = ref.clause === topic.clause;
    if (isSameClause && (!ref.isOwner || ref.isPredicate)) {
      return wrong(ref, topic);
    }
    // "The child saw the bird and its mother": whose mother?
    const isUnclear = others.some((noun) => !noun.hasOwner && fits(noun, ref));

    return isUnclear ? wrong(ref, topic) : '';
  }

  /** An h- before any noun means whoever was named last. */
  unnamed(ref, outer, before) {
    const { topic, nouns = [] } = before ?? {};
    if (ref.expects && (topic?.label ?? topic?.name) !== ref.expects) {
      return SAME;
    }
    if (topic && !ref.own) {
      const isUnclear = nouns.some(
        (noun) => noun !== topic && fits(noun, ref),
      );
      if (isUnclear || !fits(topic, ref)) return wrong(ref, topic);
    }
    if (outer.some((other) => clash(other, ref))) return SAME;
    const isTwice = !ref.own && (!ref.isOwner || ref.isPredicate)
      && outer.some((o) => !o.isOwner && (o.clause === ref.clause
        || (ref.isObject && o.clause === ref.outer)));

    return isTwice ? SAME : '';
  }

  /** "I gave the child his book": the child's, or somebody else's? */
  unclear(outer, nouns) {
    const owner = outer.find((ref) => ref.isOwner && nouns.some((noun) => (
      !noun.isSubject && !noun.hasOwner && fits(noun, ref)
    )));

    return owner
      ? `Whose is it? “${owner.said}” could mean two people. Name the owner.`
      : '';
  }
}

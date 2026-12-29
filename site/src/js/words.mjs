// What each small word, vowel and root means, in plain English.
import { classify, rootsOf, skeleton } from './nulsa.mjs';

export const VOWELS = 'aeiou';
export const PARTICLES = {
  ar: 'a claim, without saying how I know',
  er: 'a claim: I was told',
  ir: 'a claim: I feel or remember it',
  or: 'a claim: I perceived it myself',
  ur: 'a claim: I worked it out',
  as: 'a question, on any basis',
  es: 'a question: what have you heard?',
  is: 'a question: what do you feel or remember?',
  os: 'a question: what have you perceived?',
  us: 'a question: what do you reckon?',
  am: 'I hereby declare',
  em: 'it is required',
  im: 'imagine',
  om: 'I wish',
  um: 'please',
  al: 'every',
  el: 'some amount of',
  il: 'one that may differ from case to case',
  ol: 'a certain one, fixed',
  ul: 'this, that',
  an: 'if',
  en: 'because',
  in: 'which, who',
  on: 'that',
  un: 'so that',
  ax: 'and',
  ex: 'or',
  ix: 'namely',
  ox: 'per',
  ux: 'closes a clause, time or place',
  ak: 'not',
  ek: 'no longer',
  ik: 'only seemingly',
  ok: 'left unused, since the world already says it for yes',
  uk: 'not yet',
};
export const RESPECTS = {
  a: '', e: 'by origin', i: 'by form', o: 'by substance', u: 'by function',
};
const ROLES = {
  a: 'what is being said',
  e: 'the one doing it',
  i: 'a quality or manner',
  o: 'the one affected or described',
  u: 'who or what it is for',
};
const PEOPLE = { w: 'I, we', y: 'you', h: 'the topic', x: 'who, what' };
const LINKS = { a: 'and', e: 'from', i: 'like', o: 'of', u: 'for' };

/** Wrap every vowel so it can take its own colour and shape. */
export function paint(text) {
  const letters = text.replace(/[&<>]/g, (c) => `&#${c.charCodeAt(0)};`)
    .replace(/(?<!&#\d*)[aeiou]/g, (v) => `<b class="v-${v}">${v}</b>`);

  return `<span lang="art-x-nulsa" class="nu">${letters}</span>`;
}

/** A word in the script. CSS draws it, so a search finds the word once. */
export const lunya = (word) => (
  `<div class="lunya" data-word="${word}" aria-hidden="true"></div>`
);

/** One word in a list. */
export const entry = (word, meaning, note) => (
  `<li${word.length > 12 ? ' class="long"' : ''}>${lunya(word)}`
  + `${paint(word)}<span>${meaning}</span><small>${note}</small></li>`
);

export function dictionary(roots, compounds) {
  const byShape = new Map(roots.map((r) => [skeleton(r.root), r]));
  const whole = new Map(compounds.map((c) => [c.word, c.meaning]));

  function describeRoot(root) {
    const entry = byShape.get(skeleton(root));
    const respect = RESPECTS[root[1]];
    const meaning = entry?.meaning ?? 'not in the lexicon yet';

    return respect ? `${meaning}, ${respect}` : meaning;
  }

  /** The meaning of one word and its part in the sentence. */
  return function describe(text) {
    const { kind } = classify(text);
    const part = ROLES[text.at(-1)];
    if (kind === 'particle') return { meaning: PARTICLES[text], part: '' };
    if (kind === 'name') return { meaning: 'a name', part: '' };
    if (kind === 'pronoun') return { meaning: PEOPLE[text[0]], part };
    const known = whole.get(`${text.slice(0, -1)}a`);
    const parts = rootsOf(text);
    const built = parts.slice(1).reduce(
      (left, root, i) => (
        `${describeRoot(root)} ${LINKS[parts[i].at(-1)]} ${left}`
      ),
      describeRoot(parts[0]),
    );

    const missing = parts.some((root) => !byShape.has(skeleton(root)));

    return { meaning: known ?? built, part, missing };
  };
}

// The practice cards. An id holds what the card teaches, so a word that
// changes comes back as a new card.
import {
  check, classify, rootsOf, skeleton,
} from './nulsa.mjs';
import {
  buildWord, FIRST, RAIN, rainMeaning, rainSentence, SECOND,
} from './phrases.mjs';

// Brackets mark the vowel to hide. The English must settle which one it is.
export const SENTENCES = [
  ['[e]r marko parta.', 'I’m told a bird was seen.'],
  ['or we mark[o] parta.', 'I see a bird.'],
  ['or ho r[i]kwa.', 'It’s a flower to look at.'],
  ['[o]m yo raha.', 'I wish you peace.'],
  [
    'ar al parne [o]l karyo nara.',
    'Every child learns one book, the same for all.',
  ],
  [
    'ar al parne [i]l karyo nara.',
    'Every child learns a book. Theirs may differ.',
  ],
  ['ur ho t[u]ka.', 'It serves as a tool.'],
  ['[u]m ye ho nanya.', 'Please look for it.'],
  ['or ho ak r[o]kwa.', 'It isn’t flower stuff.'],
  ['or fara w[i] parne.', 'Here comes my child.'],
  ['ur we k[u]nka.', 'I think, in that I do the job of thinking.'],
  ['as ye w[o] fama?', 'Do you understand me?'],
  ['ir we naha [o]n ye mana.', 'I want you to stay.'],
  ['[u]r ha.', 'I reckon so.'],
  ['ur tampo k[i]wa.', 'Time is like a river, I reckon.'],
  ['ir ye [e]k wi ranko palma.', 'You no longer hold my hand.'],
  ['or parne kat[i] pakwa.', 'The child can sleep.'],
  ['or wi ranko yi r[i]nka.', 'My hand has the look of yours.'],
  ['ur wi ranko yi r[u]nka.', 'My hand does the work of yours.'],
  ['ur [a]n mafa ux we mana.', 'If it rains, I’ll stay.'],
  ['[a]k ur ha.', 'I can’t work it out.'],
  ['or we parn[u]nlalo taya.', 'I hear a song for a child.'],
  [
    'or parne marko parta. os x[o]?',
    'The child sees a bird. You ask: sees what?',
  ],
  [
    'or parne marko parta. os x[e]?',
    'The child sees a bird. You ask: who does?',
  ],
  [
    'ar xe karyo nara? ar al parne [i]l karyo.',
    'Who learns a book? Every child, and their books may differ.',
  ],
  ['em ak ye [u]l karyo kasta.', 'You must not change this text.'],
  ['[e]m ak ye ul karyo kasta.', 'You must not change this text.'],
  ['ir we mana [e]n mafa.', 'I’m staying because it’s raining.'],
  ['or we fask[o]nfalti ranso parta.', 'I see a vessel without water.'],
  ['ak or mak[e] maha.', 'I can’t tell if the machine works.'],
  ['or marko w[e] parta.', 'The bird, I see it.'],
  [
    'er rafe masa on [o]r marke salsa.',
    'I’m told a friend says they saw a bird go.',
  ],
  ['or rat[i] ux marko pakwa.', 'At night the bird sleeps.'],
  ['or ho nan[o]ntarsa.', 'It’s ugly, the opposite of beautiful.'],
  ['[u]k or we makonkalto parta.', 'I haven’t seen the bug itself yet.'],
  ['or we k[i]nka.', 'I can see myself behaving like a thinker.'],
  [
    'ak ir we k[o]nka.',
    'From within, I can’t say whether I think in substance.',
  ],
  ['or ye wo maw[i] nama.', 'You surpass me in size.'],
  ['or fante taha [o]n panto parya.', 'The wind makes the door open.'],
  ['ur ul maxo ak ek t[u]xa.', 'This boat is still the same by function.'],
  ['ur ul maxo ek t[o]xa.', 'This boat is no longer the same in substance.'],
  [
    'ir we malki mampa on wo rakw[i]nmarka.',
    'I once dreamed I was a butterfly, a bird like a flower.',
  ],
  [
    'am we fata on al rati ux [o]l sanko yu kaya.',
    'I promise that every night a bed will be there for you, the same '
      + 'one.',
  ],
  [
    'am we fata on al rati ux [i]l sanko yu kaya.',
    'I promise that every night a bed will be there for you, and it '
      + 'may be a different one.',
  ],
  [
    'am we fata on al rati ux ol sanko y[u] kaya.',
    'I promise that every night a bed will be there for you, the same '
      + 'one.',
  ],
];

const interleave = (...lists) => Array.from(
  { length: Math.max(...lists.map((list) => list.length)) },
  (_, i) => lists.flatMap((list) => list.slice(i, i + 1)),
).flat();

const hide = (text, at) => (
  `${text.slice(0, at)}[${text[at]}]${text.slice(at + 1)}`
);
export const fill = (text, vowel) => text.replace(/\[.\]/, vowel);
export const answer = (text) => text.at(text.indexOf('[') + 1);
export const gapWord = (text) => (
  text.split(/[ .?]/).find((word) => word.includes('['))
);

function rain() {
  const card = (source, denial, where, hidden) => {
    const said = rainSentence(source, denial, where);

    return [
      hide(said, said.indexOf(hidden)), rainMeaning(source, denial, where),
    ];
  };
  const denials = Object.keys(RAIN.world).filter(Boolean);
  const sources = [...'oeiua'];

  return [
    ...sources.map((s) => card(s, '', 'rain', `${s}r`)),
    ...denials.flatMap((d) => sources.flatMap((s) => [
      card(s, d, 'rain', `${d}k`), card(s, d, 'knowing', `${s}r`),
    ])),
  ];
}

// Every pair of roots once, with each way of joining used equally often.
function compounds() {
  return Object.keys(FIRST).flatMap((first, i) => (
    Object.keys(SECOND).map((second, j) => {
      const { word, meaning } = buildWord(
        first, 'uoiea'[(i + j) % 5], second,
      );

      return [hide(word, first.length - 1), meaning];
    })
  ));
}

// Words from the sentences come first, then one from each field in turn.
function inOrder(roots) {
  const byShape = new Map(roots.map((r) => [skeleton(r.root), r]));
  const used = SENTENCES.flatMap(([text]) => fill(text, answer(text))
    .match(/\w+/g)
    .filter((word) => classify(word).kind === 'word')
    .flatMap(rootsOf)
    .map((root) => byShape.get(skeleton(root))));
  const fields = [...new Set(roots.map((r) => r.field))].map(
    (field) => roots.filter((r) => r.field === field),
  );

  return [...new Set([...used, ...interleave(...fields)])];
}

export function deck(roots) {
  const words = inOrder(roots).map((r) => (
    { ...r, kind: 'read', id: `read:${r.root}=${r.meaning}` }
  ));
  const gaps = interleave(SENTENCES, rain(), compounds()).map(
    ([text, meaning]) => ({
      kind: 'gap', id: `gap:${text}`, text, meaning,
    }),
  );

  return interleave(words, gaps).flatMap((card) => (
    card.kind === 'gap' ? [card] : [card, {
      ...card, kind: 'say', id: `say:${card.id.slice(5)}`, after: card.id,
    }]
  ));
}

/** Say what is wrong with a vowel that isn't the answer. */
export function objection(text, vowel) {
  const { parses, problems } = text.includes(' ')
    ? check(fill(text, vowel))
    : { parses: 1, problems: [] };
  if (parses !== 1) return 'Nulsa can’t read that as a sentence.';
  if (problems.length) return `Nulsa refuses that. ${problems[0]}.`;

  return 'That’s good Nulsa, but it says something else.';
}

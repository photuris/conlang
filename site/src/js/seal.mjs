// Draws a word as a seal. This belongs to the site, not to the language.
//
// Outer ring: the gap shows the first consonant. Lines: the corners they join
// spell the middle consonant in binary. Centre: the first vowel's sense. The
// dot in the gap takes the colour of the last vowel.
import { MEDIALS, ONSETS, rootsOf } from './nulsa.mjs';
import { paint } from './words.mjs';

const SIGNS = {
  a: '<circle cx="32" cy="32" r="8"/>',
  e: '<path d="M32 40V24M25 31l7-7 7 7"/>',
  i: '<path d="M27 24v16M37 24v16"/>',
  o: '<circle cx="32" cy="32" r="9"/><circle cx="32" cy="32" r="2"/>',
  u: '<path d="M32 22v12M25 28l7 7 7-7M24 41h16"/>',
};

const at = (radius, turn) => {
  const angle = (turn - 0.25) * 2 * Math.PI;

  return [32 + radius * Math.cos(angle), 32 + radius * Math.sin(angle)]
    .map((n) => n.toFixed(1));
};

function sealRoot(root) {
  const turn = ONSETS.indexOf(root[0]) / ONSETS.length;
  const bits = MEDIALS.indexOf(root.slice(2, -1)) + 1;
  const from = at(29, turn + 0.05);
  const to = at(29, turn - 0.05);
  const dot = at(29, turn);
  const corners = [0, 1, 2, 3, 4, 5].filter((bit) => bits & (1 << bit))
    .map((bit) => at(24, bit / 6));
  if (corners.length === 1) corners.push([32, 32]);

  return '<svg class="seal" viewBox="0 0 64 64" aria-hidden="true">'
    + `<path d="M${from}A29 29 0 1 1 ${to}"/><path class="lines-in" d="M${corners.join('L')}Z"/>`
    + '<circle class="hub" cx="32" cy="32" r="12.5"/>'
    + `<circle class="dot v-${root.at(-1)}" cx="${dot[0]}" cy="${dot[1]}"`
    + ` r="3"/><g class="v-${root[1]}">${SIGNS[root[1]]}</g></svg>`;
}

export const seal = (word) => rootsOf(word).map(sealRoot).join('');

/** One word in a list, with its seal if it is built from roots. */
export const entry = (word, meaning, note) => (
  `<li><div class="seals">${/^[ptkmnslrf]/.test(word) ? seal(word) : ''}</div>`
  + `${paint(word)}<span>${meaning}</span><small>${note}</small></li>`
);

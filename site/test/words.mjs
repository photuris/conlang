// The translator's word lists, read from the lexicon.
import { readFileSync } from 'node:fs';

import { dictionary, translateSentence } from '../src/js/english.mjs';

export function table(name) {
  const path = new URL(`../../lexicon/${name}.tsv`, import.meta.url);
  const [head, ...rows] = readFileSync(path, 'utf8').trimEnd().split('\n')
    .map((line) => line.split('\t'));

  return rows.map((row) => Object.fromEntries(
    head.map((name_, i) => [name_, row[i] ?? '']),
  ));
}

export const ENGLISH = table('english');
export const PHRASES = table('phrases');
const words = dictionary(ENGLISH, PHRASES);

export const translate = (text, options) => (
  translateSentence(text, words, options)
);
export const said = (text, options) => (
  translate(text, options).readings?.map((r) => r.nulsa)
);

import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';

import { check, classify } from '../src/js/nulsa.mjs';
import { nameHue, RAIN, rainSentence } from '../src/js/phrases.mjs';

const text = (path) => readFileSync(new URL(path, import.meta.url), 'utf8');
const pages = ['index', 'shell', 'lexicon'].map(
  (name) => text(`../src/${name}.html`),
).join('') + text('../build.mjs');

const correct = (sentence) => assert.deepEqual(
  check(sentence),
  { parses: 1, problems: [] },
  sentence,
);

test('every sentence on the site is correct Nulsa', () => {
  const found = [...pages.matchAll(/\{\{(.+?)\}\}/g)].map(([, said]) => said)
    .filter((said) => said !== 'nulsa' && !said.includes('+'));
  const sentences = found.filter((said) => said.endsWith('.'));
  assert.ok(sentences.length > 10);
  sentences.forEach(correct);
  found.forEach((said) => said.match(/\w+/g).forEach(classify));
});

test('the examples are correct, except the one that shows a refusal', () => {
  const said = [...pages.matchAll(/data-text="(.+?)"/g)].map(([, s]) => s);
  const refused = said.filter((s) => check(s).problems.length);
  assert.deepEqual(refused, ['ar al parne karyo nara.']);
  said.filter((s) => !refused.includes(s)).forEach(correct);
});

test('every kind of rain is a correct sentence with an English line', () => {
  [...'aeiou'].forEach((source) => {
    ['', 'a', 'e', 'i', 'u'].forEach((denial) => {
      correct(rainSentence(source, denial, 'rain'));
      assert.ok(RAIN.world[denial] && RAIN.source[source]);
      if (!denial) return;
      correct(rainSentence(source, denial, 'knowing'));
      assert.ok(RAIN.unknown[source][denial]);
    });
  });
});

test('hue names change at the seams', () => {
  assert.equal(nameHue(264).nulsa, 'talsannala');
  assert.equal(nameHue(200).nulsa, 'talsa');
  for (let hue = 29; hue <= 388; hue += 1) assert.ok(nameHue(hue).english);
});

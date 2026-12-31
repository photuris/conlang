import assert from 'node:assert/strict';
import test from 'node:test';

import { said } from './words.mjs';

// Words that Nulsa leaves out on purpose, or that only build the English.
const LEFT_OUT = new Set((
  'the a an that do does did is are was were am be to please it there'
).split(' '));

test('no word is dropped in silence', () => {
  const extras = [
    '', 'always', 'never', 'still', 'already', 'almost', 'must', 'must not',
    'can', 'can not', 'may', 'will not', 'should', 'should not',
  ];
  const ends = [
    '', 'again', 'quickly', 'today', 'every day', 'with Tom', 'in the house',
    'because I sleep', 'if it rains', 'with my friend', 'at night',
  ];
  const deeds = ['eat', 'see the bird', 'want to sleep', 'love my big dog',
    'give the small book to Tom', 'think that Mary sleeps',
    'see only the bird', 'eat enough food', 'let Tom sleep'];
  const who = ['I', 'my friends', 'two birds', 'only my friends'];
  const key = (text) => said(text, { picks: Array(9).fill('il') })
    ?.toSorted().join();
  let compared = 0;
  who.forEach((subject) => extras.forEach((extra) => deeds.forEach((deed) => (
    ends.forEach((end) => {
      const text = `${subject} ${extra} ${deed} ${end}`.replace(/ +/g, ' ')
        .replace('dog', 'house').trim();
      const whole = key(text);
      if (!whole) return;
      const parts = text.split(' ');
      parts.forEach((word, i) => {
        if (LEFT_OUT.has(word)) return;
        const less = key(parts.filter((_, n) => n !== i).join(' '));
        compared += Boolean(less);
        assert.notEqual(less, whole, `${text}: “${word}” is lost`);
      });
    })
  ))));
  assert.ok(compared > 3000, compared);
});

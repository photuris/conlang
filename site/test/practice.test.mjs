import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';

import {
  answer, deck, fill, gapWord, objection,
} from '../src/js/cards.mjs';
import { check, classify } from '../src/js/nulsa.mjs';
import {
  day, merge, NEW_A_DAY, plan, read, replay, write,
} from '../src/js/schedule.mjs';
import { dictionary, VOWELS } from '../src/js/words.mjs';

const [head, ...rows] = readFileSync(
  new URL('../../lexicon/roots.tsv', import.meta.url),
  'utf8',
).trim().split('\n').map((line) => line.split('\t'));
const taught = readFileSync(
  new URL('../../lexicon/learning-order.txt', import.meta.url),
  'utf8',
).trim().split('\n');
const roots = rows.map((row) => Object.fromEntries(
  head.map((name, i) => [name, row[i]]),
)).map((r) => ({ ...r, taught: taught.indexOf(r.root) }));
const cards = deck(roots);
const gaps = cards.filter((card) => card.kind === 'gap');

test('every root has a card each way, and no two cards share an id', () => {
  assert.equal(new Set(cards.map((card) => card.id)).size, cards.length);
  ['read', 'say'].forEach((kind) => assert.deepEqual(
    cards.filter((card) => card.kind === kind).map((card) => card.root).sort(),
    roots.map((r) => r.root).sort(),
  ));
});

test('words come in the teaching order', () => {
  assert.deepEqual(
    cards.filter((card) => card.kind === 'read').map((card) => card.root),
    taught,
  );
});

test('every hidden vowel completes correct Nulsa', () => {
  const describe = dictionary(roots, []);
  assert.ok(gaps.length > 100);
  gaps.forEach(({ text, meaning }) => {
    assert.equal(text.match(/\[[aeiou]\]/g).length, 1, text);
    assert.match(meaning, /[.?]$/);
    const whole = fill(text, answer(text));
    if (text.includes(' ')) {
      const { parses, problems } = check(whole);
      assert.deepEqual([parses, problems], [1, []], whole);
    }
    else assert.equal(classify(whole).kind, 'word');
    [...VOWELS].forEach((vowel) => {
      assert.ok(objection(text, vowel));
      assert.ok(describe(fill(gapWord(text), vowel)).meaning);
    });
  });
  const pairs = gaps.map(({ text, meaning }) => (
    `${text.replace(/\[.\]/, '_')} ${meaning}`
  ));
  assert.equal(new Set(pairs).size, pairs.length);
});

test('a wrong vowel is told apart from a broken sentence', () => {
  assert.match(objection('[e]r marko parta.', 'o'), /good Nulsa/);
  assert.match(objection('or we mark[o] parta.', 'a'), /can’t read/);
  assert.match(objection('ar al parne [o]l karyo nara.', 'e'), /refuses/);
});

const noon = new Date(2026, 11, 24, 12).getTime();
const at = (days) => new Date(2026, 11, 24 + days, 12).getTime();

test('right answers double the wait and a miss starts again', () => {
  const log = [['x', at(0), 1], ['x', at(1), 1], ['x', at(3), 1]];
  assert.deepEqual(
    [1, 2, 3].map((n) => replay(log.slice(0, n)).get('x').wait),
    [1, 2, 4],
  );
  assert.equal(replay(log).get('x').due, day(at(7)));
  const missed = replay([...log, ['x', at(7), 0]]).get('x');
  assert.deepEqual([missed.wait, missed.due], [0, at(7) + 60_000]);
  const back = [...log, ['x', at(7), 0], ['x', at(7) + 5_000, 1]];
  assert.equal(replay(back).get('x').due, day(at(8)));
});

test('answering early or for years does not run away', () => {
  const twice = [['x', at(0), 1], ['x', at(0) + 1, 1]];
  assert.equal(replay(twice).get('x').wait, 1);
  const years = Array.from({ length: 99 }, (_, i) => ['x', at(i * 400), 1]);
  assert.equal(replay(years).get('x').wait, 365);
});

test('a day brings ten new cards, then stops', () => {
  const log = [];
  const kinds = [];
  for (let i = 0; i < 50; i += 1) {
    const [next] = plan(cards, replay(log), noon + i).fresh;
    if (!next) break;
    kinds.push(next.kind);
    log.push([next.id, noon + i, 1]);
  }
  assert.equal(log.length, NEW_A_DAY);
  assert.deepEqual(kinds, Array(5).fill(['read', 'gap']).flat());
  const later = noon + 1000;
  assert.equal(plan(cards, replay(log), later, 10).fresh.length, 10);
  assert.equal(plan(cards, replay(log), later).next, day(at(1)));
  assert.equal(plan(cards, replay(log), at(1)).due.length, NEW_A_DAY);
});

test('a word is asked in English once it is known in Nulsa', () => {
  const word = cards.find((card) => card.kind === 'read');
  const offered = (log) => plan(cards, replay(log), at(1) + 1).fresh
    .some((card) => card.after === word.id);
  assert.equal(offered([[word.id, at(0), 1]]), false);
  assert.equal(offered([[word.id, at(0), 1], [word.id, at(1), 1]]), true);
});

test('a missed card comes round again before the day is done', () => {
  const { due, missed } = plan(
    cards, replay([[cards[0].id, noon, 0]]), noon + 1,
  );
  assert.deepEqual([due.length, missed], [0, [cards[0]]]);
});

test('a saved copy goes back in once, and other files are refused', () => {
  const log = [['x', at(0), 1], ['y', at(1), 0]];
  assert.deepEqual(read(write(log)), log);
  assert.deepEqual(merge(log, log, [['z', at(0) + 1, 1]]).length, 3);
  assert.deepEqual(merge([log[1]], [log[0]]), log);
  [
    'null', '{}', 'no', '[]', '{"nulsa":"practice"}',
    '{"nulsa":"practice","log":[["x","1",1]]}',
    '{"nulsa":"practice","log":[["x",1e99,1]]}',
    '{"nulsa":"practice","log":[["x",1,2]]}',
  ].forEach((text) => assert.throws(() => read(text), text));
});

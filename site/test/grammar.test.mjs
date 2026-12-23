import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import test from 'node:test';

import { check } from '../src/js/nulsa.mjs';

const root = new URL('../../', import.meta.url).pathname;

function verdict(text) {
  try {
    return { text, ...check(text) };
  }
  catch {
    return { text, error: true };
  }
}

test('the browser checker agrees with the Python one', () => {
  const cases = JSON.parse(execFileSync(
    'uv',
    ['run', 'python', 'site/test/cases.py'],
    { cwd: root, maxBuffer: 1e8 },
  ));
  const faulty = cases.filter((c) => c.problems?.length).length;
  const refused = cases.filter((c) => c.error || c.parses === 0).length;
  assert.ok(faulty > 100 && refused > 100, 'the cases must exercise rules');
  cases.forEach((c) => {
    const mine = verdict(c.text);
    assert.deepEqual(
      { ...mine, problems: mine.problems?.toSorted() },
      { ...c, problems: c.problems?.toSorted() },
    );
  });
  console.log(`${cases.length} cases, ${faulty} faulty, ${refused} refused`);
});

import {
  answer, deck, fill, gapWord, objection,
} from './cards.mjs';
import { COMPOUNDS, ROOTS } from './data.mjs';
import {
  day, merge, NEW_A_DAY, plan, read, replay, write,
} from './schedule.mjs';
import {
  dictionary, entry, lunya, paint, VOWELS,
} from './words.mjs';

const KEY = 'nulsa.practice';
const $ = (selector) => document.querySelector(`.practice ${selector}`);
const describe = dictionary(ROOTS, COMPOUNDS);
const cards = deck(ROOTS);
const DECKS = {
  all: cards,
  words: cards.filter((card) => card.kind !== 'gap'),
  vowels: cards.filter((card) => card.kind === 'gap'),
};

let log = [];
let extra = 0;
let card;
let picked;

const chosen = () => DECKS[new FormData($('form')).get('deck')];
const say = (text) => { $('.note').textContent = text; };

function stored() {
  try {
    return read(localStorage.getItem(KEY));
  }
  catch {
    return [];
  }
}

// Another tab may have written since, so merge instead of overwriting.
function keep(entries) {
  log = merge(stored(), log, entries);
  try {
    localStorage.setItem(KEY, write(log));
  }
  catch {
    say('This browser isn’t keeping your progress. Save a copy before you '
      + 'leave.');
  }
}

const button = (name, text, key) => (
  `<button type="button" class="${name}">${text}${
    key ? ` <kbd>${key}</kbd>` : ''}</button>`
);
const large = (word) => (
  `<p class="big">${paint(word)}</p>${lunya(word)}`
);
const hint = ({ language, hook }) => `<p class="soft">${
  language === 'coined'
    ? 'Made up, so there’s no hint'
    : `Sounds like ${language} <i>${hook}</i>`}</p>`;
const GAP = '<b class="gap"><span aria-hidden="true">_</span>'
  + '<span class="unseen">missing vowel</span></b>';

const FACES = {
  read: (isNew) => ({
    ask: isNew ? 'New word. Have a guess, then look.' : 'What does it mean?',
    front: large(card.root),
    back: `<p class="means">${card.meaning}</p>${hint(card)}`,
  }),
  say: () => ({
    ask: 'How do you say this?',
    front: `<p class="means">${card.meaning}</p>`,
    back: large(card.root) + hint(card),
  }),
  gap: () => {
    const said = picked
      ? paint(fill(card.text, answer(card.text)))
      : paint(fill(card.text, '_')).replace('_', GAP);

    return {
      ask: 'Which vowel makes it say this?',
      front: `<p class="means">${card.meaning}</p><p class="said">${said}</p>`,
      back: picked && verdict(),
    };
  },
};

function verdict() {
  const right = answer(card.text);
  const vowels = [...new Set([right, picked])];
  const words = vowels.map((vowel) => {
    const word = fill(gapWord(card.text), vowel);
    const { meaning, part } = describe(word);

    return entry(word, meaning, part);
  });
  const wrong = picked !== right;

  return `<p class="verdict${wrong ? ' bad' : ''}">${
    wrong
      ? `Not ${paint(fill(gapWord(card.text), picked))}. ${
        objection(card.text, picked)}`
      : 'Yes.'}</p>`
    + `<ul class="words">${words.join('')}</ul>`;
}

function buttons(turned) {
  if (card.kind === 'gap') {
    return picked
      ? button('main next-card', 'Next', 'space')
      : [...VOWELS].map((v) => button(`vowel v-${v}`, v)).join('');
  }

  return turned
    ? button('again', 'Again', '1') + button('main got', 'Got it', '2')
    : button('main turn', 'Show answer', 'space');
}

function show(turned = false) {
  const isNew = !log.some(([id]) => id === card.id);
  const { ask, front, back } = FACES[card.kind](isNew);
  $('.ask').textContent = ask;
  $('.front').innerHTML = front;
  $('.back').innerHTML = turned ? back : '';
  $('.answers').innerHTML = buttons(turned);
}

function finish({ next, untried }) {
  const days = Math.round((day(next) - day(Date.now())) / 86_400_000);
  $('.ask').textContent = 'Done for today';
  ['.front', '.back'].forEach((part) => { $(part).innerHTML = ''; });
  $('.next').textContent = Number.isFinite(days)
    ? `Your next card comes back ${
      days === 1 ? 'tomorrow' : `in ${days} days`}.`
    : '';
  $('.answers').innerHTML = untried
    ? button('main more', `Learn ${Math.min(NEW_A_DAY, untried)} more`)
    : '';
}

function deal() {
  const today = plan(chosen(), replay(log), Date.now(), extra);
  const { due, fresh, missed } = today;
  const again = due.length + missed.length;
  [card] = [...due, ...fresh, ...missed];
  picked = undefined;
  $('.done').hidden = Boolean(card);
  $('.tally').textContent = card
    ? `Today: ${fresh.length} new, ${again} to go over again`
    : '';
  if (card) show();
  else finish(today);
}

function grade(got) {
  keep([[card.id, Date.now(), got ? 1 : 0]]);
}

const ACTIONS = {
  turn: () => show(true),
  again: () => { grade(false); deal(); },
  got: () => { grade(true); deal(); },
  'next-card': deal,
  more: () => { extra += NEW_A_DAY; deal(); },
  vowel: (pressed) => {
    picked = pressed.textContent;
    grade(picked === answer(card.text));
    show(true);
  },
};

function press(target) {
  const action = Object.keys(ACTIONS).find(
    (name) => target?.classList.contains(name),
  );
  if (!action) return;
  ACTIONS[action](target);
  $('.card').focus({ preventScroll: true });
}

const KEYS = { ' ': '.main', Enter: '.main', 1: '.again', 2: '.got' };

$('.answers').addEventListener('click', (event) => {
  press(event.target.closest('button'));
});
document.addEventListener('keydown', (event) => {
  const { key, target } = event;
  const busy = event.ctrlKey || event.metaKey || event.altKey || event.repeat
    || (KEYS[key] === '.main' && target.closest('a, button, input'));
  if (busy) return;
  const wanted = $(`.answers ${
    VOWELS.includes(key) ? `.vowel.v-${key}` : KEYS[key] ?? 'none'}`);
  if (!wanted) return;
  event.preventDefault();
  press(wanted);
});
$('form').addEventListener('change', deal);
document.addEventListener('visibilitychange', () => {
  if (!document.hidden && !card) deal();
});

$('.save').addEventListener('click', () => {
  const url = URL.createObjectURL(
    new Blob([write(log)], { type: 'application/json' }),
  );
  Object.assign(document.createElement('a'), {
    href: url,
    download: `nulsa-practice-${new Date().toISOString().slice(0, 10)}.json`,
  }).click();
  setTimeout(() => URL.revokeObjectURL(url), 60_000);
});
$('.restore').addEventListener('click', () => $('[type=file]').click());
$('[type=file]').addEventListener('change', async ({ target }) => {
  try {
    const before = log.length;
    say('');
    keep(read(await target.files[0].text()));
    deal();
    if (!$('.note').textContent) {
      const added = log.length - before;
      say(`Added ${added} ${added === 1 ? 'answer' : 'answers'}.`);
    }
  }
  catch {
    say('That file isn’t a saved copy from this page, so nothing changed.');
  }
  target.value = '';
});

log = stored();
deal();

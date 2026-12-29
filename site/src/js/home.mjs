import { COMPOUNDS, ROOTS } from './data.mjs';
import { check } from './nulsa.mjs';
import {
  buildWord, nameHue, RAIN, rainMeaning, rainSentence,
} from './phrases.mjs';
import { entry } from './seal.mjs';
import { Weather } from './weather.mjs';
import {
  dictionary, paint, RESPECTS, VOWELS,
} from './words.mjs';

const $ = (selector, from = document) => from.querySelector(selector);
const $$ = (selector, from = document) => [
  ...from.querySelectorAll(selector),
];
const chosen = (form, name) => new FormData(form).get(name) ?? '';

// Opening word. Press a vowel and the meaning moves.
function dial() {
  const letters = $('.word');
  const roots = { ...letters.dataset };
  const NOUNS = {
    nalsa: 'a language', narya: 'a person', maka: 'a machine',
    rakwa: 'a flower', maxa: 'a boat', ranka: 'a hand',
  };
  const PARTS = {
    a: (n) => `is ${n}`,
    e: (n) => `${n}, doing something`,
    i: (n) => `in the manner of ${n}`,
    o: (n) => `${n}, being affected or described`,
    u: (n) => `to or for ${n}`,
  };
  const HOW = {
    a: 'No comment on what kind.',
    e: 'It was born or made as one.',
    i: 'It looks or behaves like one.',
    o: 'Inside, it is made of the same stuff.',
    u: 'It does the job of one.',
  };
  let root = roots.root;
  let vowels = ['u', 'a'];

  const canvas = $('.hero canvas');
  const weather = new Weather(canvas, {
    cell: 6,
    shelter: ({ w, h, cell }) => {
      const mask = Object.assign(document.createElement('canvas'), {
        width: w, height: h,
      });
      const ctx = mask.getContext('2d');
      const box = canvas.getBoundingClientRect();
      ctx.scale(1 / cell, 1 / cell);
      $$('[data-letter]', letters).forEach((letter) => {
        const style = getComputedStyle(letter);
        const own = letter.getBoundingClientRect();
        ctx.font = `600 ${style.fontSize} Handjet`;
        ctx.textBaseline = 'alphabetic';
        const { fontBoundingBoxAscent: up, fontBoundingBoxDescent: down } = (
          ctx.measureText('n')
        );
        const base = own.top - box.top + (own.height + up - down) / 2;
        ctx.fillText(letter.dataset.letter, own.left - box.left, base);
      });

      return mask;
    },
    dry: ({ cell }) => {
      const box = canvas.getBoundingClientRect();

      return $$('.reading, .roots, .lead, .pitch p, header a')
        .map((part) => part.getBoundingClientRect())
        .map((r) => ({
          x: (r.left - box.left) / cell - 1,
          right: (r.right - box.left) / cell + 1,
          y: (r.top - box.top) / cell - 1,
          bottom: (r.bottom - box.top) / cell + 1,
        }));
    },
  });

  function show() {
    const [first, last] = vowels;
    const middle = root.slice(2, -1);
    const noun = NOUNS[root];
    letters.innerHTML = [
      `<span data-letter="${root[0]}">${root[0]}</span>`,
      first, `<span data-letter="${middle}">${middle}</span>`, last,
    ].map((piece, i) => (i % 2 === 0 ? piece : (
      `<button type="button" data-slot="${(i - 1) / 2}" data-letter="${piece}"`
      + ` class="v-${piece}" aria-label="${i === 1 ? 'First' : 'Last'} vowel, `
      + `${piece}. Press for the next one.">${piece}</button>`
    ))).join('');
    const word = root[0] + first + middle + last;
    $('.reading').innerHTML = `${paint(word)} <span>${PARTS[last](noun)}`
      + `${first === 'a' ? '' : `, ${RESPECTS[first]}`}.</span>`
      + ` <span class="soft">${HOW[first]}</span>`;
    weather.reshelter();
  }

  function turn(slot, step) {
    const at = VOWELS.indexOf(vowels[slot]) + step + VOWELS.length;
    vowels[slot] = VOWELS[at % VOWELS.length];
    show();
    $(`[data-slot="${slot}"]`, letters).focus({ preventScroll: true });
  }
  letters.addEventListener('click', (event) => {
    const { slot } = event.target.dataset;
    if (slot) turn(+slot, 1);
  });
  letters.addEventListener('keydown', (event) => {
    const step = { ArrowUp: 1, ArrowDown: -1 }[event.key];
    const { slot } = event.target.dataset;
    if (!step || !slot) return;
    event.preventDefault();
    turn(+slot, step);
  });
  $('.roots').addEventListener('change', (event) => {
    root = event.target.value;
    vowels = [vowels[0], 'a'];
    show();
  });
  document.fonts.load('600 100px Handjet').then(show);
}

// How do you know it's raining?
function rain() {
  const form = $('#rain form');
  const weather = new Weather($('#rain canvas'), { cell: 6 });
  function show() {
    const [source, denial] = ['source', 'denial'].map((n) => chosen(form, n));
    $('.where', form).disabled = !denial;
    const where = denial ? chosen(form, 'where') : 'rain';
    const said = rainSentence(source, denial, where);
    const hidden = where === 'knowing';
    $('#rain .said').innerHTML = paint(said);
    $('#rain .means').textContent = rainMeaning(source, denial, where);
    $('#rain .view').textContent = hidden
      ? 'On the screen: static. There may be rain behind it, or not.'
      : RAIN.view[source];
    weather.set({ source, denial, where });
  }
  form.addEventListener('change', show);
  show();
}

// Which bed?
function promise() {
  const form = $('#promise form');
  const grid = $('#promise .beds');
  const NIGHTS = 7;
  const BEDS = 4;
  function show() {
    const pick = chosen(form, 'pick');
    const said = `am we fata on al rati ux ${pick} sanko yu kaya.`
      .replace('  ', ' ');
    const nights = Array.from({ length: NIGHTS }, () => (
      pick === 'il' ? Math.floor(Math.random() * BEDS) : 1
    ));
    grid.innerHTML = Array.from({ length: BEDS }, (_, bed) => (
      nights.map((yours) => (
        `<i class="${pick ? '' : 'hidden'}${
          pick && yours === bed ? 'yours' : ''}"></i>`
      )).join('')
    )).join('');
    const found = check(said).problems;
    $('#promise .said').innerHTML = paint(said);
    $('#promise .means').textContent = {
      ol: 'I promise that every night a bed will be there for you, the same '
        + 'one.',
      il: 'I promise that every night a bed will be there for you, and it '
        + 'may be a different one.',
      '': 'I promise that every night a bed will be there for you.',
    }[pick];
    const verdict = $('#promise .verdict');
    verdict.textContent = found.length
      ? `Refused. ${found[0]}.`
      : 'Accepted.';
    verdict.classList.toggle('bad', found.length > 0);
  }
  form.addEventListener('change', show);
  $('#promise [value=il]').addEventListener('click', show);
  show();
}

// Every child what?
function reply() {
  const form = $('#reply form');
  const MEANS = {
    'ar al parne.': 'Every child.',
    'ar al parne ol karyo.': 'Every child, and it’s one book for all of them.',
    'ar al parne il karyo.': 'Every child, and their books may differ.',
  };
  function show() {
    const said = chosen(form, 'answer');
    const refused = check(`ar xe karyo nara? ${said}`).problems.length > 0;
    const verdict = $('#reply .verdict');
    $('#reply .ward .said').innerHTML = paint(said);
    $('#reply .means').textContent = MEANS[said];
    verdict.textContent = refused
      ? 'Refused. Is it one book, or may each child’s be different?'
      : 'Accepted.';
    verdict.classList.toggle('bad', refused);
  }
  form.addEventListener('change', show);
  show();
}

// Boathouse or houseboat?
function build() {
  const form = $('#build form');
  const known = new Map(COMPOUNDS.map((c) => [c.word, c.meaning]));
  function show() {
    const { word, meaning } = buildWord(
      ...['first', 'link', 'second'].map((name) => chosen(form, name)),
    );
    const listed = known.get(word);
    $('#build .said').innerHTML = paint(word);
    $('#build .means').innerHTML = meaning
      + (listed ? ` <span class="soft">In the lexicon: ${listed}.</span>` : '');
  }
  form.addEventListener('change', show);
  show();
}

// Where does blue end?
function colour() {
  const slider = $('#colour input');
  const show = () => {
    const { nulsa, english } = nameHue(+slider.value);
    $('#colour .swatch').style.setProperty('--hue', slider.value);
    $('#colour .nulsa').innerHTML = paint(nulsa);
    $('#colour .english').textContent = `English calls this ${english}`;
    slider.setAttribute('aria-valuetext', `${nulsa}, ${english}`);
  };
  slider.addEventListener('input', show);
  show();
}

// Astra's poem, line by line.
function poem() {
  const lines = $$('#poem .line');
  const buttons = $$('#poem button');
  const audio = new Audio();
  let playing = null;
  function stop() {
    audio.pause();
    playing = null;
    lines.forEach((line) => line.classList.remove('now'));
    buttons.forEach((button) => button.setAttribute('aria-pressed', 'false'));
  }
  function play(voice, i) {
    if (i === lines.length) {
      stop();

      return;
    }
    lines.forEach((line, n) => line.classList.toggle('now', n === i));
    audio.src = `/audio/ranko-${voice}-${i + 1}.mp3`;
    audio.onended = () => playing === voice && setTimeout(
      () => playing === voice && play(voice, i + 1),
      350,
    );
    audio.play().catch(stop);
  }
  buttons.forEach((button) => button.addEventListener('click', () => {
    const { voice } = button.dataset;
    const again = playing === voice;
    stop();
    if (again) return;
    playing = voice;
    button.setAttribute('aria-pressed', 'true');
    play(voice, 0);
  }));
}

// Say something.
function say() {
  const input = $('#say textarea');
  const describe = dictionary(ROOTS, COMPOUNDS);
  const out = $('#say .words');
  const verdict = $('#say .verdict');
  function judge(text) {
    const { parses, problems } = check(text);
    if (parses === 0) {
      return 'These are possible words, but not a sentence yet. Start each '
        + 'sentence with a word like or, and give it one word ending in -a.';
    }
    if (parses > 1) return `This reads ${parses} ways. Please tell us.`;

    return problems.map((p) => `Refused. ${p}.`).join(' ');
  }
  function show() {
    const text = input.value;
    $('#say .lunya').textContent = text;
    const words = text.match(/[A-Za-z]+/g) ?? [];
    let trouble = '';
    let missing = false;
    const cards = words.map((word) => {
      try {
        const { meaning, part, missing: unlisted } = describe(word);
        missing ||= unlisted;

        return entry(word, meaning, part);
      }
      catch (error) {
        trouble ||= `${error.message[0].toUpperCase()}${
          error.message.slice(1)}. Nulsa words look like marko, or, we.`;

        return `<li class="bad"><div class="seals"></div>${word}`
          + '<span>not a Nulsa word</span></li>';
      }
    });
    out.innerHTML = cards.join('');
    if (words.length) trouble ||= judge(text);
    let fine = 'This reads exactly one way and breaks no rules.';
    if (missing) {
      fine = 'This reads exactly one way, but it uses a word the lexicon '
        + 'doesn’t have yet.';
    }
    else if (words.length && !trouble && check(text).short) {
      fine = 'This reads exactly one way. Without a main word ending in -a, '
        + 'a sentence is a short reply. It borrows that word from an earlier '
        + 'one.';
    }
    verdict.textContent = trouble || (words.length ? fine : '');
    verdict.classList.toggle('bad', Boolean(trouble));
  }
  input.addEventListener('input', show);
  $('#say .examples').addEventListener('click', (event) => {
    const { text } = event.target.closest('button')?.dataset ?? {};
    if (!text) return;
    input.value = text;
    show();
  });
  show();
}

[dial, rain, promise, reply, build, colour, poem, say].forEach(
  (start) => start(),
);

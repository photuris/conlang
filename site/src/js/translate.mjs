import { ENGLISH, PHRASES } from './data.mjs';
import { dictionary, splitSentences, translateSentence } from './english.mjs';
import { check } from './nulsa.mjs';
import { reader } from './reading.mjs';
import { lunya, paint } from './words.mjs';

const $ = (selector) => document.querySelector(`.translate ${selector}`);
const words = dictionary(ENGLISH, PHRASES);
const readAloud = reader(ENGLISH);
const byNulsa = new Map(
  ENGLISH.filter((w) => ['noun', 'mass'].includes(w.kind)).reverse()
    .map((w) => [w.nulsa, w.english]),
);

// What somebody chose, by sentence, so that typing on doesn't lose it.
const choices = new Map();

const escape = (text) => text.replace(
  /[&<>"]/g,
  (c) => `&#${c.charCodeAt(0)};`,
);
const chosenSource = () => new FormData($('form')).get('source');

const button = (action, value, text, isOn) => (
  `<button type="button" data-${action}="${value}" aria-pressed="${isOn}">${
    text}</button>`
);

/** Three people and their things, to show what each choice allows. */
function scenes(pick) {
  const people = (things) => things.map((n) => (
    `<i class="who"></i><i class="thing t${n}"></i>`
  )).join('');
  const scene = (things, caption, fits) => (
    `<figure class="${fits ? '' : 'refused'}"><div aria-hidden="true">${
      people(things)}</div><figcaption>${caption}${
      pick ? ` <b>${fits ? 'Fits.' : 'Can’t be.'}</b>` : ''
    }</figcaption></figure>`
  );

  return `<div class="scenes">${
    scene([1, 1, 1], 'The same one for all.', true)
  }${scene([1, 2, 3], 'A different one each.', pick !== 'ol')}</div>`;
}

function question(choice, i) {
  const thing = byNulsa.get(choice.word) ?? 'thing';

  return `<div class="choice"><p>${choice.pick
    ? `The ${thing}:`
    : `English doesn’t say if it is always the same ${thing}. Nulsa won’t `
      + 'let you leave that open.'}</p><p class="play">${
    button('pick', `${i}:ol`, 'always the same one', choice.pick === 'ol')}${
    button('pick', `${i}:il`, 'it may differ', choice.pick === 'il')}</p>${
    scenes(choice.pick)}</div>`;
}

function trouble({ missing, stuck, refused }) {
  if (missing) {
    const list = missing.map((w) => `“${escape(w)}”`).join(', ');

    return `I don’t know ${list}. Try another word, or look in the `
      + '<a href="/lexicon">lexicon</a>.';
  }
  if (refused) return escape(refused);

  return `I know the words but not this kind of sentence. I lost it at “${
    escape(stuck)}”. A shorter one may work.`;
}

function result(sentence, before, named) {
  const own = choices.get(sentence) ?? { picks: [] };
  const options = { source: chosenSource(), named, ...own };
  const found = translateSentence(sentence, words, options);
  const start = `<li data-sentence="${escape(sentence)}">`;
  if (!found.readings) {
    return {
      html: `${start}<p class="soft">${escape(sentence)}</p>`
        + `<p class="verdict bad">${trouble(found)}</p></li>`,
    };
  }
  const { readings } = found;
  const meanings = readings.map(({ nulsa }) => {
    const size = splitSentences(nulsa).length;

    return readAloud(`${before} ${nulsa}`).slice(-size).join(' ');
  });
  const shown = readings.length > 1 ? own.reading : 0;
  const which = readings.length > 1
    ? `<div class="choice"><p>This can mean ${readings.length} things. Which `
      + `one?</p><p class="play">${meanings.map((m, i) => button(
        'reading',
        i,
        escape(m || readings[i].nulsa),
        i === shown,
      )).join('')}</p></div>`
    : '';
  if (!readings[shown]) return { html: `${start}${which}</li>` };
  const {
    nulsa, notes, unsaid, choices: open, isPast,
  } = readings[shown];
  const isOpen = open.some((c) => !c.pick);
  const { parses, problems } = check(`${before} ${nulsa}`);
  const isSound = parses === 1 && (isOpen || !problems.length);
  if (!isSound) {
    return {
      html: `${start}<p class="verdict bad">I can’t put “${escape(sentence)
      }” into Nulsa that passes the checker.</p></li>`,
    };
  }
  const left = unsaid.length || own.before
    ? `<p class="soft">${unsaid.length
      ? `Left out, because Nulsa doesn’t need it: ${unsaid.join(', ')}.` : ''}${
      isPast ? ` ${button(
        'before',
        '',
        own.before ? 'Leave out the past' : 'Say that it’s past',
        Boolean(own.before),
      )}` : ''}</p>`
    : '';

  return {
    nulsa: isOpen ? '' : nulsa,
    named: readings[shown].named,
    html: `${start}${which}${open.map(question).join('')}${isOpen ? '' : (
      `<p class="said">${paint(nulsa)}</p>${lunya(escape(nulsa))}`
      + `<p class="means"><span class="soft">Read back:</span> ${
        escape(meanings[shown])}</p>`
    )}${left}${notes.map((n) => `<p class="soft">${escape(n)}</p>`).join('')
    }</li>`,
  };
}

function show() {
  let before = '';
  let named;
  const items = splitSentences($('textarea').value).map((sentence) => {
    const { html, nulsa, named: last } = result(sentence, before, named);
    if (nulsa) {
      before = `${before} ${nulsa}`.trim();
      named = last;
    }

    return html;
  });
  $('.results').innerHTML = items.join('');
}

$('textarea').addEventListener('input', show);
$('form').addEventListener('change', show);
$('.examples').addEventListener('click', ({ target }) => {
  if (!target.matches('button')) return;
  $('textarea').value = target.textContent.replaceAll('’', "'");
  show();
});
$('.results').addEventListener('click', ({ target }) => {
  const pressed = target.closest('button');
  if (!pressed) return;
  const { sentence } = pressed.closest('li').dataset;
  const own = choices.get(sentence) ?? { picks: [] };
  const { pick, reading } = pressed.dataset;
  const [slot, value] = (pick ?? '').split(':');
  choices.set(sentence, {
    ...own,
    ...(pick && { picks: Object.assign([...own.picks], { [slot]: value }) }),
    ...(reading && { reading: Number(reading), picks: [] }),
    ...('before' in pressed.dataset && { before: !own.before }),
  });
  const data = Object.entries(pressed.dataset)[0];
  show();
  // The list is drawn again, so put the focus back on the same button.
  [...document.querySelectorAll('.results li')]
    .find((li) => li.dataset.sentence === sentence)
    ?.querySelector(`[data-${data[0]}="${data[1]}"]`)?.focus();
});
show();

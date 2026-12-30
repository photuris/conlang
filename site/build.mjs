// Builds the site into dist/ from src/, ../docs and ../lexicon.
import {
  cpSync, mkdirSync, readFileSync, rmSync, writeFileSync,
} from 'node:fs';
import { marked } from 'marked';

import { classify } from './src/js/nulsa.mjs';
import { entry, paint } from './src/js/words.mjs';

const here = (path) => new URL(path, import.meta.url);
const text = (path) => readFileSync(here(path), 'utf8');
const REPO = 'https://github.com/photuris/conlang';
const DOCS = {
  primer: 'Primer', words: 'Building words', script: 'Lunya',
  grammar: 'Grammar', texts: 'Texts', design: 'Design', roots: 'Roots',
};
const FONTS = [
  ['handjet', 'handjet-latin-full-normal'],
  ['atkinson-hyperlegible-next', 'atkinson-hyperlegible-next-latin-wght-normal'],
  ['atkinson-hyperlegible-next', 'atkinson-hyperlegible-next-latin-ext-wght-normal'],
  ['atkinson-hyperlegible-next', 'atkinson-hyperlegible-next-latin-wght-italic'],
  ['atkinson-hyperlegible-mono', 'atkinson-hyperlegible-mono-latin-wght-normal'],
];

const table = (path) => {
  const [head, ...rows] = text(path).trim().split('\n').map(
    (line) => line.split('\t'),
  );

  return rows.map((row) => Object.fromEntries(
    head.map((name, i) => [name, row[i] ?? '']),
  ));
};
const roots = table('../lexicon/roots.tsv');
const compounds = table('../lexicon/compounds.tsv');
const taught = text('../lexicon/learning-order.txt').trim().split('\n');
const english = table('../lexicon/english.tsv');
const phrases = table('../lexicon/phrases.tsv');

const fill = (html) => html.replace(/\{\{(.+?)\}\}/g, (_, nulsa) => (
  paint(nulsa)
));

function page(name, title, description, body, script = '') {
  const path = name === 'index' ? '' : name;
  const html = text('src/shell.html')
    .replaceAll('<!--title-->', title)
    .replaceAll('<!--description-->', description)
    .replaceAll('<!--path-->', path)
    .replace('<!--body-->', () => body)
    .replace('<!--script-->', script && (
      `<script type="module" src="/js/${script}.mjs"></script>`
    ))
    .replace(`href="/${path}"`, `href="/${path}" aria-current="page"`);
  writeFileSync(here(`dist/${name}.html`), fill(html));
}

function isNulsa(code) {
  const words = code.match(/[A-Za-z]+/g);
  try {
    return Boolean(words) && /^[A-Za-z .?!]+$/.test(code)
      && words.map(classify).some((w) => w.kind !== 'name');
  }
  catch {
    return false;
  }
}

const escape = (code) => code.replaceAll('&', '&amp;')
  .replaceAll('<', '&lt;');

const slug = (heading) => heading.toLowerCase().replace(/<[^>]+>/g, '')
  .replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

marked.use({
  renderer: {
    codespan: ({ text: code }) => (
      isNulsa(code) ? paint(code) : `<code>${escape(code)}</code>`
    ),
    code({ text: code }) {
      const lines = code.split('\n').map((line) => {
        const [, first, rest] = line.match(/^(.*?)(\s{2,}.*)?$/);

        return isNulsa(first)
          ? `<span class="row">${paint(first)}${
            rest ? `<span>${escape(rest.trim())}</span>` : ''}</span>`
          : `<span class="row"><span>${escape(line)}</span></span>`;
      });

      return `<div class="lines">${lines.join('')}</div>`;
    },
    heading({ tokens, depth }) {
      const inner = this.parser.parseInline(tokens);

      return `<h${depth} id="${slug(inner)}">${inner}</h${depth}>`;
    },
    link({ href, tokens }) {
      const inner = this.parser.parseInline(tokens);
      const doc = href.match(/^(\w+)\.md(#.*)?$/);
      const target = doc
        ? `/${doc[1]}${doc[2] ?? ''}`
        : href.replace(/^\.\.\/assets\//, '/assets/')
          .replace(/^\.\.\//, `${REPO}/blob/main/`);

      return `<a href="${target}">${inner}</a>`;
    },
    image: ({ href, text: alt }) => (
      `<img src="${href.replace('../assets/', '/assets/')}" alt="${alt}">`
    ),
  },
});

const wrapTables = (html) => html.replaceAll('<table>', '<div class="wide"><table>')
  .replaceAll('</table>', '</table></div>');

function entries() {
  const group = (title, items) => (
    `<section class="group"><h2>${title}</h2><ul class="words">${
      items.join('')}</ul></section>`
  );
  const fields = [...new Set(roots.map((r) => r.field))];

  return [
    ...fields.map((field) => group(
      field[0].toUpperCase() + field.slice(1),
      roots.filter((r) => r.field === field).map((r) => entry(
        r.root,
        r.meaning,
        r.language === 'coined' ? 'coined' : `${r.language} <i>${r.hook}</i>`,
      )),
    )),
    group('Compounds', compounds.map((c) => entry(c.word, c.meaning, ''))),
  ].join('');
}

rmSync(here('dist'), { recursive: true, force: true });
mkdirSync(here('dist/fonts'), { recursive: true });
['js', 'audio', 'style.css', 'og.png', 'touch-icon.png'].forEach(
  (name) => cpSync(here(`src/${name}`), here(`dist/${name}`), {
    recursive: true,
  }),
);
cpSync(here('../assets'), here('dist/assets'), { recursive: true });
cpSync(here('../assets/script/icon.svg'), here('dist/icon.svg'));
FONTS.forEach(([family, file]) => cpSync(
  here(`node_modules/@fontsource-variable/${family}/files/${file}.woff2`),
  here(`dist/fonts/${file}.woff2`),
));
writeFileSync(here('dist/js/data.mjs'), [
  `export const ROOTS = ${JSON.stringify(
    roots.map(({
      root, meaning, field, hook, language,
    }) => ({
      root, meaning, field, hook, language, taught: taught.indexOf(root),
    })),
  )};`,
  `export const COMPOUNDS = ${JSON.stringify(
    compounds.map(({ word, meaning }) => ({ word, meaning })),
  )};`,
  `export const ENGLISH = ${JSON.stringify(english)};`,
  `export const PHRASES = ${JSON.stringify(phrases)};`,
].join('\n'));

const ABOUT = 'A constructed language for people and machines, where one '
  + 'vowel says how you know.';
page(
  'index',
  'Nulsa',
  ABOUT,
  text('src/index.html').replace('<!--roots-->', roots.length),
  'home',
);
page(
  'lexicon',
  'Lexicon · Nulsa',
  `${roots.length} root words of Nulsa and the compounds built from them.`,
  text('src/lexicon.html').replace('<!--entries-->', entries),
  'lexicon',
);
page(
  'translate',
  'Translate · Nulsa',
  'Turn simple English into Nulsa. It asks when English leaves something out.',
  text('src/translate.html').replace(
    '<!--english-->',
    new Set(english.map((w) => w.english)).size,
  ),
  'translate',
);
page(
  'practice',
  'Practice · Nulsa',
  'Learn the words and vowels of Nulsa a few at a time.',
  text('src/practice.html'),
  'practice',
);
Object.entries(DOCS).forEach(([name, title]) => {
  const article = wrapTables(marked.parse(text(`../docs/${name}.md`)));
  const isScript = name === 'script';
  page(
    name,
    `${title} · Nulsa`,
    isScript ? 'Lunya, the script of Nulsa. Type a word and see it.' : ABOUT,
    `<article class="doc">${isScript
      ? article.replace('<h2', () => `${text('src/script.html')}<h2`)
      : article}</article>`,
    isScript ? 'script' : '',
  );
});
page(
  '404',
  'Not found · Nulsa',
  ABOUT,
  '<article class="doc"><h1>{{ak or ho kaya.}}</h1><p>From looking, I can’t '
    + 'say whether it exists. It isn’t at this address.</p>'
    + '<p><a href="/">Go to the front page</a></p></article>',
);
console.log(`built ${Object.keys(DOCS).length + 5} pages`);

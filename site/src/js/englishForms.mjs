// The forms an English word can take: plurals, tenses and "bigger".
const IRREGULAR_MORE = { good: 'better', bad: 'worse', far: 'further' };

export function plural(word) {
  if (/[^aeiou]y$/.test(word)) return `${word.slice(0, -1)}ies`;

  return /(s|x|ch|sh|[^aeiou]o)$/.test(word) ? `${word}es` : `${word}s`;
}

function stem(word) {
  const doubles = /^[^aeiou]*[aeiou][^aeiouwxy]$/.test(word);

  return doubles ? word + word.at(-1) : word;
}

export const ing = (word) => {
  if (/[^aeiou]ie$|^lie$|^die$/.test(word)) return `${word.slice(0, -2)}ying`;

  return `${/[^e]e$/.test(word) ? word.slice(0, -1) : stem(word)}ing`;
};
export const past = (word) => {
  if (word.endsWith('e')) return `${word}d`;
  if (/[^aeiou]y$/.test(word)) return `${word.slice(0, -1)}ied`;

  return `${stem(word)}ed`;
};
export const more = (word) => {
  if (word in IRREGULAR_MORE) return IRREGULAR_MORE[word];
  if (word.endsWith('e')) return `${word}r`;
  if (/[^aeiou]y$/.test(word)) return `${word.slice(0, -1)}ier`;

  return `${stem(word)}er`;
};

/** Every form of every word, and what it stands for. */
export function forms(rows) {
  const index = new Map();
  const add = (text, entry) => {
    index.set(text, [...(index.get(text) ?? []), entry]);
  };
  rows.forEach((row) => {
    const [first, ...rest] = row.english.split(' ');
    const phrase = (word) => [word, ...rest].join(' ');
    const irregular = row.forms ? row.forms.split(' ') : [];
    add(row.english, { ...row, form: 'base' });
    if (row.kind === 'noun') {
      add(irregular[0] ?? plural(row.english), { ...row, form: 'plural' });
    }
    if (row.kind === 'quality' && !rest.length) {
      add(more(first), { ...row, form: 'more' });
    }
    if (row.kind === 'verb') {
      const third = first === 'have' ? 'has' : plural(first);
      add(phrase(third), { ...row, form: 's' });
      add(phrase(ing(first)), { ...row, form: 'ing' });
      add(phrase(irregular[0] ?? past(first)), { ...row, form: 'past' });
      add(phrase(irregular[1] ?? past(first)), { ...row, form: 'part' });
    }
  });

  return index;
}

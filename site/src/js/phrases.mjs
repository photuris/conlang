// Sentences and names the page builds from its controls.

export const RAIN = {
  world: {
    '': 'it’s raining',
    a: 'it isn’t raining',
    e: 'it isn’t raining any more',
    i: 'it only looks like rain',
    u: 'it isn’t raining yet',
  },
  source: {
    a: 'I won’t say how I know, but',
    e: 'I’m told',
    i: 'I feel or remember that',
    o: 'I can see that',
    u: 'I reckon',
  },
  unknown: {
    a: {
      a: 'I’m not claiming it is raining, or that it isn’t.',
      e: 'I no longer claim to know whether it’s raining.',
      i: 'I only seem to be claiming that it’s raining.',
      u: 'I’m not claiming anything yet about the rain.',
    },
    e: {
      a: 'Nobody has told me whether it’s raining.',
      e: 'Nobody tells me any more whether it’s raining.',
      i: 'I only seem to have been told that it’s raining.',
      u: 'Nobody has told me yet whether it’s raining.',
    },
    i: {
      a: 'I don’t feel or remember whether it’s raining.',
      e: 'I no longer feel or remember whether it’s raining.',
      i: 'I only seem to feel or remember rain.',
      u: 'I don’t feel yet whether it’s raining.',
    },
    o: {
      a: 'From looking, I can’t say whether it’s raining.',
      e: 'I can no longer see whether it’s raining.',
      i: 'I only seem to see rain.',
      u: 'I haven’t seen yet whether it’s raining.',
    },
    u: {
      a: 'I can’t work out whether it’s raining.',
      e: 'I can no longer work out whether it’s raining.',
      i: 'I only seem to have worked out that it’s raining.',
      u: 'I haven’t worked out yet whether it’s raining.',
    },
  },
  view: {
    a: 'On the screen: something is being kept from you, and you can tell.',
    e: 'On the screen: no rain, only a signal from someone who has seen it.',
    i: 'On the screen: a memory, slow and smeared.',
    o: 'On the screen: the weather itself.',
    u: 'On the screen: the ground, and no rain. The rest is reasoning.',
  },
};

export function rainSentence(source, denial, where) {
  const not = denial && `${denial}k`;

  return `${[
    ...(where === 'knowing' ? [not, `${source}r`] : [`${source}r`, not]),
    'mafa',
  ].filter(Boolean).join(' ')}.`;
}

export const rainMeaning = (source, denial, where) => (
  where === 'knowing'
    ? RAIN.unknown[source][denial]
    : `${RAIN.source[source]} ${RAIN.world[denial]}.`
);

const HUE_WORDS = [
  ['para', 29, 110], ['falya', 110, 142], ['talsa', 142, 264],
  ['nala', 264, 305], ['larma', 305, 389],
];
const SEAMS = [
  ['larmanpara', 'red', 29], ['paranfalya', 'yellow', 110],
  ['falyantalsa', 'green', 142], ['talsannala', 'blue', 264],
  ['nalanlarma', 'purple', 305], ['larmanpara', 'red', 389],
];

export function nameHue(hue) {
  const seam = SEAMS.find(([, , at]) => Math.abs(hue - at) < 7);
  if (seam) return { nulsa: seam[0], english: seam[1] };
  const [word, from, to] = HUE_WORDS.find(([, a, b]) => hue >= a && hue < b);
  const [left, right] = [from, to].map(
    (edge) => SEAMS.find(([, , at]) => at === edge)[1],
  );

  return { nulsa: word, english: `something between ${left} and ${right}` };
}

export const FIRST = {
  maxa: ['a boat', 'boats'],
  marka: ['a bird', 'birds'],
  karya: ['a book', 'books'],
  maka: ['a machine', 'machines'],
  rafa: ['a friend', 'friends'],
};
export const SECOND = {
  narpa: 'a house',
  talta: 'a group',
  parna: 'a child',
  paxa: 'a place',
  lara: 'a picture',
};
const JOINS = {
  a: ([one]) => `that is also ${one}`,
  e: ([one]) => `from ${one}`,
  i: ([one]) => `like ${one}`,
  o: ([, many]) => `of ${many}`,
  u: ([, many]) => `for ${many}`,
};

export function buildWord(first, link, second) {
  const meaning = `${SECOND[second]} ${JOINS[link](FIRST[first])}`;

  return {
    word: `${first.slice(0, -1)}${link}n${second}`,
    meaning: `${meaning[0].toUpperCase()}${meaning.slice(1)}.`,
  };
}

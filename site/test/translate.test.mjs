import assert from 'node:assert/strict';
import test from 'node:test';

import { check, rootsOf } from '../src/js/nulsa.mjs';
import { reader } from '../src/js/reading.mjs';
import {
  ENGLISH, PHRASES, said, table, translate,
} from './words.mjs';

const readAloud = reader(ENGLISH);
const isSound = (nulsa) => {
  const { parses, problems } = check(nulsa);

  return parses === 1 && problems.length === 0;
};

// One reading each, checked by hand against the grammar.
const PAIRS = {
  'I see a bird.': 'ar we marko parta.',
  'The big bird eats the small fish.': 'ar mawi marke lati pasko fanka.',
  'The child is not sleeping.': 'ar parne ak pakwa.',
  'The child hasn’t slept yet.': 'ar parne uk pakwa.',
  'The child doesn’t sleep any more.': 'ar parne ek pakwa.',
  'The child is still sleeping.': 'ar parne ak ek pakwa.',
  'The child has already eaten.': 'ar parne ak uk fanka.',
  'I have no food.': 'ar we ak kaso ralya.',
  'No child sleeps.': 'ar al parne ak pakwa.',
  'I don’t know every word.': 'ar we ak al farpo sanya.',
  'I don’t sleep every night.': 'ar we ak al rati ux pakwa.',
  'I never sleep.': 'ar al tampi ux we ak pakwa.',
  'Every child read the book.': 'ar al parne ol karyo karyonparta.',
  'Give a wall to him.': 'um ye hu narponmapo farma.',
  'Give a book to their friend.': 'um ye hi rafu karyo farma.',
  'I am in this house.': 'ar ul narpontaspi ux wo kaya.',
  'I gave him his book.': 'ar we hu hi karyo farma.',
  'A woman reads his book.': 'ar hi karyo fahannarye karyonparta.',
  'No child reads a book every day.': (
    'ar al parne ak al kani ux il karyo karyonparta.'
  ),
  'I saw the bird and its mother.': 'ar we marko ax hi fahanfampo parta.',
  'Come with your father.': 'um ye ax yi nantanfampe raxi fara.',
  'How long did you stay?': 'as xi tamponmansi ux ye mana.',
  'How many birds did you see?': 'as ye xi mansi marko parta.',
  'I like this book.': 'ar we ul karyo lati lawa.',
  'Wash your hands.': 'um ye yi ranko faski nafontaha.',
  'We are free and love our country.': (
    'ar wo malya. ar we wi falontano lawa.'
  ),
  'Never go.': 'um al tampi ux ye ak salsa.',
  'My friend sees him.': 'ar ho wi rafe parta.',
  'The child sees herself.': 'ar parne ho parta.',
  'I want you to stay.': 'ar we naha on ye mana.',
  'I want to stay.': 'ar we nahi mana.',
  'I’m not going because it’s raining.': 'ar we en mafa ux ak salsa.',
  'I’m staying because it’s raining.': 'ar we mana en mafa.',
  'If it rains, I will stay.': 'ar an mafa ux we sari mana.',
  'You must not go.': 'em ak ye salsa.',
  'You don’t have to go.': 'ak em ye salsa.',
  'You may go.': 'ak em ak ye salsa.',
  'Please close the door.': 'um ye panto fana.',
  'Don’t fall.': 'um yo ak pafa.',
  'Show me the book.': 'um ye karyo wu partontaha.',
  'You are bigger than me.': 'ar ye wo mawi nama.',
  'Who saw the bird?': 'as xe marko parta.',
  'What did the bird see?': 'as marke xo parta.',
  'Why isn’t the child sleeping?': 'as en xa ux parne ak pakwa.',
  'The book that I read is good.': (
    'ar karyo in we ho karyonparta ux fansa.'
  ),
  'My name is Tom.': 'ar wi payo ha Tom.',
  'The bird is in the house.': 'ar marko narpontaspa.',
  'Thank you!': 'ir we yu kapa.',
  'Only the child saw the bird.': 'ar larni parne marko parta.',
  'The child saw only the bird.': 'ar parne larni marko parta.',
  'Only Tom knows this book.': 'ar larni he Tom ul karyo sanya.',
  'Only the child did not sleep.': 'ar larni parne ak pakwa.',
  'Please give only this book to me.': 'um ye ul larni karyo wu farma.',
  'You should sleep.': 'ar ye paspi pakwa.',
  'I love rain and snow.': 'ar we mafo ax ralpanmafo lawa.',
  'You should eat every day.': 'ar al kani ux ye paspi fanka.',
  'You should not go.': 'ar paspa on ye ak salsa.',
  'You should never go.': 'ar paspa on al tampi ux ye ak salsa.',
  'Should I wait?': 'as we paspi sasta.',
  'You are allowed to go.': 'ak em ak ye salsa.',
  'You are not allowed to go.': 'em ak ye salsa.',
  'The parent lets the child play.': 'ar fampe rasa on parne nalta.',
  'I do not allow you to take this book.': (
    'ar we ak rasa on ye ul karyo kalka.'
  ),
  'Let him sleep.': 'um ye rasa on he pakwa.',
  'Tom is allowed to go.': 'ak em ak he Tom salsa.',
  'There is not enough water here.': 'ar ul paxi ux ak tarpi fasko kaya.',
  'I like this book again.': 'ar we ul karyo pansi lati lawa.',
  'My father should go.': 'ar wi nantanfampe paspi salsa.',
  'If Tom comes, I will let him stay.': (
    'ar an he Tom fara ux we sari rasa on he mana ux.'
  ),
  'Let’s sleep.': 'um we pakwa.',
  'I have enough food.': 'ar we tarpi kaso ralya.',
  'The food is not sweet enough.': 'ar kaso ak tarpi salta.',
  'The water is too hot.': 'ar fasko maponnami karma.',
  'You have too many books.': 'ar ye maponnami karyo ralya.',
  'I ate too much.': 'ar we maponnami fanka.',
  'Push the door.': 'um ye panto palsa.',
  'The child pulls the boat to the house.': 'ar parne maxo narpu larka.',
  'The white bird laughed.': 'ar maspi marke lafa.',
  'Please sit down.': 'um ye mali larsa.',
  'The child stood up.': 'ar parne mali sampa.',
};

test('sentences come out as the grammar says', () => {
  Object.entries(PAIRS).forEach(([english, nulsa]) => {
    assert.deepEqual(said(english), [nulsa], english);
  });
});

test('it refuses, and says why', () => {
  const kinds = {
    missing: [
      'Turn left.', 'Hurry home.', 'I saw a zebra.',
      'The doctor diagnosed me.',
    ],
    stuck: [
      'I eat with a knife.', 'Sit here by yourself.',
      'I see a car for children.', 'The bird is on time.', 'Bird.',
    ],
    refused: [
      'I see a man who loves her.', 'The child saw a bird that she loves.',
      'The child saw the bird and its mother.', 'I gave his friend his book.',
      'I gave you my word.',
      'Her friend’s book is old.', 'The child may not sleep.',
      'Every child doesn’t sleep.', 'Nobody has no food.',
      'The rain may fall.', 'They will not eat him.', 'Any child sleeps.',
      'Make yourself at home.',
    ],
  };
  Object.entries(kinds).forEach(([kind, texts]) => texts.forEach((text) => {
    const found = translate(text);
    assert.equal(found.readings, undefined, text);
    assert.ok(found[kind], `${text} ${JSON.stringify(found)}`);
  }));
});

// Astra and Neon found these. Each came out as good Nulsa that said something
// else, mostly because h- means the first one named.
const ATTACKS = [
  'Do not eat and drink.', 'I want you to stay and sleep.',
  'I can eat and sleep.', 'No child eats and sleeps.',
  'Every child eats and sleeps.', 'I will eat and sleep.',
  'I think that Tom sleeps and Mary eats.',
  'A woman is his mother.', 'A woman is her mother.',
  'A woman reads with his child.', 'I give her his book.',
  'I love him and her.', 'Must you go?', 'May we go?',
  'The man sees the woman and she leaves.', 'The man knows that she sleeps.',
  'The woman wants him to stay.', 'The child does not go with him.',
  'He talks with her.', 'Tom goes with her.', 'He and she go.',
  'He loves her mother.', 'He is his friend.', 'If he comes, she leaves.',
  'If the man comes, she leaves.', 'The woman fights with the man.',
  'The woman gave the child his book.', 'I gave the child his book.',
  'If he sees the child, he smiles.',
  'I need a hand.', 'Lie on your bed.', 'My house lies near a river.', 'I want a glass.',
  'The door is broken by the child.', 'I saw a certain bird.',
  'The doctor thinks it is big.', 'The doctor saw the book and it was red.',
  'The child saw the bird and it flew.',
  'The person saw the house and its door.', 'The man knows that they sleep.',
  'If the man comes, they leave.', 'Tom knows that she sleeps.',
  'Zoe knows that she sleeps.', 'The house has a window and it is open.',
  'The man saw the child and he smiled.',
  'I know that I must not eat.', 'I see a child who must not eat.',
  'If you must go, I will come.', 'I do not know whether you must not go.',
  'My father thinks that my brother loves himself.',
  'A man says that he sees him.', 'The book must be here.',
  'He must be here.', 'She may be sick.', 'It may rain.', 'It must rain.',
  'He must be sick.', 'You must always eat.', 'You must never eat.',
  'You must not eat any more.', 'Every child must not eat.',
  'The child did not see only the bird.', 'I want to eat only fish.',
  'Only the child must sleep.', 'Only the child sleeps every night.',
  'Only the child came with Tom.', 'Only the child ate and slept.',
  'Only the child slept because it rained.', 'Only I love only you.',
  'Only the child and the bird slept.', 'I only saw a bird.',
  'Only Tom eats every day.', 'Only Tom reads every night.',
  'Only Tom works in every room.', 'Only it rains.', 'Only it is cold.',
  'No child reads only this book.', 'Nobody saw only the bird.',
  'I have only two books.', 'Every child reads only one book.',
  'Only two birds fell.', 'I have only a few books.',
  'The child only slept.', 'I am the only child.', 'This is only a book.',
  'The water should be hot.', 'It should rain.', 'He should be here.',
  'The rain should fall.', 'No child should sleep.', 'Shouldn’t you go?',
  'If you should see Tom, wait.', 'You were allowed to go.',
  'You are always allowed to go.', 'I sleep too.', 'Am I allowed to go?',
  'Tom will let him stay.', 'Tom wants him to stay.', 'He lets him stay.',
  'The child allows him to stay.',
  'I like this book too much.', 'I like this book enough.',
  'Only the child should not go.',
  'I allow no one to sit.', 'I let nobody go.',
  'You should drink enough water and sleep.',
  'He runs fast enough.', 'I have too many big books.',
  'You should probably go.', 'Tom is always allowed to go.',
  'The box is too heavy to carry.', 'I allow that he sleeps.',
];

test('it refuses every sentence that the council broke it with', () => {
  ATTACKS.forEach((text) => {
    assert.equal(said(text), undefined, `${text} -> ${said(text)}`);
  });
});

test('he and she keep their meaning from one sentence to the next', () => {
  assert.deepEqual(said('The child ate and slept.'), [
    'ar parne fanka. ar he pakwa.',
  ]);
  assert.deepEqual(readAloud('ar parne fanka. ar he pakwa.'), [
    'A child eats.', 'The child sleeps.',
  ]);
  const { named } = translate('The man sleeps.').readings[0];
  assert.equal(translate('She eats.', { named }).readings, undefined);
  assert.deepEqual(said('He eats.', { named }), ['ar he fanka.']);
  assert.deepEqual(said('Tom reads her book.'), [
    'ar hi karyo he Tom karyonparta.',
  ]);
  assert.deepEqual(said('Everyone loves their mother.').at(0), (
    'ar al narye hi fahanfampo lawa.'
  ));
  assert.deepEqual(readAloud('ar an nantannarye fara ux he salsa.'), [
    'If a man comes, the man goes.',
  ]);
});

test('a name can start a sentence when it is clearly a name', () => {
  assert.deepEqual(said('Zoe sleeps.'), ['ar he Zoe pakwa.']);
  assert.deepEqual(said('Tom slept.'), ['ar he Tom pakwa.']);
});

test('a state that could be a deed is read as either', () => {
  assert.deepEqual(readAloud('ar panto parya.'), [
    'A door is open (or opens).',
  ]);
});

test('the reading never repeats an English word with two meanings', () => {
  const read = (text) => readAloud(said(text)[0])[0];
  assert.equal(read('Is this book free?'), 'This book is at liberty?');
  assert.equal(read('The stone is hard.'), 'A stone is firm.');
  assert.equal(read('The child is bright.'), 'A child is shining.');
  assert.equal(read('I see a bug.'), 'I see a software bug.');
  assert.equal(read('He told a lie.'), 'The one last named tells a lie.');
  assert.equal(
    read('There is not enough water here.'),
    'Not enough water is here.',
  );
  assert.equal(
    read('There is not enough water.'),
    'There is not enough water.',
  );
  assert.equal(
    read('There are not many birds.'),
    'There are not many birds.',
  );
  const shown = ENGLISH.filter((w) => w.shown);
  shown.forEach((w) => assert.notEqual(w.shown, w.english));
  assert.ok(shown.length > 10);
});

test('it offers every reading and picks none', () => {
  assert.equal(said('The light is light.').length, 2);
  assert.equal(said('It’s cold.').length, 2);
  assert.deepEqual(said('A woman reads her book.'), [
    'ar fahannarye hi karyo karyonparta.',
    'ar hi karyo fahannarye karyonparta.',
  ]);
  assert.equal(said('Today it is cold.').length, 2);
  assert.deepEqual(said('Let us go.'), [
    'um ye rasa on we salsa.', 'um we salsa.',
  ]);
  assert.equal(said('Please let us go.').length, 2);
  assert.equal(said('The man should not read his book.').length, 2);
  assert.deepEqual(said('I drink too much water and sleep.'), [
    'ar we maponnami fasko ax pakwo narsa.',
    'ar we maponnami fasko narsa. ar we pakwa.',
  ]);
  assert.equal(said('Tom sees his brother.').length, 2);
  assert.deepEqual(
    said('I don’t know if it is raining.'),
    ['ak or mafa.', 'ak er mafa.', 'ak ir mafa.', 'ak ur mafa.'],
  );
  assert.equal(said('I saw the bird that sleeps in the house.').length, 2);
});

test('a hidden choice stays open until it is made', () => {
  const open = translate('Every child reads a book.').readings[0];
  assert.deepEqual(open.choices, [{ word: 'karya', pick: '' }]);
  assert.ok(check(open.nulsa).problems.length);
  ['ol', 'il'].forEach((pick) => {
    const [nulsa] = said('Every child reads a book.', { picks: [pick] });
    assert.equal(nulsa, `ar al parne ${pick} karyo karyonparta.`);
    assert.ok(isSound(nulsa));
  });
});

test('the source and the past can be said', () => {
  assert.deepEqual(
    said('The child fell.', { source: 'o', before: true }),
    ['or parno malki pafa.'],
  );
});

test('the word list uses published words only', () => {
  const roots = new Set(table('roots').map((r) => r.root));
  const compounds = new Set(table('compounds').map((c) => c.word));
  ENGLISH.forEach(({ english, nulsa, kind }) => {
    nulsa.split(' ').filter((w) => w.length > 2).forEach((word) => {
      const plain = `${word.slice(0, -1)}a`;
      const isListed = roots.has(plain) || compounds.has(plain);
      assert.ok(isListed, `${english}: ${word} is not in the lexicon`);
      assert.ok(rootsOf(plain).length);
    });
    assert.ok(
      ['noun', 'mass', 'quality', 'verb', 'manner', 'setting', 'place']
        .includes(kind),
      english,
    );
  });
  PHRASES.forEach(({ english, nulsa }) => {
    assert.ok(isSound(nulsa), `${english}: ${nulsa}`);
    assert.deepEqual(said(english), [nulsa]);
  });
});

/** The same "random" numbers every time. */
function dice(seed) {
  let state = seed;

  return (list) => {
    state = (state * 48271) % 2147483647;

    return list[state % list.length];
  };
}

function* sentences(count) {
  const pick = dice(20261230);
  const of = (kind, test_ = () => true) => ENGLISH.filter(
    (w) => w.kind === kind && test_(w),
  ).map((w) => w.english);
  const nouns = of('noun');
  const states = of('quality');
  const [doing, seeing, giving] = ['e', 'eo', 'eou'].map(
    (frame) => of('verb', (w) => w.frame.split('+')[0] === frame),
  );
  const places = of('place');
  const noun = () => `${pick(['the', 'a', 'my', 'your', 'every', 'this', 'no',
    'the big', 'a small', 'their', 'some', 'only the', 'only my',
    'only this'])} ${pick(nouns)}`;
  const thing = () => pick([noun(), noun(), 'me', 'you', 'him', 'them']);
  const who = () => pick([noun(), noun(), 'I', 'you', 'she', 'they', 'Tom']);
  const deed = () => pick([
    () => pick(doing), () => `${pick(seeing)} ${thing()}`,
    () => `${pick(giving)} ${noun()} to ${thing()}`,
    () => `want to ${pick(doing)}`,
  ])();
  const clause = () => pick([
    () => `${who()} will ${pick(['', 'not '])}${deed()}`,
    () => `${who()} can ${pick(['', 'not '])}${deed()}`,
    () => `${who()} did not ${deed()}`,
    () => `${who()} should ${pick(['', 'not '])}${deed()}`,
    () => `${who()} will let ${thing()} ${pick(doing)}`,
    () => `${noun()} is ${pick(['too ', ''])}${pick(states)}`,
    () => `${who()} will ${pick(seeing)} ${pick(['too many', 'enough'])} birds`,
    () => `I will ${deed()} ${pick(places)} ${noun()}`,
    () => `you are ${pick(['', 'not ', 'still '])}${pick(states)}`,
    () => `there is ${noun()} ${pick(places)} ${noun()}`,
  ])();
  for (let i = 0; i < count; i += 1) {
    yield pick([
      clause, clause,
      () => `${clause()} because ${clause()}`,
      () => `if ${clause()}, ${clause()}`,
      () => `I think that ${clause()}`,
      () => `please ${deed()}`,
      () => `do not ${deed()}`,
      () => `did ${who()} ${deed()}?`,
      () => `I see ${noun()} that ${deed()}`,
      () => `${who()} will ${deed()} every day`,
      () => `${noun()} that ${who()} will ${pick(seeing)} is ${pick(states)}`,
    ])();
  }
}

test('whatever it says is sound and can be read back', () => {
  let translated = 0;
  let readBack = 0;
  const lost = [];
  for (const text of sentences(4000)) {
    const english = text[0].toUpperCase() + text.slice(1);
    const { readings = [] } = translate(
      english,
      { picks: Array(9).fill('il') },
    );
    if (readings.length) translated += 1;
    readings.forEach(({ nulsa }) => {
      assert.ok(isSound(nulsa), `${english} -> ${nulsa}`);
      const lines = readAloud(nulsa);
      assert.ok(lines.length, `no reading: ${english} -> ${nulsa}`);
      assert.doesNotMatch(lines.join(' '), /undefined|NaN|\s{2}|“”/, english);
      // Whoever "he" was, it has to stay that person.
      const isOther = /\b(him|them|she|they)\b/i.test(english);
      const isAnyone = isOther || /\btheir\b/i.test(english);
      const hasLast = lines.join(' ').includes('the one last named')
        || lines.join(' ').includes('The one last named');
      if (hasLast) assert.ok(isAnyone, `${english} -> ${lines}`);
      if (/^\S+ (will|can) .*\b(him|them)\b/.test(english)
        && !/that|because|if/.test(english)) {
        assert.ok(hasLast, `${english} -> ${lines}`);
      }
      // The reading is English too. When the page can translate it, one of
      // the results has to read the same.
      const reading = lines.join(' ');
      const back = said(reading, { picks: Array(9).fill('il') });
      // "The bird" points back at an earlier bird, which Nulsa can't do.
      if (back && !/\bthe\b|’s/.test(reading)) {
        readBack += 1;
        const isSame = back.some((b) => (
          readAloud(b).join(' ').replaceAll(',', '')
            === reading.replaceAll(',', '')
        ));
        if (!isSame) lost.push(`${reading} -> ${readAloud(back[0])}`);
      }
    });
  }
  console.log(
    `${translated} of 4000 translated. Of ${readBack} readings it could `
    + `translate again, ${readBack - lost.length} read the same`,
  );
  assert.ok(translated > 2000 && readBack > 1000);
  assert.deepEqual(lost.slice(0, 20), []);
});

// Translates a small part of English into Nulsa. It returns every reading it
// finds. A word or a structure it lacks is an error, and so is a sentence
// that would come out as something else.
import { forms } from './englishForms.mjs';
import { English, tokens, unknownWords } from './englishParser.mjs';
import { owners, refusal, SHIFTED, Writer } from './nulsaWriter.mjs';

// Known words that mean something else together.
const IDIOMS = [
  'my word', 'your word', 'his word', 'her word', 'make yourself',
  'piece of cake', 'take place', 'take part', 'make love', 'see you later',
  'see you soon', 'need a hand', 'give me a hand', 'lend me a hand',
  'take medicine', 'take a picture', 'take a photo',
  'take a photograph', 'take time', 'make money', 'make a bed', 'make the bed',
  'make your bed', 'make my bed', 'lose a game', 'lose the game',
  'lost the game',
  'see you tomorrow',
  'lose heart', 'break my heart', 'by heart', 'hold on', 'go on', 'come on',
  'take care', 'have a good', 'take it easy', 'on earth',
  'make sense', 'keep in mind', 'under the weather', 'on fire',
];

const tidy = (text) => tokens(text).join(' ').toLowerCase();

export function splitSentences(text) {
  return (text.match(/[^.?!]+[.?!]*/g) ?? []).map((s) => s.trim())
    .filter((s) => /[A-Za-z0-9]/.test(s));
}

const REFUSED_JOIN = 'I can’t join these with “and” or “but” without losing '
  + 'part of the first one. Write two sentences.';

const TWO_WAYS = 'The part after “and” can be a thing or something you do. '
  + 'Write two sentences.';

/** Is there anything here that a second verb would have to share? */
function isPlain(clause, isShared) {
  const { subject, tail = [] } = clause;
  const isWhole = !['on', 'front', 'back', 'unknown'].some((k) => clause[k])
    && !tail.some((t) => t.isFirst);
  if (!isShared) return isWhole;

  return isWhole && !clause.helpers?.length && !clause.with
    && !['no', 'force', 'future', 'helper', 'never', 'setting'].some(
      (k) => clause[k],
    ) && ![subject, ...(subject?.items ?? [])].some((noun) => (
    ['al', 'no', 'any', 'el'].includes(noun?.which) || noun?.count
      || noun?.only
  ));
}

/** Writes every reading of some clauses, or says why there is none. */
function write(clauses, options) {
  const refused = clauses.map(refusal);
  // Without this, "only Tom eats every day" would eat the days.
  if (refused.includes(SHIFTED)) return { refused: SHIFTED };
  const versions = clauses.filter((_, i) => !refused[i]).flatMap(
    (clause) => owners(clause).flatMap((isOthers) => (
      // "I don't know if" has to say how you tried to find out.
      clause.unknown && (options.source ?? 'a') === 'a'
        ? [...'oeiu'].map((source) => ({ clause, isOthers, source }))
        : [{ clause, isOthers }]
    )),
  );
  const readings = new Map();
  versions.forEach(({ clause, ...version }) => {
    const writer = new Writer({ ...options, ...version });
    const nulsa = writer.sentence(clause);
    if (writer.trouble) refused.push(writer.trouble);
    else if (!readings.has(nulsa)) {
      readings.set(nulsa, {
        nulsa,
        clause,
        named: writer.named,
        notes: [...writer.notes],
        unsaid: [...writer.unsaid],
        choices: writer.choices,
        isPast: Boolean(clause.past),
      });
    }
  });

  return readings.size
    ? { readings: [...readings.values()] }
    : { refused: refused.find(Boolean) };
}

/** "The child ate and slept", "I am tired but he sleeps": two sentences. */
function joined(words, joint, index, options) {
  const parse = (part) => new English(
    part.at(-1) === ',' ? part.slice(0, -1) : part,
    index,
  ).sentence(false);
  const only = (found) => (found.readings?.length === 1 ? found.readings[0]
    : undefined);
  const start = words.slice(0, joint);
  const rest = words.slice(joint + 1);
  const isRequest = (clause) => clause.opener === 'um';
  const one = only(write(parse(start), options));
  if (!one) return {};
  const next = { ...options, named: one.named };
  const alone = parse(rest).filter(
    (clause) => isRequest(clause) === isRequest(one.clause),
  );
  if (alone.length) {
    // "Don't eat and drink" forbids both.
    if (!isPlain(one.clause, isRequest(one.clause))) {
      return { refused: REFUSED_JOIN };
    }
    const found = write(alone, next);
    if (!only(found)) return { refused: found.refused ?? REFUSED_JOIN };

    return { pair: [one, only(found)] };
  }
  // "The child ate and slept" says its subject once and means it twice.
  const ends = [...new Set(
    new English(words, index).subject(0).map(([, j]) => j),
  )];
  const { subject } = one.clause;
  const isUs = subject?.type === 'pronoun' && subject.base !== 'h';
  const again = isUs ? subject : {
    type: 'pronoun',
    base: 'h',
    own: true,
    expects: subject?.label ?? subject?.name,
    gender: subject?.gender,
    said: subject?.said,
  };
  const shared = ends
    .flatMap((end) => parse([...words.slice(0, end), ...rest]))
    // Nobody snows, so "I love rain and snow" has one meaning.
    .filter((clause) => !isRequest(clause) && clause.subject
      && clause.frame !== 'W');
  if (!shared.length) return {};
  if (!isPlain(one.clause, true) || subject.type === 'pair') {
    return { refused: REFUSED_JOIN };
  }
  const found = write(shared.map((c) => ({ ...c, subject: again })), next);

  return only(found) ? { pair: [one, only(found)] } : {
    refused: found.refused ?? REFUSED_JOIN,
  };
}

/** Translates one sentence. Gives its readings, or what went wrong. The
 * option "named" is what the sentence before gave back under that name. */
export function translateSentence(sentence, { index, phrases }, options = {}) {
  const words = tokens(sentence.replace(/[.?!]+$/, ''));
  const phrase = phrases.get(tidy(sentence.replace(/[.?!]+$/, '')));
  if (phrase) {
    return {
      readings: [{
        nulsa: phrase.nulsa,
        notes: phrase.note ? [phrase.note] : [],
        unsaid: [],
        choices: [],
      }],
    };
  }
  const idiom = IDIOMS.find((text) => (
    ` ${words.join(' ').toLowerCase()} `.includes(` ${text} `)
  ));
  if (idiom) {
    return {
      refused: `“${idiom}” is often a figure of speech. Say what you mean by `
        + 'it in plain words.',
    };
  }
  const english = new English(words, index);
  const missing = unknownWords(english);
  if (missing.length) return { missing: [...new Set(missing)] };
  const isQuestion = /\?\s*$/.test(sentence);
  const clauses = english.sentence(isQuestion);
  const joint = words.findIndex((w, i) => (
    ['and', 'but'].includes(w.toLowerCase()) && i > 1
  ));
  const { pair, refused } = joint > 0 && !isQuestion
    ? joined(words, joint, index, options) : {};
  // In "I drink water and sleep", sleep may be a thing or a deed.
  if (clauses.length && refused) return { refused: TWO_WAYS };
  const whole = clauses.length ? write(clauses, options) : {};
  if (clauses.length && !pair) return whole;
  if (refused) return { refused };
  // Is "only" all that stands in the way?
  const rest = words.filter((w) => w.toLowerCase() !== 'only');
  if (!pair && rest.length < words.length
    && new English(rest, index).sentence(isQuestion).length) {
    return {
      refused: 'I only know “only” right before a person or thing, as in '
        + '“only the child” or “I saw only the bird”. Before a number it '
        + 'means “no more than”, and Nulsa can’t say that yet.',
    };
  }
  if (!pair) {
    const stuck = words.slice(english.reached).join(' ') || words.at(-1);

    return { stuck: stuck.replace(/\bletus\b/i, 'let’s') };
  }
  const all = (key) => pair.flatMap((half) => half[key]);

  return {
    readings: [...(whole.readings ?? []), {
      nulsa: pair.map((half) => half.nulsa).join(' '),
      named: pair[1].named,
      notes: [...new Set(all('notes'))],
      unsaid: [...new Set([
        ...all('unsaid'),
        ...(words[joint].toLowerCase() === 'but' ? ['“but”'] : []),
      ])],
      choices: all('choices'),
      isPast: pair.some((half) => half.isPast),
    }],
  };
}

/** The words and phrases, ready to look up. */
export function dictionary(rows, phrases) {
  return {
    index: forms(rows),
    phrases: new Map(phrases.map((p) => [tidy(p.english), p])),
  };
}

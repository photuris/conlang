// Decides when a card comes back. The log of answers is the only record, so a
// better method can replace this one and replay the same log.
const MINUTE = 60_000;
const LONGEST = 365;
export const NEW_A_DAY = 10;

/** Midnight at the start of a day, on the reader's own clock. */
export function day(now, later = 0) {
  const date = new Date(now);
  date.setHours(0, 0, 0, 0);
  date.setDate(date.getDate() + later);

  return date.getTime();
}

/** Work out each card's wait in days from entries of [id, time, 1 or 0]. */
export function replay(log) {
  const cards = new Map();
  log.forEach(([id, at, got]) => {
    const { wait = 0, first = at, due = 0 } = cards.get(id) ?? {};
    const longer = at < due ? wait : wait * 2;
    const next = got ? Math.min(Math.max(1, longer), LONGEST) : 0;
    cards.set(id, {
      first, wait: next, due: got ? day(at, next) : at + MINUTE,
    });
  });

  return cards;
}

/** Split a deck into what is due, what was just missed and what is new. */
export function plan(deck, cards, now, extra = 0) {
  const seen = deck.filter((card) => cards.has(card.id));
  const dueAt = (card) => cards.get(card.id).due;
  const today = [...cards.values()].filter((c) => c.first >= day(now)).length;
  const untried = deck.filter((card) => !cards.has(card.id)
    && (!card.after || cards.get(card.after)?.wait > 1));

  return {
    due: seen.filter((card) => dueAt(card) <= now)
      .sort((a, b) => dueAt(a) - dueAt(b)),
    missed: seen.filter((card) => dueAt(card) > now
      && cards.get(card.id).wait === 0),
    fresh: untried.slice(0, Math.max(0, NEW_A_DAY + extra - today)),
    untried: untried.length,
    next: Math.min(...seen.map(dueAt).filter((due) => due > now)),
  };
}

export function merge(...logs) {
  const entries = new Map(logs.flat().map((e) => [`${e[1]} ${e[0]}`, e]));

  return [...entries.values()].sort((a, b) => a[1] - b[1]);
}

const isEntry = (entry) => Array.isArray(entry) && entry.length === 3
  && typeof entry[0] === 'string' && Number.isSafeInteger(entry[1])
  && entry[1] > 0 && entry[1] < 4e12 && [0, 1].includes(entry[2]);

export const write = (log) => JSON.stringify({ nulsa: 'practice', log });

export function read(text) {
  const { nulsa, log } = JSON.parse(text) ?? {};
  if (nulsa !== 'practice' || !Array.isArray(log) || !log.every(isEntry)) {
    throw new Error('not a copy of Nulsa practice');
  }

  return log;
}

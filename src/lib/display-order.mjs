// The order in which ScenarioQuiz shows an item's candidates. The quiz JSON stores the correct
// answer first; this shuffles each item's candidates with a seed taken from the item's id, so the
// order is the same on the server and in the browser (no hydration mismatch) and gives nothing
// away. Tests: node --test src/lib/display-order.test.mjs

/**
 * A 32-bit FNV-1a hash of a string: the seed for one item's order.
 *
 * @param {string} text - the item id
 * @returns {number} an unsigned 32-bit integer
 * @example
 *   hash('')  // 2166136261
 */
export function hash(text) {
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h;
}

/**
 * The candidates in a stable shuffled order: Fisher-Yates driven by mulberry32(hash(id)).
 *
 * @template T
 * @param {string} id - the item id, which seeds the order
 * @param {T[]} candidates - the candidates, correct answer first
 * @returns {T[]} a new array, a permutation of *candidates*
 * @example
 *   displayOrder('dedup-key', ['a', 'b', 'c']).length  // 3
 */
export function displayOrder(id, candidates) {
  let state = hash(id);
  const next = () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const out = [...candidates];
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(next() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

// Tests for display-order. Run: node --test src/lib/display-order.test.mjs
import assert from 'node:assert/strict';
import { readdirSync, readFileSync } from 'node:fs';
import { test } from 'node:test';
import { displayOrder, hash } from './display-order.mjs';

test('the order is a permutation and the same on every call', () => {
  const items = ['a', 'b', 'c', 'd', 'e'];
  const first = displayOrder('item-1', items);
  assert.deepEqual([...first].sort(), [...items].sort());
  assert.deepEqual(displayOrder('item-1', items), first);
  assert.deepEqual(items, ['a', 'b', 'c', 'd', 'e'], 'the input is not mutated');
  assert.equal(hash('a'), 0xe40c292c);
});

test('over many ids, each candidate lands in each position about equally often', () => {
  const n = 4;
  const trials = 8000;
  const counts = Array.from({ length: n }, () => new Array(n).fill(0));
  for (let k = 0; k < trials; k++) {
    displayOrder(`id-${k}`, [0, 1, 2, 3]).forEach((c, pos) => counts[c][pos]++);
  }
  for (const row of counts) {
    for (const c of row) assert.ok(Math.abs(c / trials - 1 / n) < 0.03, `${c} of ${trials}`);
  }
});

test('in the committed quizzes the correct answer is not shown first by habit', () => {
  const dir = new URL('../data/', import.meta.url);
  const positions = [];
  for (const name of readdirSync(dir).filter((f) => f.endsWith('.json'))) {
    const data = JSON.parse(readFileSync(new URL(name, dir), 'utf8'));
    for (const item of data.items ?? []) {
      if (!Array.isArray(item.candidates) || item.correct === undefined) continue;
      assert.equal(item.candidates[0], item.correct, `${name} ${item.id}: correct answer first`);
      positions.push(displayOrder(item.id, item.candidates).indexOf(item.correct));
    }
  }
  assert.ok(positions.length >= 90, `found ${positions.length} quiz items`);
  const first = positions.filter((p) => p === 0).length / positions.length;
  assert.ok(first < 0.4, `correct answer shown first in ${(first * 100).toFixed(0)}% of items`);
});

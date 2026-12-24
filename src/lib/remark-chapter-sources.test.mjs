// Tests for remark-chapter-sources. Run: node --test src/lib/remark-chapter-sources.test.mjs
import assert from 'node:assert/strict';
import { test } from 'node:test';
import remarkChapterSources, { checkRow, sourcesNode } from './remark-chapter-sources.mjs';

const CHAPTER = '/repo/src/content/evaluation/01-x.mdx';
const run = (path, frontmatter) => {
  const tree = { type: 'root', children: [{ type: 'paragraph', children: [] }] };
  remarkChapterSources()(tree, { path, data: { astro: { frontmatter } } });
  return tree;
};

test('appends one aside listing every source, with its tier word', () => {
  const tree = run(CHAPTER, {
    sources: [
      { tier: 'T1', url: 'https://a.org/p', label: 'A — paper' },
      { tier: 'T2', url: 'https://b.org/r', label: 'B — report' },
    ],
  });
  assert.equal(tree.children.length, 2);
  const aside = tree.children[1];
  assert.equal(aside.name, 'aside');
  const items = aside.children[1].children;
  assert.equal(items.length, 2);
  const para = items[0].children[0].children;
  assert.equal(para[0].url, 'https://a.org/p');
  assert.equal(para[0].children[0].value, 'A — paper');
  assert.equal(para[1].value, ' (primary)');
  assert.equal(items[1].children[0].children[1].value, ' (secondary)');
});

test('leaves the tree alone outside src/content, and for an absent or empty list', () => {
  assert.equal(run('/repo/src/pages/index.mdx', { sources: [{ url: 'https://a.org', label: 'A' }] }).children.length, 1);
  assert.equal(run(CHAPTER, {}).children.length, 1);
  assert.equal(run(CHAPTER, { sources: [] }).children.length, 1);
});

test('fails the build on a malformed row, naming the file and the row', () => {
  assert.throws(() => run(CHAPTER, { sources: [{ url: 'http://a.org', label: 'A' }] }), /01-x\.mdx: sources\[0\] needs an https url/);
  assert.throws(() => run(CHAPTER, { sources: [{ url: 'https://a.org', label: ' ' }] }), /sources\[0\] needs a non-empty label/);
  assert.throws(() => run(CHAPTER, { sources: [{ url: 'https://a.org', label: 'A', tier: 'T9' }] }), /unknown tier "T9"/);
  for (const url of ['https://', 'http://a.org', 'https//a.org', 'not a url']) {
    assert.throws(() => run(CHAPTER, { sources: [{ url, label: 'A' }] }), /https url with a host/, url);
  }
  assert.throws(
    () => run(CHAPTER, { sources: [{ url: 'https://a.org', label: 'A', tier: ['T1'] }] }),
    /unknown tier/,
    'an array whose string form is a tier is not a tier',
  );
  for (const tier of ['constructor', 'toString', '__proto__']) {
    assert.throws(
      () => run(CHAPTER, { sources: [{ url: 'https://a.org', label: 'A', tier }] }),
      /unknown tier/,
      `tier ${tier} is a property of every object, not a tier`,
    );
  }
  assert.throws(() => run(CHAPTER, { sources: 'https://a.org' }), /sources must be a list/);
  assert.throws(() => checkRow(null, 3, 'f.mdx'), /f\.mdx: sources\[3\] must be an object/);
});

test('the label and items carry no first-line indent', () => {
  const node = sourcesNode([{ url: 'https://a.org', label: 'A' }]);
  const style = (n) => n.attributes.find((x) => x.name === 'style').value;
  assert.match(style(node.children[0]), /text-indent: 0/);
  assert.match(style(node.children[1].children[0].children[0]), /text-indent: 0/);
  assert.match(style(node), /border-top/);
});

test('a row without a tier prints no tier word', () => {
  const node = sourcesNode([{ url: 'https://a.org', label: 'A' }]);
  assert.equal(node.children[1].children[0].children[0].children.length, 1);
});

test('a relative chapter path is still a chapter, and a .md chapter with sources fails', () => {
  const rows = { sources: [{ url: 'https://a.org/p', label: 'A' }] };
  assert.equal(run('src/content/evaluation/01-x.mdx', rows).children.length, 2);
  assert.throws(() => run('/repo/src/content/evaluation/01-x.md', rows), /only in \.mdx chapters/);
  assert.equal(run('/repo/src/content/evaluation/01-x.md', { sources: [] }).children.length, 1);
  assert.equal(run('/repo/not-src/content/x.mdx', rows).children.length, 1);
});

// Compile chapter MDX files without building the site: catches MDX and JSX syntax errors
// (unclosed tags, stray braces, bad expressions) in seconds and touches no build output.
// Uses the same remark-math / remark-gfm plugins the site does, so KaTeX braces parse.
//
// Usage: node scripts/research/check_mdx.mjs <file.mdx>...   (exit 1 if any file fails)
// Example: node scripts/research/check_mdx.mjs src/content/evaluation/*.mdx
import { readFile } from 'node:fs/promises';
import { compile } from '@mdx-js/mdx';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';

const files = process.argv.slice(2);
if (files.length === 0) {
  console.error('usage: node scripts/research/check_mdx.mjs <file.mdx>...');
  process.exit(2);
}
let failed = 0;
for (const file of files) {
  let text;
  try {
    text = await readFile(file, 'utf8');
  } catch (err) {
    failed += 1;
    console.error(`${file}: cannot read (${err.code ?? err.message})`);
    continue;
  }
  // Drop the YAML frontmatter; Astro parses it separately (the build checks the schema).
  // LF or CRLF, an optional BOM, and trailing spaces on a fence are all front matter.
  const fence = /^\uFEFF?---[ \t]*\r?\n[\s\S]*?\r?\n---[ \t]*(\r?\n|$)/;
  if (/^\uFEFF?---/.test(text) && !fence.test(text)) {
    failed += 1;
    console.error(`${file}:1:1: starts with --- but no front matter closes`);
    continue;
  }
  const body = text.replace(fence, (m) => '\n'.repeat(m.split('\n').length - 1));
  try {
    await compile(body, { remarkPlugins: [remarkGfm, remarkMath] });
  } catch (err) {
    failed += 1;
    const where = err.line ? `${file}:${err.line}:${err.column ?? 0}` : file;
    console.error(`${where}: ${err.reason ?? err.message}`);
  }
}
console.log(`check-mdx: ${files.length - failed}/${files.length} compiled`);
process.exit(failed ? 1 : 0);

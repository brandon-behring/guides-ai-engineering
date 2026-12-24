/**
 * remark-chapter-sources — closes every chapter with the list of sources its frontmatter cites.
 *
 * Each chapter's `sources:` rows ({ tier, url, label }) name the evidence-ledger entries the
 * chapter relies on (CLAUDE.md rule 1). The scaffold's chapter layout does not render them, so
 * without this plugin no reader could see what a chapter's claims rest on. The plugin appends an
 * `<aside class="chapter-sources">` holding a bold "Sources" line and one linked item per row. It
 * is not a heading, so it adds no entry to the table of contents. The site has no stylesheet of its
 * own (the scaffold's `extraStyles` loads only the scaffold's sheets), so the aside carries inline
 * styles built from the scaffold's design tokens: a rule above, small type, and no first-line
 * indent on the label.
 *
 * It acts only on files under `src/content/`, and only when `sources:` is a non-empty list. A row
 * without an https `url` or a non-empty `label` fails the build, naming the file and the row.
 *
 * Example (astro.config.mjs):
 *
 *   import remarkChapterSources from './src/lib/remark-chapter-sources.mjs';
 *   markdown: { remarkPlugins: [remarkChapterSources] }
 */

/** The tiers CLAUDE.md defines, and the words the list prints for each. */
export const TIER_WORDS = {
  T1: 'primary',
  T2: 'secondary',
  T3: 'practitioner',
  T4: 'conjecture',
};

/** Inline styles, from the scaffold's design tokens (see the header). */
export const STYLES = {
  aside:
    'margin: var(--space-6) 0 var(--space-4); padding-top: var(--space-3); ' +
    'border-top: 1px solid var(--color-border); font-size: var(--text-sm);',
  label: 'text-indent: 0; margin: 0 0 var(--space-2) 0;',
  item: 'text-indent: 0; margin: 0;',
};

/**
 * Whether *text* parses as an https URL with a host.
 *
 * @param {string} text - the candidate URL
 * @returns {boolean}
 * @example
 *   isHttpsUrl('https://a.org/x')  // true
 *   isHttpsUrl('https://')         // false
 */
export function isHttpsUrl(text) {
  try {
    const parsed = new URL(text);
    return parsed.protocol === 'https:' && parsed.hostname.length > 0;
  } catch {
    return false;
  }
}

/**
 * Check one `sources:` row and return it.
 *
 * @param {unknown} row - one entry of the frontmatter list
 * @param {number} index - its position, for the error message
 * @param {string} where - the file path, for the error message
 * @returns {{ tier?: string, url: string, label: string }}
 * @example
 *   checkRow({ tier: 'T1', url: 'https://a.org/x', label: 'A — x' }, 0, 'ch.mdx')
 */
export function checkRow(row, index, where) {
  const shown = JSON.stringify(row);
  if (row === null || typeof row !== 'object') {
    throw new Error(`${where}: sources[${index}] must be an object, got ${shown}`);
  }
  const { tier, url, label } = /** @type {Record<string, unknown>} */ (row);
  if (typeof url !== 'string' || !isHttpsUrl(url)) {
    throw new Error(`${where}: sources[${index}] needs an https url with a host, got ${shown}`);
  }
  if (typeof label !== 'string' || label.trim() === '') {
    throw new Error(`${where}: sources[${index}] needs a non-empty label, got ${shown}`);
  }
  if (tier !== undefined && (typeof tier !== 'string' || !Object.hasOwn(TIER_WORDS, tier))) {
    throw new Error(`${where}: sources[${index}] has unknown tier ${JSON.stringify(tier)}`);
  }
  return { tier: tier === undefined ? undefined : String(tier), url, label };
}

/**
 * Build the mdast node for a list of checked rows.
 *
 * @param {{ tier?: string, url: string, label: string }[]} rows
 * @returns {object} an `mdxJsxFlowElement` (`<aside class="chapter-sources">`)
 * @example
 *   sourcesNode([{ tier: 'T1', url: 'https://a.org/x', label: 'A — x' }]).name  // 'aside'
 */
export function sourcesNode(rows) {
  const item = (row) => ({
    type: 'listItem',
    spread: false,
    children: [
      {
        type: 'mdxJsxFlowElement',
        name: 'p',
        attributes: [{ type: 'mdxJsxAttribute', name: 'style', value: STYLES.item }],
        children: [
          { type: 'link', url: row.url, children: [{ type: 'text', value: row.label }] },
          ...(row.tier ? [{ type: 'text', value: ` (${TIER_WORDS[row.tier]})` }] : []),
        ],
      },
    ],
  });
  return {
    type: 'mdxJsxFlowElement',
    name: 'aside',
    attributes: [
      { type: 'mdxJsxAttribute', name: 'className', value: 'chapter-sources' },
      // Source labels are not chapter text: keep them out of the search index.
      { type: 'mdxJsxAttribute', name: 'data-pagefind-ignore', value: 'all' },
      { type: 'mdxJsxAttribute', name: 'aria-label', value: 'Sources' },
      { type: 'mdxJsxAttribute', name: 'style', value: STYLES.aside },
    ],
    children: [
      {
        type: 'mdxJsxFlowElement',
        name: 'p',
        attributes: [{ type: 'mdxJsxAttribute', name: 'style', value: STYLES.label }],
        children: [{ type: 'strong', children: [{ type: 'text', value: 'Sources' }] }],
      },
      { type: 'list', ordered: false, spread: false, children: rows.map(item) },
    ],
  };
}

/**
 * The remark plugin.
 *
 * @returns {(tree: { children: object[] }, file: { path?: string, data?: any }) => void}
 * @example
 *   const tree = { type: 'root', children: [] };
 *   remarkChapterSources()(tree, { path: '/r/src/content/g/01-x.mdx',
 *     data: { astro: { frontmatter: { sources: [{ url: 'https://a.org', label: 'A' }] } } } });
 *   tree.children.length  // 1
 */
export default function remarkChapterSources() {
  return (tree, file) => {
    const where = String(file.path ?? '');
    if (!/(^|\/)src\/content\//.test(where.replaceAll('\\', '/'))) return;
    const frontmatter = file.data?.astro?.frontmatter;
    if (frontmatter === undefined) {
      throw new Error(`${where}: no frontmatter reached remark-chapter-sources (file.data.astro)`);
    }
    const sources = frontmatter.sources;
    if (sources === undefined || sources === null) return;
    if (!Array.isArray(sources)) {
      throw new Error(`${where}: frontmatter sources must be a list, got ${JSON.stringify(sources)}`);
    }
    if (sources.length === 0) return;
    if (!where.endsWith('.mdx')) {
      throw new Error(`${where}: chapter sources render only in .mdx chapters; rename it to .mdx`);
    }
    const rows = sources.map((row, i) => checkRow(row, i, where));
    tree.children.push(sourcesNode(rows));
  };
}

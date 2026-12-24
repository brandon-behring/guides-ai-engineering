// @ts-check
/**
 * astro.config.mjs — guides-ai-engineering.
 *
 * The AI-native dimensions of AI engineering, as a multi-guide repo (guides as
 * content collections). Deploys to guides.brandon-behring.dev/ai-engineering/
 * via subroute proxy from the hub repo. `base: '/ai-engineering/'` aligns
 * Astro's link generation with the deployed URL prefix.
 *
 * Uses the `styles: [researchPortfolioStyle, guidesFamilyStyle]` composition.
 * researchPortfolioStyle supplies the preset, which v5 requires explicitly.
 * guidesFamilyStyle is inline-duplicated below (canonical source:
 * ~/Claude/guides/shared/styles/guides-family.ts). v5 removed the inert
 * `deploy` option; deployment is configured in wrangler.toml.
 */
import {
  defineBookConfig,
  researchPortfolioStyle,
  defineStyle,
} from '@brandon_m_behring/book-scaffold-astro';
import remarkChapterSources from './src/lib/remark-chapter-sources.mjs';

const guidesFamilyStyle = defineStyle({
  name: 'guides-family',
  site: 'https://guides.brandon-behring.dev',
  routes: { frontmatter: { enabled: true, prefix: '' } },
});

export default await defineBookConfig({
  styles: [researchPortfolioStyle, guidesFamilyStyle],
  base: '/ai-engineering/',
  // The custom two-guide landing (src/pages/index.astro) replaces the
  // scaffold's auto-injected `/`; suppress the injection so the routes
  // don't collide (scaffold #129 escape hatch).
  routes: { landing: false },
  // Tables (remark-gfm): @astrojs/mdx 5 adds remark-gfm only when `markdown.gfm` is truthy, and
  // Astro 6.4 leaves it unset, so without this line every Markdown table renders as text. Astro
  // marks the option deprecated; remove it once the scaffold enables GFM itself.
  // remarkChapterSources closes each chapter with the sources its frontmatter cites; the
  // scaffold's chapter layout does not render them (src/lib/remark-chapter-sources.mjs).
  markdown: { gfm: true, remarkPlugins: [remarkChapterSources] },
});

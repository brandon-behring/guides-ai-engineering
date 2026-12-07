/**
 * src/content.config.ts — guides-ai-engineering content collections.
 *
 * book-scaffold-astro v5 corpus mode (Recipe 21): `defineBookSchemas({ corpus })` builds the
 * `chapters` collection over src/content/<guide>/ for exactly the guides in src/book-corpus.ts,
 * with ids `<guide>/<slug>` and URLs /chapters/<guide>/<slug>/. Folders that are not registered
 * guides (frontmatter/) are never chapters. Slugs need only be unique within a guide.
 *
 * The scaffold's research-portfolio chapter schema is extended here with the v0.2
 * pedagogical-metadata fields (mode/target/ordering/los/load_targets/paradigms/...), carried
 * over from the guides-experimentation pilot. `defineCollection` returns its config object, so
 * the corpus collection is reused as is and only its schema is replaced.
 */
import { defineCollection, z } from 'astro:content';
import { researchPortfolioChapterSchema } from '@brandon_m_behring/book-scaffold-astro';
import {
  defineBookSchemas,
  frontmatterCollection,
} from '@brandon_m_behring/book-scaffold-astro/schemas';
import { corpus } from './book-corpus';

/** v0.2 chapter-metadata extensions (per guides design doc; see hub). */
const v02ChapterExtensions = z.object({
  mode: z.enum(['tutorial', 'how-to', 'reference', 'explanation']).optional(),
  target: z.enum(['retention', 'transfer', 'both']).optional(),
  ordering: z
    .enum(['concept-first', 'problem-first', 'construction-first'])
    .optional(),
  research_debt_addressed: z.string().optional(),
  commitment: z.enum(['long-lived', 'frozen', 'career-stage']).optional(),
  paradigms: z
    .array(z.enum(['default', 'udl', 'srl', 'andragogy']))
    .optional()
    .default(['default']),
  task_classes: z.array(z.string()).optional(),
  companion_modules: z.array(z.string()).optional(),
  los: z
    .array(
      z.object({
        id: z.string(),
        bloom: z.enum([
          'define',
          'explain',
          'calculate',
          'compare',
          'analyze',
          'design',
        ]),
        statement: z.string(),
        anchor: z.string(),
        threshold: z.boolean().optional().default(false),
      })
    )
    .optional(),
  load_targets: z
    .object({
      intrinsic: z.enum(['low', 'medium', 'high']).optional(),
      extraneous: z.enum(['low', 'medium', 'high']).optional(),
      germane: z.enum(['low', 'medium', 'high']).optional(),
    })
    .optional(),
});

const scaffold = defineBookSchemas({ corpus }).collections;

const chapters = defineCollection({
  ...scaffold.chapters,
  schema: researchPortfolioChapterSchema.merge(v02ChapterExtensions),
});

const frontmatter = frontmatterCollection(
  z.object({
    slug: z.string(),
    title: z.string(),
    order: z.number(),
    description: z.string().optional(),
  })
);

export const collections = { ...scaffold, chapters, frontmatter };

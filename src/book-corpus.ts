/**
 * src/book-corpus.ts — the one manifest of the guides in this application.
 *
 * book-scaffold-astro v5 corpus mode (Recipe 21). The same object is passed to
 * `defineBookConfig({ corpus })` (astro.config.mjs) and to
 * `defineBookSchemas({ corpus })` (src/content.config.ts); never rebuild it in
 * either place. Order is display and navigation order, and it matches each
 * chapter's `part` number (1-4 now; 5-7 arrive with the rebuild's new guides).
 *
 * A book id is its folder under src/content/ and the second segment of every
 * chapter URL: /ai-engineering/chapters/<id>/<slug>/. Changing an id changes
 * published URLs.
 */
import { defineBookCorpus } from '@brandon_m_behring/book-scaffold-astro';

export const corpus = defineBookCorpus({
  preset: 'research-portfolio',
  books: [
    {
      id: 'evaluation',
      title: 'Evaluation & Benchmarking',
      description:
        'Deciding what “good” means for a real system, measuring it honestly, and knowing how the measurement itself can lie.',
    },
    {
      id: 'llm-app-engineering',
      title: 'LLM Application Engineering',
      description:
        'Building reliable systems on top of models: prompting as a discipline, retrieval and RAG, agents and tool use, and the cost and latency trade-offs that decide a design.',
    },
    {
      id: 'production-ai-systems',
      title: 'Production AI Systems',
      description:
        'Operating AI systems after the demo works: safe deployment, latency and cost at scale, observability, evaluation in production, and the bad day.',
    },
    {
      id: 'working-with-ai',
      title: 'Working with AI',
      description:
        'Engineering with an AI assistant the way interviews now judge it: governing, verifying and explaining code you didn’t type.',
    },
  ],
});

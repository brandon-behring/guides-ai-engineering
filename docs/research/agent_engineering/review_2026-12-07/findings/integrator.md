# Wave 3 review findings: integrator

Counts: **must-fix 0 · should-fix 0 · nit 2**

## nit

- [nit] Frontmatter `sources:` labels: the same URL has different labels in different chapters, or a label
  that differs from the page title.
  - `code.claude.com/docs/en/agent-sdk/agent-loop.md`:
    - Ch 1:12 reads "Anthropic — Claude Agent SDK docs, How the agent loop works";
    - Ch 2:13 and Ch 3:23 read "Anthropic — Agent SDK: How the agent loop works".
  - `modelcontextprotocol.io/specification/2026-07-28/changelog`:
    - Ch 2:26 reads "2026-07-28 changelog";
    - Ch 4:29 and Ch 5:15 read "Key changes in revision 2026-07-28". The page title is "Key Changes".
  - `developers.openai.com/blog/run-long-horizon-tasks-with-codex.md`:
    - Ch 0:24 reads "OpenAI Developers — … (undated, accessed 2026-12-07)";
    - Ch 3:31 reads "OpenAI developer blog — … (accessed 2026-12-07)", which drops "undated".
  - `voice-latency-cost.md`: Ch 3:17 reads "Realtime cost optimization". The page title is "Cost
    optimization".
  - `tool-use/overview.md`: Ch 4:18 reads "Tool use overview". The page title is "Tool use with Claude".
  - Fix: use one label per URL across all chapters. Use the page's own title, and keep "undated" wherever the
    page is undated.
  - _Reviewer: facts-1._

- [nit] Industry variation labels — The four base segments are spelled three ways:
  - "Startup / Enterprise or regulated / Big tech platform / Frontier lab" (Ch 0, 1);
  - "Startups / Enterprise and regulated / Big tech / Frontier labs" (Ch 2, 3);
  - "Startup / Enterprise or regulated / Big tech / Frontier lab" (Ch 7, 8, 11, 12);
  - Ch 4 has "Big tech platform teams".
  - **Fix:** one spelling. The chapter-specific segments in Ch 5, 6, 9 and 10 are fine.
  - _Reviewer: pedagogy._

---
name: ai-readiness
description: "Check or fix the content of documentation pages so that AI assistants, Ask AI, RAG pipelines, and other LLM retrieval systems can find, chunk, and quote them correctly. Use when a writer asks if docs are AI-ready or LLM-ready, asks how pages will chunk for retrieval, or wants pages checked or fixed for AI assistants. Runs checks A-1 to A-9 (description, opening paragraph, headings, empty sections, section length, tables, values in images, leading pronouns, and link text). Reports a pass or a fail for each page, with the line that fails."
sources:
  - https://github.com/GitbookIO/docs-skills/blob/23a86ec1fbd6a2b5e0ed6fcc66c362a0f0e63465/skills/ai-readiness/SKILL.md
---

# AI readability check

AI assistants answer questions from chunks of a documentation page, not from the full page. A page is AI-readable when:

- Each chunk has the meaning that it needs without its neighbors.
- The first lines tell what the page is about.
- The facts that an agent needs are plain sentences that it can quote.

This skill checks the content of each page. It does not check site-level items, for example `llms.txt`, Markdown copies of pages, or site navigation. Other tools check those items.

## Checks

Do each check on each page that you get. Report a pass or a fail. For a fail, give the line that fails.

| ID | Check | Why it is important |
|----|-------|---------------------|
| A-1 | The frontmatter has a description of 50 to 160 characters. The description tells what the page covers. | Search results and some retrieval systems use the description as a summary of the page. An empty description fails. A description such as "Mock page for..." fails. |
| A-2 | The first paragraph after the title tells what the page is and who it is for. It has a maximum of two sentences. | Retrieval systems select the first chunk most often. |
| A-3 | Each heading is specific enough to understand without its context. "Overview" or "Details" fails. "Availability profile settings" passes. | Each heading becomes the title of a chunk. |
| A-4 | No heading comes directly after a different heading. | An empty section makes an empty chunk. |
| A-5 | Each section has approximately 40 to 300 words. | A very short section loses its context. A very long section can split in the middle of an idea. Use the range as an approximate target. |
| A-6 | Each table has a header row and no empty cells. A cell with no value says "None". | Agents read tables one row at a time. They drop rows that have gaps. |
| A-7 | Technical values (field names, paths, limits, and defaults) are literal text in prose or in tables, not only in images. | Most retrieval systems cannot read images. |
| A-8 | No paragraph starts with a pronoun, for example "It", "This", or "They". Replace the pronoun with the noun that it refers to. | When a chunk starts with "This", the chunk has no subject. |
| A-9 | Link text names the destination. "See below" or "here" fails. | Agents cannot follow "below". |

## How to report

Make one table for each page. For each check, give the ID, pass or fail, and the line that fails. Then list the fixes in order of impact:

1. A-1 and A-2
2. A-3 and A-8
3. All other checks

If the writer asks you to fix the pages, fix only the items that fail. Do not change text that passes.

Do not change the voice of the page. Do not add marketing language. Do not invent facts for a description. Use only facts from the page body.

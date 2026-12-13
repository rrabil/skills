---
name: ai-readiness
description: "Check or fix documentation pages for AI readability, so AI assistants, Ask AI, RAG pipelines, and other LLM retrieval systems can retrieve, chunk, and quote them accurately. Use when a writer asks whether docs are AI-ready or LLM-ready, how pages will chunk for retrieval, or to audit or fix pages for AI assistants. Also use to write or improve a page title, opening paragraph, or frontmatter description. Runs checks A-1 to A-10 (description, opening paragraph, headings, empty sections, section length, tables, values in images, leading pronouns, link text, title) and reports a pass or fail per page with the offending line."
sources:
  - https://github.com/GitbookIO/docs-skills/blob/23a86ec1fbd6a2b5e0ed6fcc66c362a0f0e63465/skills/ai-readiness/SKILL.md
  - https://github.com/elastic/elastic-docs-skills/blob/5c7d67839a05d372525db6a282e4b9ef27c38383/skills/authoring/docs-page-opening-optimizer/SKILL.md
  - https://github.com/elastic/elastic-docs-skills/blob/5c7d67839a05d372525db6a282e4b9ef27c38383/skills/authoring/docs-frontmatter-description/SKILL.md
---

# AI readability check

AI assistants answer questions from documentation by retrieving chunks of a page, not the whole page. A page is AI-readable when every chunk can stand on its own, the page says what it is about in the first lines, and the facts an agent needs are stated as plain, quotable sentences.

## Page types

This check covers page content only. Site-level items such as `llms.txt`, Markdown copies of pages, and navigation are out of scope.

Identify each page's type first. It sets the pattern for the title (A-10), the description (A-1), and the opening paragraph (A-2).

| Type | Title pattern | Description starts with | Opening paragraph |
|------|---------------|-------------------------|-------------------|
| Tutorial | "Get started with [feature]" | "Step-by-step tutorial for..." | What the feature is, how it works, and what the tutorial covers |
| How-to | "Configure [feature]", "Troubleshoot [problem]" | The action, such as "Add filter controls to dashboards..." | What the feature is, what it does, and why it helps |
| Reference | "[Feature] settings", "[API] reference" | A sentence that works in the word "reference" | What the subject is and what it is for |
| Explanation | "How [feature] works" | What the feature does and its value | The context and the concepts covered |
| Overview | Feature name only | What the feature does and its value | What the feature is, its value, and key capabilities |

## Checks

Run each check against every page you are given. Report a pass or a fail with the line that fails.

| ID | Check | Why it matters |
|----|-------|----------------|
| A-1 | Frontmatter has a description of 50 to 160 characters that states what the page covers. It is one or two complete sentences, unique to the page, and follows the pattern for the page type. It has no label prefix ("Tutorial - ..."), no "you can" or "this page explains", and no version numbers. | Search results and some retrieval systems use the description to summarize the page. "Mock page for..." or an empty description fails. |
| A-2 | The first paragraph after the title answers "what is this and who is it for" in two sentences or fewer. It does not repeat the description, uses complete sentences, and spells out acronyms on first use. | The opening chunk is the one most often retrieved. |
| A-3 | Every heading is specific enough to be understood out of context. "Overview" or "Details" fails; "Availability profile settings" passes. | Headings become chunk titles. |
| A-4 | No heading is immediately followed by another heading. | Empty sections produce empty chunks. |
| A-5 | Each section is between roughly 40 and 300 words. | Very short sections lose context, and very long ones are more likely to be split mid-thought. Treat the range as a rough target. |
| A-6 | Tables have a header row and no empty cells; a cell that would be empty says "None". | Agents read tables row by row and drop rows with gaps. |
| A-7 | Technical values (field names, paths, limits, defaults) appear in prose or tables as literal text, not only in images. | Images are invisible to most retrieval. |
| A-8 | Pronouns at the start of a paragraph ("It", "This", "They") are replaced with the noun they refer to. | A chunk that starts with "This" has no subject once cut from its neighbor. |
| A-9 | Link text names the destination. "See below" or "here" fails. | Agents cannot follow "below." |
| A-10 | The H1 title is specific and unique in the docs set, and names the feature and its context, for example "Configure data views in Kibana". It follows the pattern for the page type. | Search results and chunk titles use the page title. |

## How to report

Produce one table per page with the ID, pass or fail, and the offending line for each fail. Then list the fixes in order of impact: A-1, A-2, and A-10 first, then A-3 and A-8, then the rest. If asked to fix, apply only the failing items and leave passing text alone. Read the frontmatter and the first 30 lines before you write a title, description, or opening. Never move or rewrite warning or important notes near the top of the page. Quote a description that contains a colon. If the site has a style checker such as Vale, run it on each changed page.

Do not rewrite voice. Do not add marketing language. Do not invent facts to fill a description; derive it from the page body.

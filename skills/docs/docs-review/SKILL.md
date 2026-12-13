---
name: docs-review
description: "Review documentation before it ships: a page, a set of pages, a branch, a pull request, or a draft. Checks accuracy against the source, page type, reader focus and flow, plain language and jargon, contradictions and consistency across pages, and maintenance risks. Gives one report that puts the most important items first, with a pass, comment, or fix verdict. Keeps mechanical fixes separate from voice suggestions. Use when a writer asks for a docs review, a pre-publish check, a consistency check, or a check for jargon or contradictions."
sources:
  - https://github.com/elastic/elastic-docs-skills/blob/5c7d67839a05d372525db6a282e4b9ef27c38383/skills/review/docs-review-pr/SKILL.md
  - https://github.com/elastic/elastic-docs-skills/blob/5c7d67839a05d372525db6a282e4b9ef27c38383/skills/review/docs-review-pr/references/review-criteria.md
  - https://github.com/elastic/elastic-docs-skills/blob/5c7d67839a05d372525db6a282e4b9ef27c38383/skills/authoring/docs-content-type-checker/SKILL.md
  - https://github.com/elastic/elastic-docs-skills/blob/5c7d67839a05d372525db6a282e4b9ef27c38383/skills/review/docs-flag-jargon-skill/SKILL.md
  - https://github.com/elastic/elastic-docs-skills/blob/5c7d67839a05d372525db6a282e4b9ef27c38383/skills/review/docs-check-contradictions/SKILL.md
  - https://www.asd-ste100.org/
---

# Docs review

This skill reviews documentation and gives one report. It does not change the writer's voice. By default it only reports. It changes files only when the writer asks for fixes.

## Inputs

The input can be:

- One or more page files, or a folder
- A branch or a pull request. Review only the changed pages, but read the pages around them for context.
- A draft, for example a document export or pasted text

If the input is not clear, ask the writer what to review.

## Step 0: Intake

Do this step before you review the content.

1. **Find the repo rules.** Read `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, and the style checker configuration (for example `.vale.ini`) if they exist. Use the rules that you find. If the repo requires Simplified Technical English (STE), use the STE check in step 5.
2. **Check that the draft is current.** A draft can be a copy of the site from before recent changes. Compare the parts of the draft that did not change with the live files. If a part is different, the live file is newer. Keep the live text, and report the difference. Do not paste a full draft over a live file.
3. **Check tracked changes.** A suggestion-mode document that is read as plain text can join deleted and inserted words, for example `technical docsknowledge`. Do not guess. List each unclear change, and ask the writer which text is correct.

## Step 1: Find the page type

Find the type of each page: overview, how-to, tutorial, troubleshooting, reference, or changelog. Then compare the page with the checklist for its type in [references/page-types.md](references/page-types.md). If the page declares a type that does not agree with its content, report the difference first. Then use the type that agrees with the content.

## Step 2: Check accuracy

Do not review the draft against itself. Compare each fact with its source.

- Read the current version of each file, configuration, or script that the page describes.
- If the change includes code, compare the docs with the code change.
- If the page gives credit to an outside project or tool, read that source on the web.
- Look for reversed claims. A rewrite can change which item does which action. This is the most important type of error.
- Look for old descriptions that tell too little or too much about the current product.
- Look for credit that names a tool or a pattern that the product does not really use.
- Make sure that each link to an anchor (`#section`) goes to an anchor that exists.
- Make sure that the link text agrees with the title of the destination page.

## Step 3: Check reader focus and flow

- The page helps with a real reader task or goal.
- The introduction tells why a reader uses the feature, not only what the feature does.
- At each choice between options, the text tells the difference between the options.
- The page does what its title promises.
- Paragraphs are short. Lists, tables, and notes break up long text.
- Content is in the order that a reader needs it. Each warning comes before the step that it is about.
- The page is in the correct location in the navigation. Parent pages link to it.
- Each heading is specific and different from the headings of similar pages.
- Images and diagrams are only where they are necessary.

If the prerequisite-gap-checker or ai-readiness skill is available, run it on task pages and on new pages. Put its results in this report. Do not run a different skill as a replacement for one that is not available.

## Step 4: Check contradictions and consistency

Some of the most important errors are not visible on one page. Do this step even if the change touches only one page.

1. Make a list of the facts that the new content states: values, names, steps, prerequisites, definitions, scope, relationships, capabilities, and recommendations. Skip opinions and explanations that cannot conflict with a fact.
2. For each fact, search the full repo for its specific terms. Skip build and dependency folders. Include configuration files, `AGENTS.md`, scripts that make text (for example `llms.txt` generators), and test files that look for heading text.
3. If a term has more than one form, or if the change renames a term, search for each form.
4. Compare each result with the new content. Flag only real conflicts of fact: a different value, name, step, prerequisite, definition, or scope. Do not flag differences in wording or detail.
5. Also compare names, titles, dates, numbers (for example years of experience), and citations across pages. The same item must have the same name, date, and link on each page. Frontmatter descriptions and site configuration often fall behind page edits.

Report the conflicts in a table: the term or fact, each form and its location, and the form to use. If the correct form is not clear, ask.

## Step 5: Check language

- **Mechanics.** Find grammar errors, typos, missing articles, incorrect product capitalization, and file names or link text that do not agree with their targets.
- **Jargon.** The reader knows basic technology, but not internal names, team shorthand, or terms such as PR, CI, DOM, or MDX. Each acronym must have its full form at its first use on the page. Code blocks, command output, and API field names are exceptions. For each term, give its location and a plain-language replacement.
- **STE.** Do this check only if the repo requires STE. Flag sentences that have more than one instruction, procedural sentences of more than 20 words, descriptive sentences of more than 25 words, passive voice in instructions, and one word with two meanings.
- **Style checker.** If the repo has a style checker, for example Vale, run it on the changed pages. Report its errors. Do not repeat its rules by hand.

Sort each language finding into one of two lists:

- **Mechanical fixes** do not change how the sentence sounds. You can apply them if the writer asks for fixes.
- **Voice suggestions** change how a sentence sounds, for example fewer words, a stronger opening, a different order, or a jargon replacement. Do not apply them. The writer accepts or rejects each one.

## Step 6: Check maintenance and scope

- No procedure or value is copied from a different page that already has it. A link or a shared snippet is better.
- Each moved, renamed, or deleted page has a redirect, and no page links to its old path.
- No page refers to a deleted image or snippet. No unused image or snippet stays after its page is deleted.
- Nobody edited generated content by hand. Fix the source of generated content.
- Each screenshot, diagram, and outside link is worth the work to keep it current.
- The change does only what its description says. Report unrelated edits.

## Step 7: Self-review and report

Before you report, read your findings again.

1. Remove each finding that does not help the reader or the writer.
2. Merge findings that are the same. If one problem occurs many times, report it one time as a pattern. Give the count and two examples.
3. Put the one or two most important items first.
4. A clean page gets a short review. Do not add findings to make the review look complete.

Use this structure for the report:

1. **Verdict:** pass, comment, or fix.
   - **Pass:** The content is ready. Small optional suggestions do not block it.
   - **Comment:** There are questions or suggestions that do not block it.
   - **Fix:** The content has an error, or a reader cannot complete the task with it.
2. **Most important items:** one or two items.
3. **Findings:** for each finding, give the file, the line, the check, the severity (high, medium, or low), and a fix.
4. **Mechanical fixes:** applied, or ready to apply.
5. **Voice suggestions:** for the writer to accept or reject.
6. **Questions:** unclear tracked changes, conflicts with the live files, and consistency items with no clear answer.
7. **Problems that were there before:** problems that the change did not cause. Keep them separate.
8. **What works well:** one or two specific items.

## Fix mode

Change files only when the writer asks for fixes. Then:

- Apply the mechanical fixes and the fixes for accuracy and consistency errors.
- Do not apply voice suggestions.
- Apply each change to the live file. Do not paste a full draft over the file.
- Run the repo's checks after the changes. If the repo has a precheck skill, use it.

---
name: release-notes-digest
description: "Write the weekly or monthly release notes entry for a repo from a list of merged changes. Use when a release notes job or a writer asks for a digest, a weekly update, a monthly update, a backfill of past release notes, or a new entry for a what's-new page. Reads the change list that the collector wrote, the repo's release-notes.yml settings, and the existing notes page. Batches small fixes into one line, skips internal-only changes, and puts the new entry at the top of the page in the page's own format."
sources:
  - https://github.com/GitbookIO/docs-skills/blob/23a86ec1fbd6a2b5e0ed6fcc66c362a0f0e63465/skills/release-notes-writer/SKILL.md
disable-model-invocation: true
---

# Release notes digest

This skill writes one new entry for a release notes page. It works from a list of changes. It does not collect the changes itself.

Use the writing rules in the `docs:release-notes-writer` skill for the wording of each item. This skill adds the steps for a regular digest: the date range, the batching, and the file output.

## Inputs

Read these files in the repo:

- **The items file.** A JSON file with a list named `items`. Each item has `title`, `url`, `kind` (`pr` or `commit`), `date`, `labels`, `releaseNote`, and `readerFacing`. It also has `since` and `today`.
- **`release-notes.yml`.** It has the product name, the audience, the output file, and the cadence.
- **The output file.** The page named in `release-notes:` `output:`. It may not exist yet.

## Choose the items

1. Keep each item where `readerFacing` is `true`.
2. If `releaseNote` has text, use that text as the starting point for the item. Edit it to match the page's style.
3. If `releaseNote` is empty, write the item from its title. Read the pull request or commit when the title is vague.
4. Leave out internal-only work, such as tests, CI, and tooling, unless a reader would notice it.
5. List any item you were not sure about in the summary you return. Do not put it on the page.

## Batch the small items

- Group typo fixes, link fixes, and small layout fixes into one line. Example: "Fixed 4 typos and 2 broken links."
- Merge several pull requests that make one feature into one item.
- Keep each other item on its own line.

## Group the items

Use these groups, in this order. Leave out any group with no items:

1. **Breaking changes.** Each one has the steps to update.
2. **New**
3. **Improved**
4. **Fixed**
5. **Deprecated**

## Write the entry

- Use the heading format of the existing page. If the page has no entries yet, use `### Week of <Month D, YYYY>` for a weekly entry, or `### <Month YYYY>` for a monthly one. Use the `today` value from the items file for the date.
- Each item is one or two sentences. It starts with what the reader can now do.
- Each item links to the page that explains it. If no page exists, write the item without a link, and name the gap in your summary.
- Use Simplified Technical English. Use short sentences, one instruction in each sentence, and active voice.
- Do not use hype words. Do not write "We're excited to announce."
- Do not use internal names, such as ticket IDs, branch names, or pull request numbers, in the reader text.

## Write the file

1. Open the output file. If it does not exist, create it with a title and a one-line intro.
2. Put the new entry directly under the intro, above every older entry.
3. Do not change older entries.
4. Save the file. Do not commit it.

## Backfill past releases

When the summary asks for a backfill, or the items file covers a long period:

1. Group the items by the Monday of their date.
2. Write one entry for each week, with the newest week first.
3. Skip any week with no reader-facing item.

## Return a summary

Return these items, in short lines:

- The entry you wrote, or the file you changed.
- Internal items you left out, so a person can check them.
- Items you were not sure about.
- Features with no docs page to link to.

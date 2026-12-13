---
name: prerequisite-gap-checker
description: "Read a task page (tutorial, how-to, quickstart, or setup guide) as a reader with no prior context. List the accounts, credentials, permissions, installed tools, existing resources, and earlier steps that the page needs but does not tell the reader to set up. Use when a writer asks if a page is missing prerequisites, asks where a new user or an AI agent can get stuck, or wants a tutorial or quickstart reviewed before publishing. Reports each item as stated, linked, late, or missing."
sources:
  - https://github.com/GitbookIO/docs-skills/blob/23a86ec1fbd6a2b5e0ed6fcc66c362a0f0e63465/skills/prerequisite-gap-checker/SKILL.md
---

# Prerequisite gap checker

A task page has a prerequisite gap when a step needs something that the page does not mention. The step can need a thing that the reader has, or an action that the reader did before. Writers often do not see these gaps, because they already have the setup. Models also miss them. A model fills the gap with background knowledge and does not see that the page left it out. This check lists each assumption first. Then it judges each one.

## Read the page cold

If you can start a subagent, give it only the page text and these instructions. Run the check in the subagent. If you are that subagent, or if you cannot start one, run the check yourself. Do not start another subagent.

A subagent does not see other docs. But it is the same model, and it knows how similar products usually work. So each flag needs evidence on the page. Flag an assumption only when the page shows that a step needs it. The evidence can be:

- A command that the step runs
- A value or a variable that the step uses
- A resource that the step acts on
- A requirement that the page mentions in any location

If the page shows the need and does not supply it, flag it. Flag it even if you can guess the answer. Some needs come only from your knowledge of similar tools, for example a role, a plan, network access, or a token scope. If the page does not mention the need, do not flag it.

## Steps

1. **Find the task and the end state.** Write one sentence that tells what the reader has at the end.
2. **List the assumed state for each step.** For each step, find what must be true before the step can work. Examine these categories:
   - Accounts and access: a sign-up, an organization, or an invite
   - Credentials: API keys, tokens, or passwords, and where to get them
   - Permissions and plan: a role, an admin right, a paid plan, or a feature flag. Flag these only when the page mentions one.
   - Installed tools: a CLI, a runtime, or a package, and the version if it is important
   - Environment: environment variables, the working directory, or configuration files
   - Existing resources: a project, repo, space, database, or record that the step acts on
   - Earlier steps: actions on a different page, or values from an earlier step
3. **Classify each item.**
   - **Stated:** The page tells the reader to have it or do it before the step that needs it.
   - **Linked:** The page links to the location that covers it, before the step that needs it.
   - **Late:** The page mentions it, but only after the step that needs it.
   - **Missing:** The page does not mention it.
4. **Rate each Late or Missing item.**
   - **Blocks:** The step fails, or the reader cannot start it, without the item.
   - **Slows:** The reader can probably find the answer, but must stop and search.
5. **Remove noise.**
   - Do not flag general computer skills, for example a terminal, a browser, or a text editor.
   - Do not flag items that an audience statement on the page covers, for example "This guide assumes you know Git."
   - If the introduction says that the reader has an item, count it as Stated. An example is "connect your site to a repo on GitHub."
   - Do not flag problems of wording or clarity. Examples are example values that must be placeholders, terms with no explanation, or unclear UI locations. These are not prerequisites.
   - Keep one item for each assumption, even if many steps need it.

## How to report

Start with the end-state sentence. Then give one table of all Late and Missing items. Put the Blocks items first.

| Step | Assumes | Status | Impact | Suggested fix |
|------|---------|--------|--------|---------------|

After the table, list each Stated and Linked item on one line. The writer can then see what the check examined.

If the writer asks you to fix the page, add or update a Prerequisites section before the first step. Move the Late items into that section. Do not invent specific values, for example a role name, a plan tier, or a version number. If the page does not give the value, write "[writer to confirm]".

This check flags too many items more often than it misses items. Present the results as possible problems for a reader. Let the writer decide which results are important.

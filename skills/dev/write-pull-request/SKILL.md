---
name: write-pull-request
description: "Name a git branch, and write or edit a pull request title and description, so that a reader who did not make the change knows what it is for. Use at the start of work, before you create or push a branch, and when the user asks for a branch name or a better one. Also use when the user asks to write, rewrite, clean up, or check a pull request title or description, including one that an AI tool generated, or asks how to handle attribution lines, such as the Requested by line or the Co-Authored-By trailer."
sources:
  - https://code.claude.com/docs/en/settings-reference
  - https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/renaming-a-branch
---

# Write a pull request

This skill helps you name a branch and write a pull request title and description. A good description tells a reader what changed and why. It does not repeat the steps you took to make the change.

If you only need a branch name, do the next section and stop. If the branch already has a good name, start at Step 1.

## Before you start work: Name the branch

A person must know what a branch is for from its name alone, in a list of branches.

1. Read the repo's notes, such as `AGENTS.md` or `CONTRIBUTING.md`, for a branch naming rule. If there is a rule, follow it and skip the next step.
2. Use the form `<type>/<short-description>`:
   - For the type, use `docs`, `feat`, `fix`, or `chore`. Use `chore` for upkeep, such as settings and dependencies.
   - For the description, use two to five lowercase words with hyphens. Start with a verb and name the result.
3. Leave out random codes, dates, session names, and the name of the AI tool.
4. If the tool or the platform gave you a default name, such as `claude/project-thread-9ruxzo`, make a branch with a clear name before the first push. If you are not permitted to push to a different branch, keep the default name and tell the user.

| Do not use | Use |
|---|---|
| `claude/project-thread-9ruxzo` | `docs/add-openapi-spec` |
| `patch-1` | `fix/broken-footer-link` |

Do not rename a branch that has an open pull request, because the rename closes the pull request. Do not rename a branch that another person or an automated job uses.

## Step 1: Read the change

1. Read the diff or the list of commits.
2. Find the main change in one sentence. If you cannot write that sentence, the change may hold more than one idea. Say so to the user.
3. Find the reason for the change. Check the issue, the ticket, or the user's words.

## Step 2: Write the title

1. Write the title in the imperative mood. Example: "Add tag filters to the Work page".
2. Keep the title under 72 characters.
3. Name the result of the change, not the tool or the process that made it.
4. Leave out ticket numbers, file names, and the words "Update" or "Refactor" when a clearer verb exists.

## Step 3: Write the description

Use these sections. Leave out a section when it has nothing to say.

- **Summary**: Two or three sentences. Say what changed and why.
- **Scope**: The parts of the system the change touches, at the level of a feature or a folder. Do not list every file.
- **Reviewer notes**: What the reviewer should check. Name the risk, the open question, or the decision to confirm.
- **Not included**: Work that the reader might expect but that this change does not do.

Do not include:

- A list of commands to copy and run.
- Line-by-line narration of the diff.
- Code blocks of the full change.
- The full log of an AI session, a transcript, or the prompt that made the change.

## Step 4: Check the wording

Use Simplified Technical English:

- Use short sentences. Each sentence gives one fact or one instruction.
- Use active voice. Name the actor when it helps.
- Use the same word for the same thing in the whole text.
- Do not use idioms or metaphors.

Remove AI-slop phrasing. Look for these patterns and rewrite them:

- Opening praise or filler: "This PR elegantly", "This comprehensive change", "Great question".
- Empty claims: "seamlessly", "robust", "leverages", "streamlined", "crucial", "delve".
- Hedge stacks: "may potentially", "it could be argued".
- Sign-offs and summaries that repeat the title: "In summary", "Overall, this change".
- Bullet lists where every bullet has the same length and grammar.
- Em-dashes used for dramatic effect.

## Step 5: Handle attribution lines

Some pull requests carry lines that name the tool or the person who asked for the work. Keep these lines separate from the description. Do not rewrite them as part of the text.

Explain these lines to the user in plain words:

| Line | Who adds it | How the user turns it off |
|---|---|---|
| Co-Authored-By trailer in a commit message | Claude Code | Set `attribution` with `commit` to an empty string in a Claude Code settings file. |
| "Generated with Claude Code" line in a pull request | Claude Code | Set `attribution` with `pr` to an empty string in a Claude Code settings file. |
| "Requested by" line and a hidden attribution comment | The project platform that runs the session | Ask the project to leave out the line. The project then removes it for that pull request. |

How to set the Claude Code lines:

1. Open the settings file. For all of your projects, use `~/.claude/settings.json`. For one project, use `.claude/settings.json` in that project. For only your own copy, use `.claude/settings.local.json`.
2. Add this block. Keep the other keys in the file.

   ```json
   {
     "attribution": {
       "commit": "",
       "pr": ""
     }
   }
   ```

3. Save the file and start a new Claude Code session.

Notes for the user:

- The key `includeCoAuthoredBy` is deprecated. Use `attribution` instead.
- A setting in a shared project file, `.claude/settings.json`, changes the lines for everyone who uses that project.
- Some versions of Claude Code still add the Co-Authored-By trailer when `commit` is empty. If the trailer still appears, check the Claude Code version and report it.
- When a user asks to remove a line from a pull request that is already open, edit the description and remove only that line. Keep the other lines.

## Step 6: Show the result

1. Show the title and the description to the user.
2. Say which sections you used and why.
3. Say which attribution lines stay, and which the user can remove.
4. Ask before you open or edit a pull request.

---
name: write-pull-request
description: "Name a git branch, and write or edit a pull request title and description, so that a reader who did not make the change knows what it is for. Use at the start of work, before you create or push a branch, and when the user asks for a branch name or a better one. Also use when the user asks to write, rewrite, clean up, or check a pull request title or description, including one that an AI tool generated, and when the user asks to remove or turn off attribution lines, such as Co-Authored-By, Claude-Session, Generated with Claude Code, or Requested by. Also use before you write a commit message, to leave those lines out."
sources:
  - https://code.claude.com/docs/en/settings-reference
  - https://code.claude.com/docs/en/settings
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

## Step 5: Leave out attribution lines

Attribution lines name the tool that made the change, the chat session, or the person who asked for the work. Leave them out by default. Add one only if the user asks for it, or if the repo's notes require it.

Check these three places: the commit message, the pull request description, and the message for the merge commit. GitHub can fill the merge message from the commit messages or from the description, so a line that stays in one place can come back in the merge.

| Do not add this line | Where it shows |
|---|---|
| `Co-Authored-By:` with the name of an AI tool | Commit and merge messages |
| `Claude-Session:` and a link to the session | Commit and merge messages |
| "Generated with Claude Code", or a link to the session | Pull request description |
| "Requested by" and a link to the project | Pull request description |

Rules:

- Keep a `Co-Authored-By:` line that names a person. That person did part of the work.
- Before you push, read the messages of your new commits. If one has a line from the table, remove the line. Do not rewrite commits that are already pushed, unless the user asks.
- After you open the pull request, read its description again. A platform can add lines when it opens the pull request. If a line from the table is there, edit the description and remove only that line.
- If the platform requires a line, keep it and tell the user which line it is and who adds it. An example is a hidden comment that a project platform uses to track the pull request.

### Turn off the lines at the source

This skill works only when an agent loads it. A setting stops the lines that Claude Code adds in each session that reads the setting. If the user asks how to stop the lines for good, explain these steps:

1. Open the settings file. For all projects on one computer, use `~/.claude/settings.json`. For one project, use `.claude/settings.json` in that project. This file applies to everyone who uses the project.
2. Add this block. Keep the other keys in the file.

   ```json
   {
     "attribution": {
       "commit": "",
       "pr": "",
       "sessionUrl": false
     }
   }
   ```

3. Save the file and start a new Claude Code session.

Set all three keys. `commit` and `pr` do not remove the session link. Only `sessionUrl` does. The older key `includeCoAuthoredBy` is deprecated.

These settings have limits:

- A cloud session does not read the settings files on the user's computer. A cloud session with two or more repos also ignores this block in each repo. In these sessions, put a rule in the repo's `CLAUDE.md` file or in the project's instructions. Claude Code puts such a rule before its own default lines.
- The settings do not control the "Requested by" line, because the project platform adds it. To stop that line, put the rule in the project's instructions.

## Step 6: Show the result

1. Show the title and the description to the user.
2. Say which sections you used and why.
3. If an attribution line stays, say which line and why.
4. Ask before you open or edit a pull request.

# Rules for agents that edit this repo

This repo is a library of agent skills. Each skill is a folder with a `SKILL.md` file in the open [Agent Skills](https://agentskills.io/specification) format. Any agent that reads that format can use the skills.

## Layout

| Path | What it holds |
|---|---|
| `skills/docs/<skill>/` | Skills that write, edit, and review documentation |
| `skills/dev/<skill>/` | Skills that help build and check code projects |
| `.claude-plugin/marketplace.json` | The Claude Code adapter. It lists the `docs` and `dev` plugins and the version of each. |
| `scripts/check_skills.py` | The checks that run on each pull request |
| `CHANGELOG.md` | One entry for each new plugin version |
| `ARCHIVE.md` | Removed skills and what replaced them |

## Rules for a skill

1. The folder name and the `name` field are the same. Use lowercase words with hyphens.
2. The frontmatter has `name`, `description`, and `sources`. `sources` lists the web pages or upstream skills that the skill uses. Use an empty list (`sources: []`) if there are none.
3. Keep all files of a skill in its own folder. Do not refer to files outside the folder with `../` or with a full path on one computer. If a skill needs a document from another repo, use the public web address of that document.
4. Write steps as plain actions, for example: read the file, or run the command. Do not name the tools of one agent, for example: use the Read tool.
5. The skill must work with only the standard `name` and `description` fields. Fields for one agent only, such as `allowed-tools`, are optional extras.
6. Put scripts in the skill's `scripts/` folder.
7. Write in Simplified Technical English: short sentences, one instruction in each sentence, active voice, and no filler or AI-slop phrasing.

These rules keep each skill portable to other agents and ready to serve over MCP (the [Skills extension](https://modelcontextprotocol.io/extensions/skills/overview)).

## Rules for a change

1. Make each change in a pull request.
2. If a change touches `skills/<plugin>/`, increase the version of that plugin in `.claude-plugin/marketplace.json`:
   - PATCH (1.0.0 to 1.0.1): a fix to wording or to a bug.
   - MINOR (1.0.1 to 1.1.0): a new skill, or a new option in a skill.
   - MAJOR (1.1.0 to 2.0.0): a removed or renamed skill, or a skill that works in a different way.
3. Add a `CHANGELOG.md` entry with the plugin name and the new version.
4. To remove a skill, delete its folder and add a row to `ARCHIVE.md`.
5. You can add a skill from another person's repo only if its license lets you change and share it (for example, MIT or Apache 2.0). Keep the source's wording. Make only the edits that the skill needs, and keep them small. Rule 7 applies only to text that you write. Credit the source in `sources` with a link to the exact commit. Keep the source's license notice in a `LICENSE.md` file in the skill folder, and tell what you changed.

## Run the checks

```sh
python3 scripts/check_skills.py
vale sync && vale README.md AGENTS.md skills
```

## Branches

- Before you create or push any git branch, run the `dev:write-pull-request` skill.
- Give the branch a readable name, such as `docs/add-openapi-spec`. Never use a default name such as `claude/project-thread-…`.

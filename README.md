# Skills

Agent skills for documentation and development work, by [Richard Rabil](https://portfolio.richardrabil.com/).

Each skill is a folder with a `SKILL.md` file in the open [Agent Skills](https://agentskills.io/) format. You can use the skills in Claude, Codex, Cursor, Gemini CLI, and other agents that read this format.

To learn where each skill lives and how projects get the skills, see [ARCHITECTURE.md](ARCHITECTURE.md).

## Plugins

The skills are in two groups. Install only the group that you need.

| Plugin | Version | What it holds |
|---|---|---|
| `docs` | 0.5.0 | Skills that write, edit, and review documentation |
| `dev` | 0.4.0 | Skills that help build and check code projects |

## Skills

| Skill | Plugin | What it does |
|---|---|---|
| [de-slop](skills/docs/de-slop/SKILL.md) | `docs` | Edits a draft so that it sounds human, or finds AI-slop patterns without a rewrite. Has an STE mode for technical docs. |
| [docs-review](skills/docs/docs-review/SKILL.md) | `docs` | Reviews docs before they ship: accuracy, page type, flow, jargon, contradictions, and maintenance. Gives one report with a pass, comment, or fix verdict. |
| [prerequisite-gap-checker](skills/docs/prerequisite-gap-checker/SKILL.md) | `docs` | Finds the accounts, tools, and earlier steps that a task page assumes but does not tell the reader to set up. Adapted from GitBook. |
| [ai-readiness](skills/docs/ai-readiness/SKILL.md) | `docs` | Checks or fixes the content of pages (title, description, opening, headings, and chunks) so that AI assistants can find, split, and quote them correctly. Adapted from GitBook and Elastic. |
| [release-notes-writer](skills/docs/release-notes-writer/SKILL.md) | `docs` | Writes user-facing release notes and changelog entries from pull requests, commits, or tickets. Runs only when you call it by name. From GitBook. |
| [docs-validate-code-samples](skills/docs/docs-validate-code-samples/SKILL.md) | `docs` | Checks code samples in docs pages. Written for Elastic's docs tool. Runs only when you call it by name. From Elastic. |
| [docs-redirects](skills/docs/docs-redirects/SKILL.md) | `docs` | Adds redirects when pages move, change names, or are deleted. Written for Elastic's docs tool. Runs only when you call it by name. From Elastic. |
| [project-story](skills/docs/project-story/SKILL.md) | `docs` | Writes or checks a project story page for a portfolio site, and the card that links to it. |
| [precheck](skills/dev/precheck/SKILL.md) | `dev` | Reads a repo's CI workflows and runs the same checks on your computer before you push. |
| [write-pull-request](skills/dev/write-pull-request/SKILL.md) | `dev` | Names a branch, and writes a pull request title and description that say what changed and why. |

## Install

### Claude Code

```text
/plugin marketplace add rrabil/skills
/plugin install docs@rrabil-skills
/plugin install dev@rrabil-skills
```

To use the plugins in every clone of a project, add this to the project's `.claude/settings.json` file:

```json
{
  "extraKnownMarketplaces": {
    "rrabil-skills": {
      "source": { "source": "github", "repo": "rrabil/skills" }
    }
  },
  "enabledPlugins": {
    "docs@rrabil-skills": true
  }
}
```

### Claude app (chat and Cowork)

Add `rrabil/skills` as a marketplace on the plugins page of the Claude app, then turn on the plugins that you need.

### Other agents

Use the [skills](https://www.npmjs.com/package/skills) tool. It copies the skill folders into your project and records their versions in `skills-lock.json`.

```sh
npx skills add rrabil/skills
```

## Skills I recommend from other authors

This library does not copy other people's skills. Install these from their own repos:

| Skill | Author | What it does |
|---|---|---|
| [grill-me](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) | Matt Pocock | Questions you about a plan until every decision is settled. Needs `grilling`. |
| [prototype](https://github.com/mattpocock/skills/tree/main/skills/engineering/prototype) | Matt Pocock | Builds throwaway code to answer one design question |
| [diagnosing-bugs](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) | Matt Pocock | Finds the cause of a hard bug, step by step |
| [handoff](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) | Matt Pocock | Writes a summary so that a new chat can continue the work |

To add these 5 skills to a new project in one step:

```sh
npx skills add mattpocock/skills --skill grill-me --skill grilling --skill prototype --skill diagnosing-bugs --skill handoff
```

## Versions

Each plugin has its own version number, in the form MAJOR.MINOR.PATCH. See [CHANGELOG.md](CHANGELOG.md) for the changes in each version. See [ARCHIVE.md](ARCHIVE.md) for removed skills.

## Contribute

See [AGENTS.md](AGENTS.md) for the rules that every skill and every change must follow.

## License

[MIT](LICENSE). Skills that use other people's work keep the license notice of that work in their own folder.

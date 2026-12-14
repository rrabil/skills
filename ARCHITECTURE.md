# Architecture

This page shows where each skill lives and how projects get the skills.

## Each skill has one home

A skill lives in only one place. The number of people and projects that use the skill tells you where to put it.

```mermaid
flowchart TD
    Q{Who uses the skill?}
    Q -->|Two or more projects| L[This library]
    Q -->|One project only| P[The skills folder of that project]
    Q -->|One person only| A[The account of that person in the agent app]
    L --> D[docs plugin]
    L --> V[dev plugin]
```

| Home | Use it for | How to change a skill |
|---|---|---|
| This library | Skills that two or more projects use | Open a pull request in this repo |
| One project | Skills that only one project uses | Edit the skill in that project |
| One person | Personal skills, for example for career tasks | Edit the skill in the agent app |

If a skill moves to a new home, remove it from the old home. Two copies of one skill drift apart.

## How projects get the skills

```mermaid
flowchart LR
    R[This repo] -->|install once per person| U[Agent app]
    R -->|settings file in each project| P[Project]
    T[Project template] -->|adds the settings file| P
```

- Each person installs the library one time. The skills then show in each session.
- Each project has a settings file that names the plugins that it needs. Each clone of the project loads the same skills.
- The project template adds the settings file, so new projects get the skills from the start.
- Skills from other authors go into each project with their own lock file. This library does not copy them. See [README.md](README.md).

## The library is not tied to one agent

| Part | Format | Who reads it |
|---|---|---|
| `skills/` | Open Agent Skills format | Any agent that reads the format |
| `.claude-plugin/marketplace.json` | Claude Code plugin list | Claude Code and the Claude app |

The plugin file only points to the skill folders. To support a different agent, add a new small file that points to the same folders. The skills stay the same.

Each skill folder holds all of its files. This lets a server send a skill over MCP with the [Skills extension](https://modelcontextprotocol.io/extensions/skills/overview) when agents support it.

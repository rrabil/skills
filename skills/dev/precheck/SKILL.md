---
name: precheck
description: "Run a repo's CI checks on the local computer before a push or a pull request, so that failures show here and not in CI. Reads the repo's CI workflow files, finds the check steps, and runs the same commands in the same order. Use when the user is about to push or open a pull request, asks if a change is ready to push, asks if CI will pass, asks to run the checks, or says precheck. Works for any repo that has CI workflow files."
sources: []
---

# Precheck

This skill reads a repo's CI workflows and runs the same checks on the local computer. It does not deploy or publish anything.

## Step 1: Find the CI checks

1. Find the CI workflow files. Examples: `.github/workflows/*.yml`, `.gitlab-ci.yml`, and `azure-pipelines.yml`.
2. For GitHub Actions workflows, run the script in this skill to list the jobs and steps:

   ```sh
   python3 scripts/list_ci_steps.py <repo-root>
   ```

   The script needs Python 3 and PyYAML. If PyYAML is not installed, read the workflow files directly.
3. Keep only the workflows that run on a push or a pull request.
4. Read the repo's `AGENTS.md`, `CONTRIBUTING.md`, or `README.md` for notes about local checks. These notes can add steps or tell about known problems.

## Step 2: Make the run list

For each job, in the order that CI runs it, list the steps that check the change. Examples: lint, style checks (Vale), tests, type checks, builds, link checks, and checks that read the build output.

- **Include** each step with a `run:` command that checks the code or the content.
- **Change** each action step (`uses:`) to its local command when the action only runs a tool. For example, a Vale action becomes `vale <paths>`, with the paths and options from the action's `with:` values.
- **Skip** steps that set up CI only (checkout, cache, and tool setup), steps that deploy or publish, and steps that need secrets.
- **Mark as not blocking** each step that CI does not let fail the run: `continue-on-error: true`, or a tool option such as `fail: false`.
- **Keep the order.** A check that reads the build output must run after the build.

Show the run list to the user before you run it if it has more than 6 steps, or if a step changes files.

## Step 3: Run the checks

1. Run each command from the folder that CI uses (`working-directory`, or the repo root).
2. Stop at the first blocking failure. Do not run the next steps on a broken result. Their results are not reliable.
3. Trust the exit code of each tool. A tool can print warnings and still pass.
4. If a tool is not installed, tell the user which tool and which version CI uses. Do not install tools without the user's permission.
5. If a step fails because of the local setup and not because of the change, say so. Examples: missing dependencies (run the install command that CI uses, for example `npm ci`), or a style package that is not downloaded (`vale sync`).
6. If a command that uses the network fails with a connection error to a local proxy, run that one command again with the proxy variables empty. For example: `HTTP_PROXY= HTTPS_PROXY= http_proxy= https_proxy= npm install`. Do not change the user's shell profile or environment settings.
7. Before you call a flagged word a typo, read the style checker's vocabulary files. A new correct term needs only a vocabulary entry.

## Step 4: Report

Give one line for each step: the step, pass or fail, and blocking or not blocking. For each failure, give the error and what it means for the next action.

If all blocking steps pass, say so clearly. If the repo's notes allow a direct push for some changes, tell the user which rule applies.

## Step 5: Record problems that will occur again

If the run was harder than the repo notes say, write a short note in the repo's notes for local checks, for example in `AGENTS.md`. Examples: a command that needed an option that is not documented, or an error message that did not show the real cause. Do not write the note in this skill, because this skill is shared by many repos.

Record only problems that will occur again. A normal check failure is not a problem with the setup.

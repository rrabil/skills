# Changelog

Each plugin has its own version. The versions follow [SemVer](https://semver.org/).

## docs 0.5.0 (2026-12-27)

- docs: Add project-story. It writes or checks a project story page for a portfolio site, and the card that links to it. It gives one design for the page (labels, Problem, Solution, Outcome, See the Work) and one for the card (one link, with an arrow that shows where the link goes).

## dev 0.4.0 (2026-12-24)

- dev: Add branch naming to write-pull-request. The skill now gives a branch a clear name, such as `docs/add-openapi-spec`, before work starts. It replaces default names that end in a random code.
- dev: Change write-pull-request to leave out attribution lines by default, in commits, pull request descriptions, and merge messages. The setup steps now include `sessionUrl`, the setting that removes the session link.

## dev 0.3.0 (2026-12-19)

- dev: Add write-pull-request. It writes a pull request title and description at a high level: what changed and why. It uses Simplified Technical English, removes common AI-slop phrasing, and explains which attribution lines the user can turn off.

## docs 0.4.0 (2026-12-19)

- docs: Add release-notes-digest. It writes the weekly or monthly release notes entry for a repo from its change list. It batches small fixes, follows the page's format, and can backfill past releases. It uses the writing rules of release-notes-writer. It runs only when you call it by name.

## docs 0.3.0 and dev 0.2.0 (2026-12-13)

- docs: Add prerequisite-gap-checker and ai-readiness from GitBook (MIT), in GitBook's own wording. ai-readiness checks page content only, so GitBook's site navigation check is removed. It also gets the title, opening paragraph, and description rules from two Elastic skills (Apache 2.0), with a new title check.
- docs: Add release-notes-writer from GitBook (MIT), in GitBook's own wording. It runs only when you call it by name.
- docs: Add docs-review. It reviews pages, branches, pull requests, or drafts, and gives one report with a pass, comment, or fix verdict. It merges ideas from four Elastic skills (Apache 2.0) with the review steps of portfolio-page-review.
- docs: Add docs-validate-code-samples and docs-redirects from Elastic (Apache 2.0), in Elastic's own wording. They are written for Elastic's docs tool, so adapt them before you use them on a different site tool. Both run only when you call them by name.
- dev: Add precheck. It reads a repo's CI workflows and runs the same checks on the local computer before a push. It replaces portfolio-precheck, and it works in any repo.
- Change the rule for skills from other repos. The library can keep a skill from another repo in its own wording, with small edits, credit, and the license notice.

## docs 0.2.0 (2026-12-13)

- Add de-slop. It edits drafts so that they sound human, or finds AI-slop patterns without a rewrite. New: an STE mode for technical docs, and "Do not change" rules from the GitBook humanizer skill.

## docs 0.1.0 and dev 0.1.0 (2026-12-13)

- Make the library layout, the Claude Code adapter, and the pull request checks. The plugins have no skills yet.

# Changelog

Each plugin has its own version. The versions follow [SemVer](https://semver.org/).

## dev 0.2.0 (2026-12-13)

- Add precheck. It reads a repo's CI workflows and runs the same checks on the local computer before a push. It replaces portfolio-precheck, and it works in any repo.

## docs 0.5.0 (2026-12-13)

- Add docs-review. It reviews pages, branches, pull requests, or drafts, and gives one report with a pass, comment, or fix verdict. It merges ideas from five Elastic skills (Apache 2.0) with the review steps of portfolio-page-review.

## docs 0.4.0 (2026-12-13)

- Add release-notes-writer from GitBook (MIT), in GitBook's own wording. It runs only when you call it by name.

## docs 0.3.0 (2026-12-13)

- Add prerequisite-gap-checker and ai-readiness from GitBook (MIT), in GitBook's own wording. ai-readiness checks page content only, so GitBook's site navigation check is removed.
- Merge the title, opening paragraph, and description rules from two Elastic skills (Apache 2.0) into ai-readiness, with a new title check: docs-page-opening-optimizer and docs-frontmatter-description.
- Change the rule for skills from other repos. The library can keep a skill from another repo in its own wording, with small edits, credit, and the license notice.

## docs 0.2.0 (2026-12-13)

- Add de-slop. It edits drafts so that they sound human, or finds AI-slop patterns without a rewrite. New: an STE mode for technical docs, and "Do not change" rules from the GitBook humanizer skill.

## docs 0.1.0 and dev 0.1.0 (2026-12-13)

- Make the library layout, the Claude Code adapter, and the pull request checks. The plugins have no skills yet.

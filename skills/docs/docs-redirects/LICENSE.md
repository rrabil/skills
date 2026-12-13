# License

This skill is `docs-redirects` from [elastic/elastic-docs-skills](https://github.com/elastic/elastic-docs-skills/tree/5c7d67839a05d372525db6a282e4b9ef27c38383/skills/authoring/docs-redirects), commit `5c7d678`, under the Apache License 2.0. The text and scripts are Elastic's own.

Changes:

- The `sources` field has a new first entry: a link to the exact Elastic commit.
- `disable-model-invocation: true` is added, so that Claude runs the skill only when you call it by name. The source file already had this field in docs-validate-code-samples.
- The `evals` folder is not copied.

The skill is written for Elastic's docs tool (docs-builder). Adapt it before you use it on a different docs site tool.

## Elastic NOTICE file

```text
elastic-docs-skills
Copyright 2025 Elasticsearch B.V.
```

The full Apache License 2.0 text is at <https://www.apache.org/licenses/LICENSE-2.0>.

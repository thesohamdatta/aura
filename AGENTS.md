# Aura agent guide

Read the [repository map](REPO_MAP.md) and the relevant area README before structural work.
Use [project context](CONTEXT.md) for terminology and [the workflow](docs/agentic-sdlc.md) for planning, review, and shipping.

## Working boundaries

- Confirm the Git root with `git rev-parse --show-toplevel`. Stage only files belonging to the task.
- Product website design lives outside this repository in Figma and Framer.
- Ask the maintainer about product decisions. Check implementation facts in the code.
- Keep repeatable procedures in [skills](.agents/skills/) and hard-to-reverse decisions in [architecture records](docs/adr/).

## Verification

Run the smallest check that exercises the change. Verify the affected configuration for deployment changes.
For harness changes, run the documented harness check. Report missing coverage.

Follow the [Markdown maintenance guide](MARKDOWN_ENGINEERING.md) and run `python scripts/docs/check_markdown.py` after documentation edits.
Update links and the document that owns a fact together.

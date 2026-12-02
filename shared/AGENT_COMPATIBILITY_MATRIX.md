# Agent Compatibility Matrix

## Antigravity

- Workspace discovery: `.agents/skills/<skill-name>/SKILL.md`.
- Required frontmatter: a clear `description`; `name` is optional in current Google documentation, but this library provides unique lowercase names.
- Skills are discovered at session start; full `SKILL.md` content is loaded on demand. They can be selected automatically or invoked as `/<skill-name>`.
- This repository follows that workspace layout directly. Runtime discovery and execution still require testing in the user’s Antigravity installation.

## Codex and Claude Code

The bundles use portable `SKILL.md` directories with local references. Host-specific project installation paths and invocation notes are in `../adapters/codex/README.md` and `../adapters/claude/README.md`. No global installation is documented or performed. Runtime discovery is not claimed by this repository validation.

## Evidence

- Google Antigravity Docs, [Agent skills](https://antigravity.google/docs/skills), accessed 2026-12-02.
- Google Antigravity Docs, [Customization discovery](https://antigravity.google/docs/customization-discovery/), accessed 2026-12-02.
- Google Antigravity Docs, [Learn command](https://antigravity.google/docs/commands/learn/), accessed 2026-12-02.

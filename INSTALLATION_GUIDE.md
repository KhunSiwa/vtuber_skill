# Installation and Usage Guide

## Google Antigravity App / IDE

1. Open this repository as the workspace root. The 18 general skills are already under `.agents/skills/<skill-name>/SKILL.md`.
2. Start a new conversation or refresh the workspace's skill index if the skills do not appear.
3. Let Antigravity choose a skill based on the task, or invoke one explicitly with `/<skill-name>`.
4. Confirm the skill is visible before relying on it. File presence alone does not prove the application loaded it.

Google's current documentation lists `.agents/skills/<name>/SKILL.md` as the workspace path and describes automatic discovery plus slash-command invocation. References: [Agent skills](https://antigravity.google/docs/skills) and [Customization discovery](https://antigravity.google/docs/customization-discovery/), accessed 2026-12-02.

## Use in a different workspace

Copy the complete selected folders from this repository into the target project's `.agents/skills/`. Also copy this repository's `shared/` directory to the target project root as `shared/`; skill references use relative links to `../../../shared/`. Do not flatten bundles or copy only `SKILL.md` when its `references/` folder is needed. If any destination folder already exists, stop and resolve the conflict without overwriting.

For a C001 project only, optionally copy the two bundles from `project-specific/` into that project's `.agents/skills/`. Do not install them into general VTuber workspaces.

## Codex and Claude Code

- Codex workspace: `.agents/skills/<name>/`. Copy `shared/` to the project root alongside `.agents/`.
- Claude Code project: `.claude/skills/<name>/`. Copy `shared/` to the project root alongside `.claude/`.

See `adapters/` for host notes. Do not install into global skill directories. Runtime discovery should be checked in each target application.

## Security and licensing

No applications, extensions, Python packages, or external services are installed or activated by this guide. Review `shared/SECURITY_POLICY.md` and `shared/CRAFTING_APP_POLICY.md` before any external download, install, launch, permission grant, or asset upload. The installation instructions do not authorize those actions. See `LICENSE` for the license of original repository content.

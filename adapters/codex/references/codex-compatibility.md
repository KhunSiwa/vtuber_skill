# Codex Compatibility Notes

- Project path: `.agents/skills/<skill-folder>/SKILL.md` (current OpenAI CLI reference).
- User path in that reference: `~/.agents/skills/`; current Codex session also exposes `~/.codex/skills/` locally. Do not assume all versions/surfaces resolve these identically.
- Skill bundle: `SKILL.md` plus optional relative references/scripts/assets.
- API capability-directory registration and hosted bundles are separate from local Codex CLI/desktop setup.
- Shared source uses simple YAML `name` and `description`, portable Markdown and relative links.
- Verify actual visibility in target Codex build; no runtime test outside this current session is claimed.

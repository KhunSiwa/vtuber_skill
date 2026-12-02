# Claude Code Adapter (project scope only)

The canonical bundles are in `.agents/skills/`. Current Anthropic documentation lists `.claude/skills/<name>/SKILL.md` for a project and `~/.claude/skills/` for personal skills. This adapter stages copies only under a named project’s `.claude/skills/`; it does not write to a global directory.

Claude-specific frontmatter and tool controls are not required in canonical skills. Keep task policies in explicit instructions and use actual user/system permissions for security boundaries. The current Claude docs caution that `allowed-tools` preapproves rather than denies; do not encode safety requirements as if frontmatter enforces them.

See the root [`INSTALLATION_GUIDE.md`](../../INSTALLATION_GUIDE.md) and [`references/claude-compatibility.md`](references/claude-compatibility.md). Runtime discovery should be confirmed in Claude Code before relying on the bundle.

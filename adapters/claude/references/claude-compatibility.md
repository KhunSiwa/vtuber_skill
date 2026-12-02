# Claude Code Compatibility Notes

- Project path: `.claude/skills/<skill-folder>/SKILL.md`.
- Personal path: `~/.claude/skills/<skill-folder>/SKILL.md`; do not install globally.
- `--add-dir` and symlink behavior are documented by Anthropic; canonical package does not depend on either.
- Skills may be invoked by natural-language discovery or `/skill-name`; verify in the actual Claude Code version.
- Claude-only frontmatter can add behavior; avoid it in canonical source unless an adapter has a verified need.
- No Claude Code runtime discovery/load test was performed.

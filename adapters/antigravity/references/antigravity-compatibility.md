# Google Antigravity Compatibility Notes

- Current App, IDE, and CLI workspace skill path: `.agents/skills/<skill-folder>/SKILL.md`.
- Global path exists but is intentionally excluded: `~/.gemini/config/skills/<skill-folder>/SKILL.md`.
- A skill bundle contains `SKILL.md` with YAML frontmatter and may include references/resources. This library provides unique lowercase `name` and a clear `description` in every bundle.
- Antigravity discovers workspace skills at session start, loads full instructions when relevant, and supports autonomous matching or `/<skill-name>` invocation.
- Antigravity may inspect `.agents/skills/` in parent workspace folders; check the workspace ancestry for duplicates or unwanted skills.
- If skills were added after startup, refresh/reopen the workspace or begin a new conversation, then verify the visible list.
- Official references: [Agent skills](https://antigravity.google/docs/skills), [Customization discovery](https://antigravity.google/docs/customization-discovery/), accessed 2026-12-02.
- These are documentation-level findings. Runtime loading/execution has not been tested in an Antigravity installation.

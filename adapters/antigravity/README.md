# Google Antigravity Adapter (workspace scope only)

The canonical bundles are in `.agents/skills/`. Google’s current App/IDE/CLI docs list `<workspace>/.agents/skills/<name>/SKILL.md` for Antigravity App, IDE and CLI. This overlaps the Codex project path and uses the open skill bundle format. Copy only selected complete folders into the target workspace after collision review.

Do not use `~/.gemini/config/skills/` or other global/CLI-only paths; global installation is excluded. Antigravity may discover parent `.agents/skills/` paths, so inspect the full workspace ancestry. Use `/skill-name` or discovery as documented; CLI may require `/skills reload` or a new session. No app/CLI load was tested here.

See the root [`INSTALLATION_GUIDE.md`](../../INSTALLATION_GUIDE.md) and [`references/antigravity-compatibility.md`](references/antigravity-compatibility.md).

Official reference: https://antigravity.google/docs/skills (accessed 2026-12-02).

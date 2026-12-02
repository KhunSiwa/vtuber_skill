# VTuber Production Skill System Architecture

**Status:** Phase 2.2 architecture baseline; not an agent-runtime verification.
**Canonical library:** `.agents/skills/`
**Scope:** Portable skill guidance; application installation and external data upload remain gated by shared policy. This repository is the distribution source for the skill text only.

## Design

Maintain one canonical set of portable skill bundles. Each bundle has a concise `SKILL.md` and only the references, examples, templates, or reviewed helper scripts needed for that task. Agent-specific adapters describe packaging and discovery conventions; they must not fork technical guidance. Keep local source separate from active agent discovery folders until the user explicitly asks to install it.

Use the Agent Skills common denominator: a directory with `SKILL.md`, YAML frontmatter containing a useful `name` and `description`, and optional direct-child support folders. Keep canonical metadata conservative and portable. Do not depend on platform-specific tools, hooks, subagents, or frontmatter for core safety behavior. Host-specific conveniences belong in adapters and must be checked against current official docs.

## Evidence and task status

Every important procedural or compatibility claim must be tagged or clearly described as one of:

- `DOCUMENTED`: explicit in an identified source.
- `CROSS_CHECKED`: corroborated by independent reliable sources.
- `EXPERIMENTALLY_VERIFIED`: observed in a controlled test with recorded environment and result.
- `PRODUCTION_VERIFIED`: used successfully in a real production workflow.
- `INFERRED`: reasoned but not directly confirmed.
- `UNKNOWN`: insufficient evidence.

Workflow progress uses `NOT STARTED`, `IN PROGRESS`, `BLOCKED`, `NEEDS USER APPROVAL`, `NEEDS MANUAL ARTWORK`, `NEEDS EXTERNAL APPLICATION`, `TESTING`, and `VERIFIED COMPLETE`. A document-only review never upgrades a workflow to experimental or production verified.

## Skill bundle contract

Every skill must state: purpose, triggers, use / non-use cases, inputs, prerequisites, tools, AI-only method, automation method, Crafting App fallback, ordered workflow, outputs, acceptance criteria, validation, common failures, troubleshooting, security/privacy, and references. It classifies each production step as AI alone, code/tool automation, Crafting App, human judgment, or physical/real-time testing. It distinguishes facts from assumptions and provides an evidence-based blocker when work cannot continue.

Long procedures live in `references/`. `SKILL.md` links directly to them using relative paths. Avoid deep reference chains, unresolved local paths, credentials, private user assets, and copied manuals. Scripts must be inspectable, non-destructive by default, include usage/help, avoid implicit network calls, and be validated on harmless fixtures before being recommended.

## Shared policy dependencies

All production skills inherit `CRAFTING_APP_POLICY.md`, `SECURITY_POLICY.md`, and `BLOCKER_REPORT_TEMPLATE.md`. App selection and installation always stops before download/install/launch unless explicit approval for that operation exists. A skill can identify a dependency and prepare a verification plan without executing it.

No project file is uploaded to an external service without explicit approval for that service and data. Use local processing by default. Do not represent antivirus, a signature, a hash, or a vendor statement as proof of total safety.

## Implementation sequence

Build from the foundation outward: research and planning; artwork; Live2D and VRM; tracking/runtime; studio/operations/video; web; security/QA. Do not publish a whole library as “ready” while a necessary downstream skill or validation remains incomplete. Keep project-specific rules in the separate `project-specific/` directory; do not merge them into the general skills or publish project assets.

## Platform boundaries

The skills are portable content. Discovery paths differ by host and surface. Codex project and user locations, Claude Code project/personal locations, and Antigravity workspace/global locations are documented separately in `AGENT_COMPATIBILITY_MATRIX.md`. A canonical folder outside these paths is not automatically discoverable. Do not copy skills into those locations or create global links without the user’s explicit request.

## Sources

- OpenAI, [Skills (API documentation)](https://developers.openai.com/api/docs/guides/tools-skills), access 2026-12-01. API sandbox skill bundles and local discovery are described; do not confuse API behavior with Codex desktop behavior.
- OpenAI, [CLI installation reference](https://developers.openai.com/api/reference/cli), access 2026-12-01. Lists Codex workspace and user skill paths; no global installation is performed by this repository.
- Anthropic, [Extend Claude with skills](https://code.claude.com/docs/en/skills), access 2026-12-01.
- Google, [Agent skills](https://antigravity.google/docs/skills), access 2026-12-01.
- Google, [Workflows to skills migration](https://antigravity.google/docs/migration/workflows-to-skills/), access 2026-12-01.

Publication/update dates were not established from the opened pages; none are invented here. Host discovery remains documentary until tested in each actual client.

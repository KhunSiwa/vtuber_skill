# VTuber Production OS Skills

A modular, AI-first skill library for VTuber production workflows. It provides reusable procedures for artwork planning and decomposition, 2D/Live2D and 3D/VRM production, tracking, runtime, streaming, video, web integration, security, and quality assurance.

The 18 general skills are stored directly in `.agents/skills/`, which is the workspace skill location documented for Google Antigravity. The library also includes shared security policies, host adapters, validation tools, and two isolated C001-specific skills.

## Canonical skills

1. `vtuber-research`
2. `vtuber-project-planning`
3. `vtuber-character-artwork`
4. `vtuber-artwork-reconstruction`
5. `vtuber-psd-preparation`
6. `vtuber-artwork-qa`
7. `vtuber-live2d-production`
8. `vtuber-2d-runtime`
9. `vtuber-blender-character`
10. `vtuber-vrm-production`
11. `vtuber-3d-runtime`
12. `vtuber-tracking`
13. `vtuber-web-integration`
14. `vtuber-studio-setup`
15. `vtuber-live-operations`
16. `vtuber-video-production`
17. `vtuber-security-and-installation`
18. `vtuber-quality-and-troubleshooting`

Each canonical bundle includes `SKILL.md` and any required reference material. `project-specific/` holds `c001-safe-workflow` and `c001-art-prep`; these are separate from the general library and should only be used in the matching C001 project.

## Use in Google Antigravity

Open this repository as the workspace. Antigravity can discover the skills from `.agents/skills/<name>/SKILL.md`. Let the agent choose a relevant skill, or invoke one explicitly as `/<skill-name>`. See [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) for using the library in another workspace.

## Shared policies and validation

- Shared security and Crafting App policies: `shared/`
- Agent-specific notes: `adapters/`
- Read-only structural/link validation: `python3 tests/validate_skill_library.py`
- Per-skill file and hash inventory: `SKILL_MANIFEST.csv`
- Repository file checksums: `SHA256SUMS` (self-excludes to avoid a recursive checksum)
- Security and validation evidence: `SECURITY_AUDIT.md`, `VALIDATION_REPORT.md`

Structural validation checks file and link integrity. It does not prove that the skills were loaded or executed successfully inside Antigravity, Codex, or Claude Code. No artwork, model assets, PSDs, backups, runtime files, secrets, or credentials are included.

## License

Original skill and supporting content in this repository is licensed under MIT; see [LICENSE](LICENSE). External resources linked from the documentation remain under their own terms.

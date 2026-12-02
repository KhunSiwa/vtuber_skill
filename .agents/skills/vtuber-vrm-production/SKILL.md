---
name: vtuber-vrm-production
description: Prepares, exports, inspects, and validates VRM avatars while keeping VRM 0.x and VRM 1.0 requirements and importer compatibility distinct.
---

# VTuber VRM Production

## Purpose
Create or assess a VRM package for a named version and target runtime, preserving source model and licensing metadata.

## Trigger conditions
Invoke this skill when the request matches this scope: Prepares, exports, inspects, and validates VRM avatars while keeping VRM 0.x and VRM 1.0 requirements and importer compatibility distinct.

## When to use / when not to use
Use for VRM-specific export/import and handoff. Do not assume VRM versions, applications, shaders, expressions or spring-bone behavior are interchangeable.

## Required inputs and prerequisites
Editable source model, exporter/version, exact VRM 0.x or 1.0 target, runtime and importer version, humanoid requirements, avatar metadata, rights, textures/materials and expression/motion scope. Research current official VRM/Blender/exporter docs; version boundaries are mandatory.

## Required tools and method classification
A: AI can inspect manifest/schema and draft mappings. B: existing validators can inspect metadata/references. C: compatible authoring/import app is required for exporter settings and visual editor. D: human must approve appearance/identity/rights. E: target runtime playback is needed for compatibility. If exporter/runtime unavailable, stop at a versioned checklist.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Decide version and target runtime from current official compatibility evidence.
2. Inspect source humanoid rig, transforms, materials, textures, facial shapes, expressions and animation.
3. Map metadata and license/usage constraints honestly; do not invent creator or permission fields.
4. Export to a new path using a verified exporter compatible with the source app/version.
5. Validate file integrity, VRM version metadata, referenced assets, humanoid/expressions/material features and limits with existing tools.
6. Import into a compatible editor and inspect visually; test expressions, motion and spring bones.
7. Load in the named runtime and check motion/tracking, scale, transparency/capture and performance where relevant.
8. Record exact versions, unsupported features, runtime target and evidence; retain source and export separately.

## Output specifications
Versioned VRM file, source project, metadata/license record, compatibility matrix, validation results and unresolved limitations.

## Acceptance criteria and validation procedure
Version is identified and parsed; referenced assets exist; target editor accepts it; humanoid, materials, expressions and motion behave as required in actual target runtime before compatibility is claimed; rights metadata is verified.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
Version mismatch → do not rename; use matching importer/exporter. Missing shader → record appearance changes and choose supported material path. Spring/expressions ignored → compare version-specific feature support. No runtime test → mark runtime compatibility unknown.

## Security requirements and privacy considerations
Use official format docs/tools; no unapproved plugin, app install or cloud upload. Preserve source and protect account/creator data. Shared policies apply.

## References
- [VRM version gate](references/vrm-version-gate.md)
- Shared security and blocker policies in `../../../shared/`.

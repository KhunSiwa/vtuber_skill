---
name: vtuber-live2d-production
description: Prepares editable 2D artwork for Live2D Cubism and guides ArtMesh, deformer, parameter, physics, expression, motion, and export work with version-aware validation.
---

# VTuber Live2D Production

## Purpose
Guide format-specific Cubism production from a verified import PSD through a native editable model and validated export.

## Trigger conditions
Invoke this skill when the request matches this scope: Prepares editable 2D artwork for Live2D Cubism and guides ArtMesh, deformer, parameter, physics, expression, motion, and export work with version-aware validation.

## When to use / when not to use
Use only when the user explicitly targets Live2D Cubism. Do not imply Cubism PSD compatibility equals rigging, or that generic 2D/Inochi assets are Cubism models. Do not promise commercial rights, tracking or runtime support without current evidence.

## Required inputs and prerequisites
Approved character art, genuine editor-verified import PSD, hidden-art coverage, target Cubism version/license, design parameter ranges, expression/motion requirements, runtime target, installed app/permissions and approval status. Research current official Cubism version docs before version-sensitive instructions.

## Required tools and method classification
A: plan parameters and describe candidate rig structure. B: manifest/check simple asset references with existing tools. C: Cubism Editor is needed for import, meshes, deformers, parameter binding, physics, expressions, animation and export validation. D: artist/rigger judges mesh topology and motion quality. E: actual runtime/tracking tests verify live behavior. Without the editor, prepare a checklist only and issue a blocker.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Validate source PSD/layer names and hidden art; resolve gaps before import.
2. Record Cubism version, license scope and target runtime format; verify current official requirements.
3. Import a copy of PSD into a new versioned model project. Confirm expected parts/groups and fix import issues without overwriting master art.
4. Create ArtMeshes from semantic components; inspect mesh density and deformation boundaries. Keep separate source art and model project.
5. Establish parameters for head/body axes, eyes, brows, mouth, hair and clothing only as supported by design. Define ranges, neutral values, naming and mapping in a parameter table.
6. Bind meshes through appropriate deformers; test extremes incrementally for holes, stretching, pinching and unwanted intersections.
7. Add physics only after primary deformation is stable. Define input/output, range, normalization, gravity/wind assumptions and damping; test idle and motion recovery.
8. Prepare expression assets with explicit state exclusivity/combination rules; test blink and mouth states with eye tracking/lip-sync mappings.
9. Create motion/animation only from approved pose/motion scope. Check loop continuity and reset behavior.
10. Export supported model/runtime files using official version-specific procedure. Validate by reopening in Cubism and loading in named target runtime if available.
11. Record versions, settings, known limitations, QA evidence and license/export constraints.

## Output specifications
Native Cubism project, versioned export, parameter/physics/expression map, source-layer mapping, validation record and blocker report when any native step is unavailable.

## Acceptance criteria and validation procedure
PSD import completeness is observed; ArtMeshes and deformer hierarchy are editable; parameter extrema have no unacceptable artifacts; physics settles; expressions and lip/eye mappings behave as specified; model reopens; export loads in the target runtime before compatibility is claimed.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
PSD import names/order differ → return to import PSD copy and compare layer hierarchy. Mesh tears → revise topology/hidden art and retest. Physics oscillates → inspect ranges, inputs and damping. Export unsupported → verify exact version/runtime matrix; do not rename files. Missing editor/license → stop at prep plan and report required app/approval.

## Security requirements and privacy considerations
Do not install Cubism/plugins or upload models without explicit approval. Protect source art, credentials and license/account details. Follow shared Crafting App and security policy.

## References
- [Cubism production checkpoints](references/cubism-production-checkpoints.md)
- Shared policies in `../../../shared/`.

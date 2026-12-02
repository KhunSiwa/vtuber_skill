---
name: vtuber-blender-character
description: Plans or creates a Blender character model with production-aware topology, materials, armature, weights, and facial shapes for a stated VTuber target.
---

# Blender Character Authoring

## Purpose
Prepare an editable 3D character source that can be rigged, exported and validated for the intended VTuber format.

## Trigger conditions
Invoke this skill when the request matches this scope: Plans or creates a Blender character model with production-aware topology, materials, armature, weights, and facial shapes for a stated VTuber target.

## When to use / when not to use
Use for Blender source modeling and deformation preparation. Do not assume a generated mesh, VRoid model or Blender project automatically meets VRM, runtime, rights or performance requirements.

## Required inputs and prerequisites
Design references and rights, target style/proportions, output silhouette, Blender version, target VRM version/runtime, performance limits and license needs. Read current official Blender/VRM documentation for exact version-specific format details.

## Required tools and method classification
A: AI can create scripts/templates and inspect scene data. B: Blender Python can automate deterministic geometry/setup tasks when Blender is already installed and scripts reviewed. C: Blender GUI/render/weight paint is needed for modeling and visual/rig refinement. D: human judgment is required for anatomy, topology and appeal. E: motion/runtime playback is required to establish deformation quality. If Blender absent, do not install; create a blocker or data-only plan.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Translate approved design sheets into model requirements, proportions and material regions.
2. Choose modeling strategy and document reference/provenance; use original or licensed assets only.
3. Build/inspect topology for intended joints, facial movement and silhouette. Separate meshes/materials where semantically useful.
4. Create armature/humanoid mapping and weight paint; inspect deformation at expected extremes.
5. Add facial shape keys/blend shapes and expression design tied to target format requirements.
6. Set materials/shaders with target-runtime compatibility in mind; record texture size/color assumptions.
7. Optimize geometry/textures only against a stated budget and without damaging appearance.
8. Save native `.blend` as versioned source. Export only through verified target workflow; never overwrite source.
9. Reopen source and test motion in a compatible runtime; record Blender/exporter/runtime versions and unsupported features.

## Output specifications
Editable Blender source, model/rig map, texture/material inventory, shape-key list, export record, QA evidence and known limitations.

## Acceptance criteria and validation procedure
Source reopens; anatomy/materials match approved design; armature and weights are editable; expected motions show no severe artifacts; shape names/semantics match target; export is validated in exact target version/runtime when claimed.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
Bad topology/weights → return to source and isolate affected joint/shape. Shader mismatch → use target-compatible material subset and test. Exporter/version conflict → verify official compatibility matrix. No app available → stop at specification; mark production blocked.

## Security requirements and privacy considerations
No unapproved addons, scripts, cloud generators or asset uploads. Review scripts before execution and do not install dependencies. Shared security policy applies.

## References
- [3D source acceptance](references/3d-source-acceptance.md)
- Shared policies in `../../../shared/`.

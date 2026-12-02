---
name: vtuber-3d-runtime
description: Validates VRM avatar loading, expressions, motion, tracking and capture in a named 3D VTuber runtime.
---

# 3D VTuber Runtime

## Purpose
Test a versioned VRM avatar in a specific runtime and document feature support, privacy, resource use and capture behavior.

## Trigger conditions
Invoke this skill when the request matches this scope: Validates VRM avatar loading, expressions, motion, tracking and capture in a named 3D VTuber runtime.

## When to use / when not to use
Use only for a stated 3D avatar runtime/VRM workflow. Do not equate VRM parsing with correct visual rendering or tracking compatibility.

## Required inputs and prerequisites
VRM file/version, target runtime/version, OS/hardware, tracker/protocol, required expressions/motions, capture/output path, permissions and privacy constraints. Verify current official documentation.

## Required tools and method classification
A: AI can create test plan and inspect metadata. B: existing parsers can check package structure. C: the runtime/editor is needed to load and configure. D: human reviews movement/appearance. E: webcam/tracking/stream/capture is tested live. Missing required application triggers a blocker; no installation without approval.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Check exact VRM version, runtime/importer support, feature subset and license.
2. Audit metadata and referenced assets locally; do not expose sensitive creator fields.
3. Load in target runtime and verify scale, materials, humanoid, expressions, spring bones and motion.
4. Connect tracking source only after privacy/permission approval; test calibration, movement range and loss/reconnect.
5. Test OBS/window capture, alpha/background, frame pacing and audio sync if needed.
6. Record hardware, versions, settings and repeatable observations.
7. Separate verified features from documented-but-untested, inferred and unsupported features.

## Output specifications and acceptance criteria
Runtime test record and setup guide. Pass requires target app load, required features, live tracking/capture and recovery checks as specified. Unsupported optional features are disclosed; no blanket compatibility claim.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
Wrong VRM version: use a documented compatible pipeline. Materials differ: capture exact importer/runtime and choose supported subset. Motion/physics failure: isolate static load from movement. Camera/OBS issue: preserve no-permission alternative and request approval rather than bypassing controls.

## Security requirements and privacy considerations
Apply shared policy; camera/mic/screen/network/account use require scoped consent. Do not send VRM files to cloud testers without explicit approval.

## References
- [3D runtime test plan](references/3d-runtime-test-plan.md)
- Shared policies in `../../../shared/`.

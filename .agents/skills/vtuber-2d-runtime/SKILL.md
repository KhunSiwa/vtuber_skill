---
name: vtuber-2d-runtime
description: Selects and validates a named 2D avatar runtime for a specific model format, tracking source, capture method, and operating system.
---

# 2D VTuber Runtime

## Purpose
Establish whether a prepared model can load and operate in a chosen 2D runtime with the required tracking, expressions and capture behavior.

## Trigger conditions
Invoke this skill when the request matches this scope: Selects and validates a named 2D avatar runtime for a specific model format, tracking source, capture method, and operating system.

## When to use / when not to use
Use for model/runtime selection and local integration. Do not claim every runtime loads Cubism, Inochi2D, PSD, PNG puppets or generic 2D assets; verify exact format/version.

## Required inputs and prerequisites
Model file type/version, runtime version/OS, license, tracking source, expression controls, hotkeys, output/capture path, hardware and privacy constraints. Read official runtime docs and project approvals.

## Required tools and method classification
A: compare documented compatibility and draft config. B: inspect model package and local endpoints with existing tools. C: runtime GUI is needed to load/configure model. D: human reviews appearance and control mapping. E: webcam/audio/live capture and latency require real-time testing. No installs without approval.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Identify model format and exact model version; verify runtime support in current official docs.
2. Compare license/cost, OS/architecture, resource use, local/network needs, camera/mic/screen permissions and capture options.
3. Produce a dependency/approval blocker if the runtime is missing or security report incomplete.
4. Load a copy of the model; inspect scale, alpha, layers, expressions, controls and startup behavior.
5. Configure hotkeys, tracking mapping, audio lip-sync and virtual output only as documented; keep secrets out of config/report.
6. Test idle, expressions, gaze/mouth, recovery after tracking loss, window focus and capture alpha.
7. Measure frame rate/latency only with a defined test method and hardware; label estimates otherwise.
8. Record actual result and limitations; save a reproducible setup note.

## Output specifications and acceptance criteria
Runtime/version matrix, local setup notes, tested model behavior, capture evidence and unresolved compatibility. Pass requires actual load plus required controls and capture behaving correctly; documentation alone is not a pass.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
Wrong format → use format-native runtime or verified conversion. Tracking unavailable → separate model-load pass from tracking-blocked. Alpha missing → inspect runtime/capture method and test over contrasting backgrounds. Permission denied → do not bypass OS; request approved permission or alternative.

## Security requirements and privacy considerations
Camera/audio/screen permission and network egress are separate approval decisions. Do not upload model files or use accounts without approval. Shared policies apply.

## References
- [Runtime test matrix](references/runtime-test-matrix.md)
- `../../../shared/SECURITY_POLICY.md` and `../../../shared/BLOCKER_REPORT_TEMPLATE.md`

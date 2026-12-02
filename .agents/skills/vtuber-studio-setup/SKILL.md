---
name: vtuber-studio-setup
description: Configures and validates local OBS scenes, avatar capture, audio routing, overlays, and recording rehearsal for a target system.
---

# VTuber Studio Setup

## Purpose
Prepare a reproducible local studio configuration and verify avatar/video/audio capture before live operation.

## Trigger conditions
Invoke this skill when the request matches this scope: Configures and validates local OBS scenes, avatar capture, audio routing, overlays, and recording rehearsal for a target system.

## When to use / when not to use
Use for OBS or a specified production app scene/source/audio setup. Do not claim stream-ready from exported settings alone; do not publish or connect a live account as part of local setup.

## Required inputs and prerequisites
Runtime output, OBS/app version, OS/hardware, capture resolution/FPS, avatar transparency, mic/audio devices, scene/overlay assets, local recording format, platform specs and privacy/permission scope.

## Required tools and method classification
A: AI can plan scenes and calculate settings from documented constraints. B: reviewed local scripts can validate config references. C: OBS/audio/graphics apps are needed for source arrangement and visual/audio adjustment. D: human judges composition and voice quality. E: physical mic/capture and playback tests required. Missing tools become blockers; don't install silently.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Inventory installed app versions, devices, scene assets and rights read-only.
2. Check current official OBS/platform recommendations; distinguish recommendation from measured network capability.
3. Design a small scene set: starting, live, break, ending, and fallback as required. Identify avatar source and recovery scene.
4. Add avatar capture, background/overlay, game/window/camera sources only with approval; verify alpha and crop.
5. Configure audio path and monitor routing; set levels without clipping/feedback. Add filters one by one and document order.
6. Configure recording profile and local destination with adequate disk estimate; keep recording private.
7. Rehearse with local recording. Inspect avatar movement, transparency, frame pacing, mic intelligibility, clipping, sync, transitions and fallback behavior.
8. Review playback and audio monitoring; correct issues in a new configuration version.
9. Record scene/source list, device IDs/names, settings, versions, permissions, storage needs and test evidence.

## Output specifications and acceptance criteria
Versioned scene/config notes, audio chain, source rights and local rehearsal result. Pass requires local recording playback and human audio/visual review; internet stream status is a later live-operations gate.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
Black/opaque avatar: check runtime alpha/capture method and source order. No audio: inspect OS device selection/monitor routing and permissions. Desync: test recording path and buffer/latency. Dropped frames: capture stats and hardware load. Disk full: stop recording safely and move to planning; never clean files automatically.

## Security requirements and privacy considerations
Do not connect accounts or share screen/recordings externally without approval. Do not expose stream keys. Camera/mic/screen permissions and data retention must be explicit.

## References
- [Studio rehearsal checklist](references/studio-rehearsal-checklist.md)
- Shared security/blocker policies under `../../../shared/`.

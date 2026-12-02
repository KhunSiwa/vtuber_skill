---
name: vtuber-web-integration
description: Integrates a Live2D, VRM, or generic avatar into a browser or website using verified formats, SDK licensing, permissions, and runtime tests.
---

# VTuber Web Integration

## Purpose
Plan and validate local or hosted browser-based model rendering, tracking, interaction and OBS browser-source delivery.

## Trigger conditions
Invoke this skill when the request matches this scope: Integrates a Live2D, VRM, or generic avatar into a browser or website using verified formats, SDK licensing, permissions, and runtime tests.

## When to use / when not to use
Use for WebGL model viewers, browser tracking, chat-driven interaction, overlays or web deployment. Do not assume Live2D SDK commercial rights, browser camera/mic access, model format support, or deployment security.

## Required inputs and prerequisites
Model format/version/license, SDK/runtime target, browser/OS/device, hosting environment, camera/mic/network needs, interaction sources, expected performance, privacy and licensing constraints.

## Required tools and method classification
A: AI can compare docs and draft architecture/code. B: existing local browser/build tools can inspect and validate source/config. C: a browser/devtools/graphics app is needed to inspect rendering and permission behavior. D: human reviews UX, consent and licensing. E: real browser/device/network testing is required. If SDK/app is missing, prepare blocker and approval report; do not install.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Choose target format/runtime and verify current official SDK/browser support and commercial/deployment terms.
2. Confirm model rights and whether texture/model files may be served or downloaded.
3. Plan local vs hosted architecture, data flow, origin/security controls, network endpoints, camera/mic permissions, storage and telemetry.
4. Build or configure with existing dependencies only; do not fetch third-party scripts/packages without approval and provenance checks.
5. Keep model assets and credentials private. Use least privilege and explicit user gesture/consent for camera/mic.
6. Test supported browsers/devices, load time, alpha/compositing, render, expressions, tracker calibration, WebSocket/WebRTC/network failure and recovery.
7. Check licensing and attribution of SDK, model, fonts and code; review data retention and deployment headers.
8. Verify local build and browser output; document exact versions, endpoints actually observed, permission prompts, performance method and limits.
9. For publication/deployment, show exact destination and files; obtain explicit approval before upload/publish.

## Output specifications and acceptance criteria
Architecture and data-flow diagram, dependency/licensing register, versioned implementation/config if requested, browser/device test matrix and privacy report. Pass requires actual target browser/device testing; code review alone is not runtime proof.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
Model file accepted but blank → verify format/version/runtime and console errors. Camera denied → explain permissions and offer non-camera mode; never bypass. CORS/network failure → inspect controlled local logs and policy, not arbitrary origins. SDK license unclear → stop before commercial deployment. Performance drops → profile on target device and reduce workload based on evidence.

## Security requirements and privacy considerations
Model/webcam/microphone data may leave the device. Document data flow; no user asset upload or tracking session without approval. Audit third-party dependencies and destinations. Follow shared policies.

## References
- [Browser integration checklist](references/browser-integration-checklist.md)
- Shared policies under `../../../shared/`.

---
name: vtuber-tracking
description: Plans and tests face, eye, lip-sync, hand, body, and motion-capture inputs with calibration, latency, privacy, and recovery criteria.
---

# VTuber Tracking

## Purpose
Map a tracking source to model parameters and establish tracking quality, latency, privacy and recovery for a defined device/runtime.

## Trigger conditions
Invoke this skill when the request matches this scope: Plans and tests face, eye, lip-sync, hand, body, and motion-capture inputs with calibration, latency, privacy, and recovery criteria.

## When to use / when not to use
Use for webcam/phone/IR/hand/body/audio tracking and VMC/OSC mapping. Do not infer tracking accuracy from marketing, protocol compatibility or a model video. Do not connect a live camera/mic without scoped approval.

## Required inputs and prerequisites
Runtime/model/version, tracker/software/device, OS, camera placement/lighting, required parameters, sample scene, audio input, local/network path, consent, expected latency/accuracy and hardware limits. Research current official docs.

## Required tools and method classification
A: AI can map documented parameter names and draft calibration/test plans. B: existing tools can parse mappings/logs. C: tracker/runtime app is needed to configure. D: human reviews naturalness and acceptable movement. E: physical camera/audio/live testing is required for calibration, latency and tracking loss. If unavailable, issue blocker.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Identify sensor and processing location (local/cloud/unknown), required permissions and data types before connection.
2. Verify supported protocol/version, runtime parameter mapping and device/OS constraints from current primary docs.
3. Create a minimal test scene with neutral pose and defined movement prompts; avoid recording identifiable footage unless necessary and approved.
4. Calibrate camera distance, framing, lighting and neutral values; record settings and conditions.
5. Test face/head axes, eye gaze/blink, brows, mouth/phonemes, hands/body and mocap separately as applicable.
6. Test simultaneous expressions, extremes, occlusions, low light, frame drops, tracking loss and recovery.
7. Measure latency with a stated method and repeat count; separate subjective judgment from measured data. Record local network destinations only if observed.
8. Tune smoothing/ranges to reduce jitter without unacceptable lag; preserve original mapping and version alternatives.
9. Document mapping, calibration, limits, privacy/permission choices, version, hardware and QA outcome.

## Output specifications and acceptance criteria
Tracker/runtime/version map, calibration notes, movement coverage, latency method/result, privacy and permission record, recovery results and open issues. Pass requires actual device testing for each claimed behavior.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
Jitter: inspect light, framing, exposure, smoothing and CPU load. Drift: recalibrate and verify neutral mapping. Mouth mismatch: isolate audio/camera source and record sync. Protocol connects but values wrong: validate parameter IDs/ranges. No live device: mark blocked, do not simulate success.

## Security requirements and privacy considerations
Treat webcam, IR/phone face data, microphone and motion data as sensitive biometric/personal data. Local processing preferred; verify vendor statements and distinguish from measured network observation. Do not upload recordings or disable OS permission controls.

## References
- [Tracking test procedure](references/tracking-test-procedure.md)
- Shared policies in `../../../shared/`.

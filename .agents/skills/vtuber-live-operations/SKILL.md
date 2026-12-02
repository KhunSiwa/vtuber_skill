---
name: vtuber-live-operations
description: Prepares and operates a VTuber livestream with platform-specific checks, chat/moderation, credentials safety, rehearsals, and recovery procedures.
---

# VTuber Live Operations

## Purpose
Convert a rehearsed studio setup into a safe, platform-compliant live runbook and operate only within explicit user authorization.

## Trigger conditions
Invoke this skill when the request matches this scope: Prepares and operates a VTuber livestream with platform-specific checks, chat/moderation, credentials safety, rehearsals, and recovery procedures.

## When to use / when not to use
Use for stream scheduling/setup, live checklist, moderator/chat process and incident recovery. Do not start a broadcast, publish a schedule, post chat messages or connect account integrations unless explicitly requested and authorized.

## Required inputs and prerequisites
Platform/channel, account access handled by user, stream key method (never request key in chat), platform policy/requirements, OBS setup, bitrate/network capability, moderation rules, privacy/disclosure, schedule and emergency contact plan.

## Required tools and method classification
A: AI can draft runbook and review platform docs. B: existing config tools can check settings. C: OBS/platform UI is needed for account/stream configuration. D: human operator approves content/moderation. E: private rehearsal and live network/encoding behavior require real-time test. External actions stop for approval.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Check current official platform requirements, rights, age/safety and disclosure policies.
2. Verify studio rehearsal passed and recovery scene exists.
3. Prepare private checklist for title/category/visibility, encoder/resolution/FPS/bitrate, audio, chat moderation and emergency stop.
4. Keep credentials/stream keys out of prompts, logs, configs shared externally and screenshots.
5. Run a private/unlisted rehearsal where supported and approved; verify ingest, audio/video quality, latency and network headroom.
6. Confirm user/operator approval immediately before public broadcast or public post.
7. During operation, monitor dropped frames, audio, avatar/tracking, chat/moderation and platform warnings; use documented fallback and stop criteria.
8. End broadcast cleanly, verify local recording, preserve logs and record incidents without exposing private viewer data.

## Output specifications and acceptance criteria
Platform-source links and date, runbook, moderation/escalation policy, rehearsal evidence, operation status and incident record. “Ready” means rehearsed under stated test conditions, not guaranteed future uptime.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
Ingest loss: follow platform/app reconnect guidance and fallback slate. Stream key exposure: stop, rotate using platform UI and treat as credential incident. Chat abuse: moderator policy and platform tools. Audio failure: switch to tested fallback source. Platform change: re-check official requirements before next session.

## Security requirements and privacy considerations
Never ask for or print stream keys/passwords; do not make account changes, public posts, broadcasts or third-party integrations without explicit approval. Protect viewer/chat data and follow platform rules.

## References
- [Live runbook checklist](references/live-runbook-checklist.md)
- Shared policies under `../../../shared/`.

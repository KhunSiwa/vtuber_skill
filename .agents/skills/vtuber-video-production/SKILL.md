---
name: vtuber-video-production
description: Plans local VTuber recording, editing, VFX, subtitles, thumbnails, shorts, export, rights checks, and publishing validation.
---

# VTuber Video Production

## Purpose
Turn authorized recordings into validated video deliverables while preserving source media and tracking rights, edits, captions and export properties.

## Trigger conditions
Invoke this skill when the request matches this scope: Plans local VTuber recording, editing, VFX, subtitles, thumbnails, shorts, export, rights checks, and publishing validation.

## When to use / when not to use
Use for local recording/editing and requested publishing preparation. Do not publish, upload, use licensed assets, or create public posts without explicit approval. Do not claim a file is good because an encoder exited successfully.

## Required inputs and prerequisites
Source media/recording consent, target platform/aspect/resolution/FPS/audio specs, editorial brief, captions/languages, music/asset rights, software availability, storage and privacy/retention.

## Required tools and method classification
A: AI can draft edit decisions, captions, clip candidates and metadata. B: existing local codecs/scripts can transcode/analyze if reviewed. C: editor/VFX app is required for reliable timeline, compositing, color and visual QC. D: human approves narrative, translation, thumbnail, rights and public appearance. E: playback/device/platform upload test needed. No installs/uploads without approval.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Inventory and hash source files; confirm consent, ownership and retention. Preserve source recordings.
2. Research exact current platform encoding/length/aspect requirements; note access date/version.
3. Create a versioned project with proxy/working copies if needed; estimate disk before rendering.
4. Synchronize video/audio and inspect drift. Create edit plan and identify AI-generated suggestions for human review.
5. Edit, add VFX/graphics, captions and music only with rights/provenance recorded. Check spelling, timing, contrast, safe areas and accessibility.
6. Produce thumbnail/shorts variants with platform crops and human approval.
7. Export with documented codec/container/resolution/frame/audio settings. Do not remove originals.
8. Verify file opens/decodes, duration, dimensions, audio/video sync, clipping, visual glitches, caption track and final playback.
9. Prepare metadata/publication package. Before upload/publication, show destination/content and obtain explicit approval.
10. Record final hashes, export settings, rights, QA and publication outcome if authorized.

## Output specifications and acceptance criteria
Editable project, exports, captions, thumbnail variants, asset/license register, export/QA report and publication metadata. Pass requires full playback review, rights and platform-spec review; publish readiness remains separate from actual publication.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
Storage exhaustion: stop safely; do not delete caches/source automatically. Codec unavailable: use already-installed compatible tool or blocker. Caption errors: human language review. Copyright claim: remove/replace with licensed asset and document. Upload interruption: verify remote state before retry to avoid duplicates.

## Security requirements and privacy considerations
Recordings may contain faces, voices, screens, chat and personal data. Keep local by default; no cloud transcription/edit/upload without approval. Keep account tokens out of scripts and reports.

## References
- [Media QA checklist](references/media-qa-checklist.md)
- Shared policies under `../../../shared/`.

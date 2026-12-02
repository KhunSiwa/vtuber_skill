---
name: vtuber-artwork-qa
description: Validates VTuber artwork images, component layers, alpha, alignment, visual reassembly, editable documents, manifests, and delivery claims.
---

# VTuber Artwork QA

## Purpose
Establish whether delivered artwork and layered documents meet explicit asset and rigging-preparation criteria using structural checks and visual inspection.

## Trigger conditions
Invoke this skill when the request matches this scope: Validates VTuber artwork images, component layers, alpha, alignment, visual reassembly, editable documents, manifests, and delivery claims.

## When to use / when not to use
Use at artwork/PSD handoff and before packaging. Do not claim rig-ready or runtime-compatible from file presence, PNG extension, layer count, or checksums alone.

## Required inputs and prerequisites
Source hashes, component manifest, target canvas/profile, expected groups/layers, reconstruction log, reference composite, target formats and acceptance thresholds. Use existing local tools; do not install validators.

## Required tools and method classification
A: AI can compare specs/review evidence and identify likely missing parts. B: existing scripts can inspect PNG signatures/dimensions/alpha, duplicates/hashes, JSON, paths and archive structure. C: a graphics/rigging editor is required for meaningful visual layer toggling and native PSD-open checks. D: artist judgment is needed for style/seam/anatomy quality. E: movement/runtime checks need actual rigging/runtime application. A script cannot validate artistic quality by itself.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Read-only inventory and confirm protected original/backups are out of scope.
2. Check file signatures/decoding, dimensions, color mode, transparency, file sizes, hashes and duplicate candidates.
3. Verify expected files/paths, manifests, JSON schemas and referenced assets.
4. Compare all layer canvases/offsets. Recompose layers at registered coordinates and compare with approved visible source; document expected differences from hidden reconstruction.
5. Open the exact PSD in a compatible editor; verify document dimensions, groups, layers, visibility and independent editability by toggling representative components.
6. Inspect at native size and zoomed edges on light/dark/checkerboard backgrounds for halos, holes, crops, overlaps, antialiasing and accidental background.
7. Verify expected eye/blink/mouth/expression assets and hidden coverage against the declared scope.
8. Test target import/deformation only if named application and test environment are available. Log version, steps, result and failure recovery.
9. Record pass/fail/blocked/unverified per criterion. Produce a report with evidence, not intentions.

## Output specifications
Machine-readable inventory/manifest as requested, QA report, preview composites, checksums, issue severity and correction recommendations.

## Acceptance criteria and validation procedure
Every result has explicit status and evidence; no invalid/missing references; dimensions/alpha/registration are consistent; duplicate candidates reviewed rather than assumed; visual reassembly and editor opening are observed; editing and rigging compatibility claims are limited to checks actually passed.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
- **Decoder absent:** record the unavailable check; do not install packages; use existing native tool if available.
- **Hash duplicate with different names:** compare decoded pixels and provenance; same hash does not prove semantic equivalence in all transformations.
- **Visual diff from reconstructed pixels:** document expected regions and obtain artist sign-off.
- **PSD cannot be opened:** mark editor validation blocked, not passed.
- **No runtime/importer:** mark compatibility and movement tests unverified.

## Security requirements and privacy considerations
Read-only by default. Never modify or delete source artwork. Keep reports local, avoid exposing credentials/EXIF personal data, and follow the shared security policy.

## References
- [QA checklist](references/qa-checklist.md)
- Shared blocker and security policies under `../../../shared/`.

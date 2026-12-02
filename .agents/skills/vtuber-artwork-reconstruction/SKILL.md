---
name: vtuber-artwork-reconstruction
description: Audits flattened or incomplete VTuber artwork, plans semantic component separation, and tracks hidden-area reconstruction without disguising inferred art as original.
---

# VTuber Artwork Reconstruction

## Purpose
Convert supplied artwork into a provenance-tracked component plan and, when authorized, independently editable visual components with enough occluded content for intended movement.

## Trigger conditions
Invoke this skill when the request matches this scope: Audits flattened or incomplete VTuber artwork, plans semantic component separation, and tracks hidden-area reconstruction without disguising inferred art as original.

## When to use / when not to use
Use for flattened/partial source audits, decomposition, hidden-area repair planning and authorized artwork reconstruction. Do not claim rig-readiness from crops, duplicate layers, segmentation output or a layer count. Do not alter originals or fabricate details without labeling assumptions.

## Required inputs and prerequisites
Original files, references, rights, intended rig format, target canvas, movement range, approval scope, protected paths and existing audit. Read local safety instructions and the existing `vtuber-2d-artwork-production` knowledge when available; do not make it a hard dependency for this bundle.

## Required tools and method classification
A: AI can inventory, classify candidates and propose separation. B: existing local scripts can inspect file types/dimensions/hashes and create masks/previews if reviewed. C: a painting editor is needed for reliable edge cleanup and manual hidden-area drawing. D: human artist review is required for ambiguous anatomy/style and design preservation. E: deformation testing is needed to establish motion coverage. Automated segmentation is a draft, not final art.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Read-only inventory; record path, size, hash, dimensions, color mode, alpha, source role and restrictions.
2. Inspect the whole composition and detail crops; distinguish original visible, extracted, reconstructed, placeholder and unavailable content.
3. Map semantic movable components to a decomposition matrix; identify occlusions, overlap order, required movement and confidence.
4. Define a registered canvas and stable anchor coordinates. Avoid independent recentering/cropping that changes alignment.
5. Plan hidden artwork extent based on deformation range: hairline/forehead under bangs, full eyelid/eye components under masks, face under hair, neck beneath jaw/collar, torso beneath lapels, limbs beneath sleeves/joints, and accessory attachment points as applicable.
6. For authorized reconstruction, retain originals; create a working copy and log each reconstructed region, method, reference, artist/tool, uncertainty and approval. Do not invent logos, text, anatomy or costume detail; mark uncertain completion for human review.
7. Separate actual layers by semantic content. A mask/crop is only an extracted visible part until hidden content and independent movement are inspected.
8. Reassemble all layers at original registration; compare against source and inspect seams, halos, holes, overlaps and unintended gaps.
9. Test candidate movement ranges in an appropriate editor/rig app if available; otherwise report a reconstruction plan and mark deformation coverage unverified.
10. Version all outputs and create inventory/QA records. Never overwrite sources.

## Output specifications
Asset inventory, component map, hidden-art plan, reconstruction provenance log, aligned transparent components, preview composites, unresolved assumptions and QA record.

## Acceptance criteria and validation procedure
Every delivered component has unique meaningful visual content; canvas/registration is consistent; alpha edges are clean; provenance distinguishes original/extracted/reconstructed/placeholder; hidden areas match movement requirements; source reassembly is visually reviewed; no empty/duplicate layer inflation; remaining uncertainties are explicit.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
- **Flattened face or hair:** segment only as a draft; request manual paint-back for missing overlaps.
- **Transparent-looking black background:** verify alpha channel and composite over checkerboard/light/dark backgrounds.
- **Crop shifts:** restore registration using recorded offsets; do not resize independently.
- **Seam/halo after separation:** inspect mask edge at native and enlarged scale; repair in editor on working copy.
- **Missing reference or unclear detail:** preserve as placeholder/unavailable and raise a human-art blocker.
- **No rigging app for motion test:** label static assembly complete but deformation coverage unverified.

## Security requirements and privacy considerations
Preserve source bytes; write only to a versioned working directory. Keep artwork local. Follow shared policies and project-specific protections. If the project requires approval for art modification, stop before painting/reconstructing until the exact authorization is recorded.

## References
- [Decomposition and reconstruction](references/decomposition-and-reconstruction.md)
- [Provenance log template](references/provenance-log-template.md)
- Shared policies under `../../../shared/`.

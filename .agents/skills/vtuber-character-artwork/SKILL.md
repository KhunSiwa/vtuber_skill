---
name: vtuber-character-artwork
description: Plans VTuber character concepts, model sheets, expression references, and visually consistent artwork with provenance and rights constraints.
---

# VTuber Character Artwork

## Purpose
Turn an approved brief into a coherent character design package suitable for 2D or 3D production, with controlled references and traceable decisions.

## Trigger conditions
Invoke this skill when the request matches this scope: Plans VTuber character concepts, model sheets, expression references, and visually consistent artwork with provenance and rights constraints.

## When to use / when not to use
Use for new character concept development, turnarounds, palette sheets, expression sheets, costume references, and design continuity. Do not use to claim a flattened image is rig-ready, to reproduce an unlicensed character, or to replace a human’s final artistic and rights decisions.

## Required inputs and prerequisites
Need design brief, audience/use, proportions, silhouette, costume/props, palette, intended 2D/3D target, output views, references and ownership/license, accessibility/cultural constraints, canvas needs and available tools. Resolve conflicts via project planning; identify uncertain features as assumptions.

## Required tools and method classification
A: AI can help ideate, describe, compare consistency, and draft prompts. B: existing local tools can organize/reference dimensions and produce deterministic sheets. C: drawing/painting Crafting App is required for reliable polished linework, precise painting and editable layers. D: human judgment is required for style, identity, appeal, anatomy and reference/rights approval. E: only needed for real-world capture or display testing. Explain the selected path; do not install tools without approval.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Read the brief and rights/provenance. Separate fixed design traits from flexible traits.
2. Define silhouette, proportion, palette, costume materials, motifs, accessories and age-appropriate presentation in a design specification.
3. Choose orthographic views and detail callouts based on the intended model; mark any view not actually drawn as unavailable.
4. Define expression/motion reference states that match the planned rig, without implying they are separately rigged assets.
5. If using AI image generation, preserve prompt/reference provenance and label outputs as concepts. Do not claim exact character consistency without comparison and human review.
6. Use a Crafting App for polished editable artwork where necessary; stop with blocker/approval details if unavailable.
7. Compare views for proportion, color, costume and accessory consistency. Record human design decisions.
8. Save source and exports as versioned files, maintain canvas/color profile/transparency metadata, and create a manifest.

## Output specifications
Design brief/specification, approved view list, palette/material notes, reference/rights register, source artwork and preview assets where requested, plus provenance and unresolved design assumptions.

## Acceptance criteria and validation procedure
Silhouette reads at target scale; views match in proportions and costume; palette and materials are specified; accessories are accounted for; front/side/back limitations are explicit; rights/provenance are recorded; a human has approved subjective design decisions. Check dimensions, color profile and transparency structurally; inspect art visually in a compatible editor.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
- **No source rights:** use an original brief/reference set with permissions; do not publish.
- **Inconsistent views:** record fixed landmarks/proportion ratios and return to the artist/editor.
- **AI-generated details drift:** use outputs as concepts only; request human correction and retain assumptions.
- **No editor available:** deliver a design package and mark polished art blocked; do not fake editable layers.

## Security requirements and privacy considerations
Keep private references local. Do not upload client artwork to image generation or analysis services without specific approval. Follow `../../../shared/SECURITY_POLICY.md` and `../../../shared/CRAFTING_APP_POLICY.md`.

## References
- [Design package checklist](references/design-package-checklist.md)
- Shared blocker: `../../../shared/BLOCKER_REPORT_TEMPLATE.md`

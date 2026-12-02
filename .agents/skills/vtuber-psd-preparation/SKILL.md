---
name: vtuber-psd-preparation
description: Organizes independently editable character components into a registered, named, grouped PSD or other specified native art document for a target rigging workflow.
---

# VTuber PSD Preparation

## Purpose
Create an organized editable artwork master and, when required, a separately specified target-import document without conflating either with a completed rig.

## Trigger conditions
Invoke this skill when the request matches this scope: Organizes independently editable character components into a registered, named, grouped PSD or other specified native art document for a target rigging workflow.

## When to use / when not to use
Use after component artwork has been audited/reconstructed. Do not use to create empty layers, to rename a raster image as PSD, or to claim target compatibility based only on the extension.

## Required inputs and prerequisites
Registered component images, canvas size/profile, provenance and hidden-art QA, target rigging format/version, required naming/group rules, app availability and modification approval. Read decomposition and security policies.

## Required tools and method classification
A: AI can design a layer hierarchy and naming scheme. B: existing libraries/tools may assemble raster layers if already present and reviewed. C: a compatible graphics editor is required to author or verify a genuine native PSD structure, groups and editability. D: human review resolves semantic ambiguity and artwork correctness. E: target importer/reopen test is required for compatibility. No application or dependency is installed by this skill.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Freeze a read-only source inventory and choose a new versioned output folder.
2. Confirm common canvas dimensions, color profile, alpha and registration for each component.
3. Draft hierarchy from back to front and group by function; use side prefixes consistently (`L_`, `R_`) and semantic names. Record intended visibility and blend/mask behavior.
4. Distinguish editable working master from application-specific import PSD. Preserve source document separately.
5. Assemble components as individual layers with original coordinates. Do not flatten, crop/recenter, duplicate, or create empty placeholders for count.
6. Include provenance/visibility notes for reconstructed regions; preserve masks where meaningful and supported.
7. Save as actual PSD through a compatible editor/library. Reopen the exact file in a compatible editor; inspect groups, layer count, visibility, dimensions and editability.
8. Export full-canvas transparent PNGs only as requested; verify alpha and alignment. Compare visible reassembly to approved reference.
9. Test import into the named target application when required and available; otherwise mark target compatibility `UNKNOWN`.

## Output specifications
Versioned PSD master, optional import PSD, layer hierarchy manifest, aligned transparent exports, preview composite, source hashes and validation record.

## Acceptance criteria and validation procedure
PSD opens in compatible editor; expected groups and distinct content layers are present; at least representative layers can be toggled/edited independently; all canvas registration and alpha are correct; reassembly matches approved art; provenance and target compatibility claims are evidenced.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
- **PSD writer emits flattened file:** stop; use a verified native editor/library or provide intermediate layers and blocker.
- **Editor cannot reopen:** preserve failed output separately for diagnosis, do not claim valid; return to assembly.
- **Layers shift on import:** verify per-layer offsets/profile/canvas and repeat a small safe fixture before rebuilding.
- **Target importer unknown:** do not infer compatibility; request app test or deliver the editor-verified master with limitation.

## Security requirements and privacy considerations
Do not overwrite originals, install editors/dependencies, upload artwork, or execute unknown converters. Apply shared security and approval gates.

## References
- [Layer naming and order](references/layer-naming-and-order.md)
- `../../../shared/SECURITY_POLICY.md`
- `../../../shared/CRAFTING_APP_POLICY.md`

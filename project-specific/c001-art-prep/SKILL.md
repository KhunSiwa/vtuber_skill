---
name: c001-art-prep
description: Read-only audit and preparation guidance for C001 VTuber artwork and image layers.
---

# C001 Art Preparation

## Goal
Assess whether the supplied C001 artwork is suitable for professional 2D VTuber layer separation and later rigging. Do not assume cropped reference images are production layers.

## Phase 1: read-only asset audit
1. Inventory all image and project files; report filenames, dimensions, formats, color modes, alpha-channel presence, file sizes, and duplicates.
2. Inspect the original character image and compare each supplied crop with it.
3. Classify assets: original flattened art, cropped reference, genuine independent transparent layer, expression reference, mouth overlay, documentation, or unknown.
4. Check alignment and canvas consistency. Note whether transparent pixels are real alpha or merely a painted background.
5. Identify crop contamination, missing occluded artwork, rough edges, mismatched line art, inconsistent scale, and facial-part placement problems.
6. Do not rename assets or move files during the audit.

## Known limitations of the starter pack
The included manifest identifies this as a `starter_reference_pack`. The parts are cropped reference images, not clean independent layers. Mouth images are illustrative overlays, not phoneme-calibrated sprites. The pack does not include a true Live2D rig, meshes/deformers, physics, head-turn views, true eye-blink drawings, or full-body motion frames.
Treat these as source-pack statements and verify image properties independently where possible.

## Phase 2: preparation plan
After the audit, create a prioritized report describing which layers need to be redrawn or separated. Typical targets include back hair, front hair, face/skin, eyebrows, eyes, eyelids, irises, mouth shapes, neck, torso/clothing, arms, and hands. Only list parts that are actually relevant to the character.
For areas hidden by hair, clothing, or limbs, identify required reconstruction rather than inventing missing artwork.

## Phase 3: edits
Do not perform image edits until the user approves a specific plan. Keep all generated or edited files outside `assets/original/`, preferably in a versioned output directory. Preserve canvas dimensions and alignment unless the user explicitly requests otherwise.

## Output
Write a factual audit to `project/reports/C001_ART_AUDIT.md`, an inventory to `project/audit/`, and a prioritized next-step plan. Clearly label visual judgments as judgments, not measured facts.

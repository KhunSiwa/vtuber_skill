# VTuber Skill Catalog

**Catalog status:** proposed canonical bundles, Phase 2.2. No bundle is claimed runtime-tested by this catalog.

| # | Skill ID | Owns | Inputs / outputs | Primary validation | Depends on |
|---:|---|---|---|---|---|
| 1 | `vtuber-research` | Source discovery, source review, evidence freshness, knowledge updates | Question → source-backed notes and open questions | Claim-to-source traceability; evidence labels | Security policy for external sources |
| 2 | `vtuber-project-planning` | Requirements, decisions, stage plan, approvals, risk and resource estimates | Brief → decision record, workflow, checkpoints | Scope, dependency, risk and approval review | Research |
| 3 | `vtuber-character-artwork` | Concept brief, turnaround/expression sheets, design consistency | Character brief/references → approved design package | Identity, proportions, views, rights/provenance | Research, planning |
| 4 | `vtuber-artwork-reconstruction` | Audit flattened/partial artwork, component analysis, hidden-area reconstruction provenance | Source images → separated components and reconstruction log | Reassembly, provenance, deformation coverage | Character artwork; extends existing `vtuber-2d-artwork-production` |
| 5 | `vtuber-psd-preparation` | Semantic layer hierarchy, naming, source/master/import documents | Layers/components → editor document and import variant | Layer count and editability inspection, alignment | Reconstruction |
| 6 | `vtuber-artwork-qa` | Image integrity, alpha, alignment, hidden coverage, PSD/package audit | Artwork/PSD → QA evidence and manifest | Visual reassembly plus structural checks | PSD preparation |
| 7 | `vtuber-live2d-production` | Cubism import, ArtMesh, deformers, parameters, physics, expressions, motion, export | Validated art/import PSD → Cubism model project | Native application reopen and motion review | PSD preparation, artwork QA; requires app for authoring/testing |
| 8 | `vtuber-2d-runtime` | Live2D/Inochi/generic 2D runtime selection, model load, controls, export compatibility | Runtime target + model → configuration and test record | Actual runtime load/control/capture | Live2D or other format-specific source |
| 9 | `vtuber-blender-character` | 3D geometry, topology, materials, armature/weights, facial shape authoring | Design/reference → Blender source model | Deformation/artifact review in Blender | Character artwork/design |
| 10 | `vtuber-vrm-production` | VRM version, metadata, humanoid, expressions, spring bones, animation/export | Blender model → versioned VRM | Validator plus compatible importer/runtime | Blender character |
| 11 | `vtuber-3d-runtime` | VRM runtime loading, controls, tracking maps, optimization | VRM + target runtime → runtime setup | Actual load and motion tests | VRM production |
| 12 | `vtuber-tracking` | Face/eye/lip/hand/body/mocap, calibration, mapping, latency, consent/privacy | Camera/sensor/audio + model → tracking profile | Live movement, latency, loss/recovery tests | 2D/3D runtime |
| 13 | `vtuber-web-integration` | WebGL viewers, browser tracking, interaction, permissions, deployment | Web model + site constraints → local/web integration | Browser/device/load/security tests | Runtime, security |
| 14 | `vtuber-studio-setup` | OBS scenes/sources, capture, overlays, audio routing, devices, rehearsal | Runtime/audio/stream specs → studio configuration | Local recording/playback, alpha/audio sync | Runtime, tracking |
| 15 | `vtuber-live-operations` | Platform setup, live checks, chat/moderation, automation and recovery | Platform credentials/config (never disclose) → runbook | Private rehearsal and platform-specific check | Studio setup, security |
| 16 | `vtuber-video-production` | Recording handoff, edit, VFX, captions, thumbnails, shorts, encode and publish | Media + rights metadata → exports and release record | Decode/playback, sync, specs and rights check | Studio setup |
| 17 | `vtuber-security-and-installation` | External app/asset/script assessment, approvals, install/removal plan | Candidate + environment → security/approval report | Evidence completeness; approval gate | Applies to every skill |
| 18 | `vtuber-quality-and-troubleshooting` | Cross-stage acceptance, performance, evidence and blocker routing | Failure or output → diagnosis, QA record, next action | Reproducible criteria and blocker format | Applies to every stage |

## Consolidation decisions

- Keep tracking subdomains in one skill with separate references: the inputs and calibration/privacy/latency concerns overlap, while a single workflow avoids contradictory mappings.
- Keep Live2D physics, expressions and animation within one Live2D production skill, with references by task. Native Cubism tooling and validation are shared.
- Keep the 3D pipeline split between Blender source authoring, VRM format/export, and runtime: they have distinct file formats and acceptance checks.
- Keep recording/editing/VFX/subtitle/thumbnail/shorts/publishing as one media-production workflow with specialist references; license and platform export checks are common.
- Existing personal `vtuber-2d-artwork-production` is prior art, not a second canonical whole-library replacement. Extend or link it deliberately in the implementation phase.

## Evidence caveat

The catalog is an architecture proposal informed by the verified Phase 1 research. It does not establish that all listed workflows are experimentally validated, that any application is installed, or that any skill loads in Claude Code or Antigravity.

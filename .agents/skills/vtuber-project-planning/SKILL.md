---
name: vtuber-project-planning
description: Turns a VTuber production brief into a staged, evidence-aware plan with format decisions, dependencies, resource estimates, approvals, checkpoints, and recovery paths.
---

# VTuber Project Planning

## Purpose
Define an executable, non-destructive production plan before committing to artwork, format, tools, installation, runtime, streaming, or publication choices.

## Trigger conditions
Invoke this skill when the request matches this scope: Turns a VTuber production brief into a staged, evidence-aware plan with format decisions, dependencies, resource estimates, approvals, checkpoints, and recovery paths.

## When to use / when not to use
Use at project start, when scope/format changes, or when a blocked stage needs alternatives. Do not use to assert a format is supported without current evidence, to replace technical research, or to perform unapproved edits/installations.

## Required inputs and prerequisites
Collect project goal, character type/design state, rights and references, existing assets, target 2D/3D format, runtime/stream targets, operating system/hardware, storage, schedule, budget, privacy needs, accessibility, and approval boundaries. Mark unknowns rather than inventing answers. Read relevant research and local safety instructions first.

## Required tools and method classification
Use existing project files, lightweight local inspection and current official docs. No installs/dependency changes by default. Research tool-specific unknowns with `vtuber-research`. Apply `SECURITY_POLICY.md` before external software/assets/services.

## Method classification
For every stage classify: A — AI alone can draft requirements, compare sourced options and organize a dependency graph; B — reviewed existing scripts/tools can validate inventories, hashes, dimensions and manifests; C — a named Crafting App is required when code cannot reliably author or verify a native visual document; D — human judgment is needed for design, quality, editorial or rights decisions; E — a real device/session is needed for camera, audio, tracking, stream or runtime behavior. Explain which criteria each method can and cannot establish.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Read the brief and constraints; create a read-only inventory of sources and existing outputs.
2. Separate desired outcome, deliverables, non-goals, acceptance criteria and approvals.
3. Record design/rights provenance and whether art is layered, flattened or incomplete.
4. Compare candidate pipelines: Live2D/Cubism, other 2D puppet, Blender/VRM, or web runtime. Verify exact versions/formats from current primary sources; retain undecided choices as open questions.
5. Draw a dependency graph from concept/art → asset preparation → model/rig → runtime/tracking → studio → recording/edit/publish or web.
6. For each stage document inputs, responsible method A–E, tools, outputs, acceptance criteria, evidence, privacy/security, estimated RAM/CPU/GPU/disk/network/time, and recovery path. Mark estimates as inferred unless measured.
7. Add gates for artwork rights, hidden-area/manual reconstruction, native editability, app approval, privacy/permissions, runtime/device rehearsal, license and publishing.
8. Version the plan and write the decision log. Preserve existing plans and source assets.
9. Review feasibility against hardware/storage, especially limited RAM and SSD; prefer sequential, local and lightweight workflows.
10. Report decisions, assumptions, blockers, approvals and next action. Do not start downstream production where a gate fails.

## Output specifications
A versioned project brief, dependency workflow, decision log, resource estimate, acceptance checklist, risk/open-question list and approval checkpoints. Use requested paths; do not overwrite sources.

## Acceptance criteria and validation procedure
- Scope and non-goals are explicit.
- Format/runtime choice has sourced evidence or remains undecided.
- Dependencies and gates are ordered correctly.
- Every stage includes measurable outputs and acceptance criteria.
- Methods are classified A–E with human/app/real-time needs explained.
- Resource estimates state hardware basis and uncertainty.
- Security, privacy, licensing and user approval are placed before relevant actions.
- Recovery steps preserve originals and prior versions.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
- **Unclear source ownership:** pause public/derivative work; request provenance/rights.
- **Format interoperability assumed:** create a compatibility research task and keep output format undecided.
- **Storage/RAM unknown:** inspect read-only and plan sequentially; do not install large tooling.
- **No app/device available:** prepare an app blocker and accept only offline/documentation stages.
- **Scope too broad:** split into versioned milestones with explicit criteria; do not claim end-to-end completion.

## Security requirements and privacy considerations
No destructive modification, installation, upload, account connection, permission grant or publication without explicit scoped authorization. Never put credentials in plans. Do not touch project-protected assets/backups/production unless the active request explicitly authorizes that exact task.

## References
- [Planning checklist](references/planning-checklist.md)
- [Decision record template](references/decision-record-template.md)
- Shared policies: `../../../shared/CRAFTING_APP_POLICY.md`, `../../../shared/SECURITY_POLICY.md`, `../../../shared/BLOCKER_REPORT_TEMPLATE.md`

---
name: vtuber-quality-and-troubleshooting
description: Applies evidence-based acceptance checks, performance review, issue severity, recovery steps, and blocker reports across VTuber production stages.
---

# VTuber Quality and Troubleshooting

## Purpose
Make stage quality measurable and route failures to the right upstream owner without hiding uncertainty or claiming partial work is complete.

## Trigger conditions
Invoke this skill when the request matches this scope: Applies evidence-based acceptance checks, performance review, issue severity, recovery steps, and blocker reports across VTuber production stages.

## When to use / when not to use
Use at each stage boundary, before handoff/release and when an issue occurs. Do not replace domain-specific QA, destructive recovery, or subjective human sign-off.

## Required inputs and prerequisites
Requested acceptance criteria, inputs/outputs, app/tool versions, logs, source hashes, known status, target hardware, repro steps, severity/impact and protected paths.

## Required tools and method classification
A: AI can categorize evidence and draft a diagnosis. B: existing validators/log parsers can check deterministic properties. C: native app/editor may be required to inspect/edit. D: human approves visual/artistic/editorial quality. E: physical/live testing may be necessary. Classify; never infer an unobserved result.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Reproduce the report from read-only evidence and identify last known good version.
2. Separate expected behavior, observed result and source/documentation claim.
3. Rank severity by impact on correctness, data loss, security, privacy, rights and release. Define priority and scope.
4. Check evidence: exact error, version, logs/path/hash, environment, reproducible steps; redact secrets and personal data.
5. Identify root cause as confirmed/suspected/unknown. Avoid premature certainty.
6. Select a reversible, minimal recovery path; preserve originals and create a new version before approved modifications.
7. Run only requested/authorized tests using existing tools. If app/device/permission is missing, write blocker and stop dependent claims.
8. Re-run acceptance on the changed output and report before/after evidence.
9. Update issue register and known limitations; route to upstream skill or human/app owner.

## Output specifications and acceptance criteria
QA matrix, severity issue list, evidence, diagnosis confidence, recovery plan, blocker when needed and completion status (`VERIFIED COMPLETE` only when all required criteria pass).

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
No reproduction: say unconfirmed, request smallest safe fixture/log. Multiple changes obscure cause: isolate one variable. Validation unavailable: mark blocked. Fix destroys source: stop, preserve evidence and restore only from verified backup under approval. Performance claim without measurements: mark inferred/unknown.

## Security requirements and privacy considerations
Redact keys, face/audio/chat personal data. Do not upload logs/media without consent. Stop on suspicious binaries, signature failure, unexpected network or security bypass request. Follow shared policies.

## References
- [Triage matrix](references/triage-matrix.md)
- `../../../shared/BLOCKER_REPORT_TEMPLATE.md`

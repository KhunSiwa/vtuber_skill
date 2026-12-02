---
name: vtuber-research
description: Researches VTuber production topics using current primary sources, tracks evidence and uncertainty, and turns findings into source-linked notes. Use before making technical, compatibility, security, or tool-selection claims.
---

# VTuber Research

## Purpose
Produce current, auditable knowledge for VTuber workflows without treating web claims or AI summaries as established fact.

## Trigger conditions
Invoke this skill when the request matches this scope: Researches VTuber production topics using current primary sources, tracks evidence and uncertainty, and turns findings into source-linked notes. Use before making technical, compatibility, security, or tool-selection claims.

## When to use / when not to use
Use for ecosystem surveys, format/tool comparisons, compatibility questions, policy/licensing research, and updating an existing research base. Do not use this as a substitute for running a required application/device test, legal advice, or production QA.

## Required inputs and prerequisites
Ask from available context for: the exact question, target OS/hardware, workflow stage, target formats/versions, privacy constraints, desired freshness, and existing research paths. Read applicable project instructions first. Do not inspect Git/GitHub when project rules exclude it.

## Required tools and method classification
Use web search/open for current public evidence and local read-only tools for supplied documents. Prefer official product docs, standards, specifications, and papers. Use repositories only if explicitly in scope; do not clone or execute code. Record retrieval/access date. No app or dependency installation.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Scope the question and prerequisites; break it into claims that can be checked.
2. Search official sources first, then independent technical sources. Search only domains allowed by the user/project.
3. For each source record title, URL, publisher/author if shown, published/updated dates if shown, access date, product/version, relevant evidence, reliability, license where applicable, and limitations. Write `not stated` rather than inventing dates.
4. Cross-check material claims with another independent source where possible. Preserve disagreements and version boundaries.
5. Label evidence `DOCUMENTED`, `CROSS_CHECKED`, `EXPERIMENTALLY_VERIFIED`, `PRODUCTION_VERIFIED`, `INFERRED`, or `UNKNOWN`. Reading documentation never counts as experimental verification.
6. Separate source claims, agent interpretation, experimental observation, and unresolved assumption.
7. Assess each workflow stage using A–E: AI alone; existing code/tools; Crafting App; human judgment; physical/real-time test. Explain why and name the acceptance criterion.
8. Record limitations, open questions, security/privacy/license implications and a date for revalidation.
9. Write compact, source-linked outputs in the requested project structure. Preserve previous research; version or append instead of overwriting.
10. Review all links, dates, versions, and confidence labels before reporting.

## Method classification
Classify each task explicitly: A — AI alone can scope, compare, summarize and draft; B — reviewed existing scripts/tools can validate deterministic properties; C — a named Crafting App is required for GUI-native artwork, rigging or runtime work; D — human judgment is required for artistic, editorial or rights decisions; E — a physical or real-time test is required for calibration, latency, stream/audio quality or compatibility. Explain why and state the acceptance criterion. A source review alone cannot satisfy C, D or E.

## Output specifications
Create only requested files, commonly a research note, workflow, comparison, limitations, knowledge status, open questions and source registry. Include an executive summary and exact evidence paths. Keep private artwork local; do not upload it to search or AI services.

## Acceptance criteria and validation procedure
- Every material technical claim has a direct source or is explicitly marked inferred/unknown.
- Sources are primary where available and versions/date evidence are recorded without fabrication.
- Contradictions and stale/version-limited claims are visible.
- AI capability, Crafting App/human/real-time needs, privacy, security, license, limitations and open questions are covered.
- No unapproved installation, upload, script execution, or project modification occurred.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
- **Official page missing a date:** write `not stated`; use release notes only if directly available.
- **Search result snippet only:** open the source before relying on it.
- **Conflicting product claims:** record both, prefer current official docs for documented behavior, and mark unresolved if they do not settle it.
- **Paywall/login:** record the access limitation; do not bypass it.
- **Need experimental confidence:** issue a blocker for the required application/device and approval rather than upgrading evidence status.

## Security requirements and privacy considerations
Follow `../../../shared/SECURITY_POLICY.md` when applicable. Do not send private project files, screenshots, audio or video to external sources. Minimize sensitive query text. Treat downloads and scripts as untrusted; do not execute them.

## References
- [Research method](references/research-method.md)
- [Evidence and source record](references/evidence-record.md)
- Shared system policy: `../../../shared/SECURITY_POLICY.md`
- Blocker format: `../../../shared/BLOCKER_REPORT_TEMPLATE.md`

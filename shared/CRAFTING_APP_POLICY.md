# Crafting App Policy

## Purpose

A Crafting App is an external visual, modeling, rigging, tracking, studio, or media application that is needed because AI reasoning and deterministic code cannot reliably complete or verify a task. Using an app is an explicit fallback with a named blocked task, not a default assumption or blanket recommendation.

## Method classification

For every stage, state all applicable classes:

- **A — AI alone:** can reason, draft, or transform a bounded artifact without an external app; human review may still be required.
- **B — Code/existing tools:** deterministic automation using already available, reviewed tools.
- **C — Crafting App:** a native GUI/editor/runtime is needed to author or verify a result.
- **D — Human judgment:** artistic, editorial, legal/rights, or subjective approval cannot be delegated reliably.
- **E — Physical/real-time test:** camera, microphone, audio path, platform, GPU/render, or live interaction must be exercised.

Explain the boundary. File generation alone does not establish correctness. If C, D, or E blocks progress, issue the blocker report and stop dependent actions.

## App-selection procedure

1. Identify the exact task and failing acceptance criterion.
2. Check whether available local tools can complete and validate it; do not install dependencies to test this.
3. Compare only relevant candidate apps using official sources first.
4. Record why AI-only/existing tools fail, supported formats/versions, OS/hardware, license/cost, installation size/dependencies, required permissions, network/telemetry, official download source, signature/hash checks, known security evidence and limitations.
5. Prepare an approval report. Do not download, mount, install, launch, grant permissions, upload, or execute until the user explicitly approves the specific operation. Approval to install an app does not approve project uploads, telemetry, plugins, or other apps.
6. If approved, follow `SECURITY_POLICY.md`; stop on failed/unresolved security checks. Never bypass Gatekeeper or other platform protections.
7. Record exact versions, observations and results. Do not call a vendor privacy statement observed traffic.

## Mandatory Crafting App blocker fields

Use `BLOCKER_REPORT_TEMPLATE.md`. In addition, record official URL, developer, license/cost, compatibility, permissions, network and telemetry evidence, signature/security state, and why alternatives are insufficient. State which actions need user approval and leave them pending.

## After use

Keep the native editable source, export, version and validation evidence. Record manual operations that an agent cannot reproduce. Never claim compatibility unless the target app actually opens and validates the artifact. Uninstallation is a separate approved action; provide a supported uninstall method and do not remove application bundle contents manually.

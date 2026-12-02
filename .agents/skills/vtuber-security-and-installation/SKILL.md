---
name: vtuber-security-and-installation
description: Assesses external VTuber applications, plugins, scripts, models, assets, dependencies, permissions, licenses, privacy and installation approval before any execution or install.
---

# VTuber Security and Installation

## Purpose
Apply a consistent evidence-based security gate to external tools and production assets without calling anything completely safe.

## Trigger conditions
Invoke this skill when the request matches this scope: Assesses external VTuber applications, plugins, scripts, models, assets, dependencies, permissions, licenses, privacy and installation approval before any execution or install.

## When to use / when not to use
Use before acquiring, mounting, installing, launching, executing, granting permissions, connecting an account, downloading plugins/models, uploading data or uninstalling software. Do not bypass OS security, use third-party mirrors without justification, or execute unverified code.

## Required inputs and prerequisites
Exact product/version/build, official source, OS/architecture, task need, cost/license, permissions, network needs, installation size/dependencies, privacy/data flow, alternatives and user approval scope.

## Required tools and method classification
A: AI can compile a risk/evidence report. B: existing local tools can hash/inspect signatures/metadata and review code. C: app/native tooling may be required for signature/install tests. D: user decides risk and scope. E: observed network behavior requires controlled runtime observation. Static review is not dynamic proof; no app install is performed by default.

## AI-only workflow
Use AI for bounded analysis, planning, drafting, and decision support described in the method classification above. State the evidence limits; do not treat generated files or recommendations as validated results.

## Automated workflow
Use only reviewed tools already available. Follow the ordered workflow above; automate deterministic checks and write versioned outputs. Do not install dependencies or execute unreviewed code.

## Crafting App fallback
When a native editor, modeler, runtime, or other application is required, identify the exact blocked operation and the app-specific reason. Use the blocker template and stop before download, installation, launch, permission grant, or upload unless the user has approved that exact action.

## Human and real-time checkpoints
Obtain human judgment for artistic, editorial, rights, or operational decisions. Perform physical/device/live tests for claims about camera, microphone, model motion, streaming, performance, or playback; document conditions and actual observations. Never simulate a pass.

## Workflow
1. Establish necessity and why existing tools/AI-only work cannot meet the acceptance criterion.
2. Verify the official source, publisher, release identity and supported OS/architecture. Avoid links from untrusted documents without opening/validating the domain.
3. Record exact URL/version/date/size/SHA-256 and compare official hash if available.
4. Inspect archive layout before extraction; verify publisher signature, Gatekeeper/notarization or platform-equivalent checks without bypass.
5. Review scripts/dependencies; identify network, subprocess, filesystem, credential, permission and persistence behavior. Use SBOM/static scanners only if already available.
6. Assess license, cost, support, telemetry disclosures, required permissions and data types. Distinguish vendor claims, source inference and observed behavior.
7. Produce installation approval report with alternatives and uninstall method. STOP before download/install/launch unless approval covers that exact step.
8. If approved, re-check downloaded bytes/signature/hash, install through supported method and leave platform security controls enabled.
9. After approval to launch, verify intended version and minimum function; observe network only with controlled, authorized methods and no sensitive data.
10. Document result, limitations, findings and safe removal method. Uninstall is a separate action requiring approval.

## Output specifications and acceptance criteria
Security assessment, evidence ledger, installation approval report, and (only after approval) verification record. No “safe” binary conclusion; report checks actually performed and remaining risk.

## Validation procedure
Apply the acceptance checks above to the actual output. Record the exact environment, tools/versions and evidence; label any unperformed check blocked or unverified.

## Common failures and troubleshooting
No official checksum → record computed hash as identity only. Signature rejected → stop and do not bypass. Publisher mismatch → stop. Virus scan clean → limited evidence only. Unknown telemetry → classify unknown. Disk/RAM insufficient → do not install; suggest alternatives or a capacity plan. App missing → report blocker, not install.

## Security requirements and privacy considerations
Follow `../../../shared/SECURITY_POLICY.md` and `../../../shared/CRAFTING_APP_POLICY.md`. Never upload private user data to scanning services. Never request credentials. Do not execute unknown binaries/scripts.

## References
- Shared [security policy](../../../shared/SECURITY_POLICY.md)
- [Crafting App policy](../../../shared/CRAFTING_APP_POLICY.md)
- [Approval blocker](../../../shared/BLOCKER_REPORT_TEMPLATE.md)
- [Security evidence ledger](references/security-evidence-ledger.md)

# Shared Security and Privacy Policy

Applies to all skill tasks involving apps, plugins, add-ons, scripts, models, fonts, assets, services, file transfers, cameras, microphones, recordings or credentials.

## Evidence labels

Separate **documented** vendor/release claims, **static analysis**, **dynamic analysis**, **observed network behavior**, **inferred** behavior and **unknowns**. A valid signature or clean scan supports only the specific check performed; it does not prove an application is completely safe.

## Source and file verification

1. Prefer an official vendor/developer domain or authenticated first-party distribution; verify spelling/redirects and exact product/build/OS architecture.
2. Record URL, version, retrieval time, file size and SHA-256 before opening/extracting. Compare hashes to a separately published official checksum when available; a locally computed hash establishes identity for later comparison, not authenticity by itself.
3. Inspect archives before extraction for traversal, absolute paths, links, collisions, oversized files and unexpected executables. Extract to a new isolated staging directory.
4. Check platform signatures and trust assessment where available (macOS: `codesign`, `spctl`, notarization ticket where applicable). Do not disable Gatekeeper, remove quarantine, or bypass warnings.
5. Malware scans are one signal. Do not upload private files to external scanning services. If external hash reputation lookup would expose even a hash or project identity, request approval first.

## Script and dependency review

- Read scripts before execution; identify network, subprocess, filesystem writes, credential access and persistence behavior.
- Prefer standard library and already available local tools. Do not install dependencies silently.
- Record dependency versions/source/license and check vulnerability status from reputable advisories where relevant. Generate SBOM only when a suitable existing tool is available; do not claim one otherwise.
- Use static analysis for source-level claims. Dynamic analysis occurs only in a controlled environment with approval and should not access real credentials or private artwork.
- Never execute unknown binaries or downloaded scripts as part of inspection.

## Network, telemetry and privacy

Classify network need as `none known`, `optional`, `required`, or `unknown`. Document destination/traffic only when actually observed under a controlled test; distinguish that from official privacy statements and source-code inference. Consider character artwork, webcam frames, microphone audio, screen recording, project files, account identifiers, crash reports and analytics as sensitive data. Local-first is the default. Do not upload user data or grant camera/microphone/screen/Full Disk Access permissions without explicit task-specific approval.

## License and rights

Record the source and license for software, models, fonts, plugins, music, images and generated content. Check commercial use, redistribution, attribution, modification, derivative work, and platform terms. Unknown rights block public release; do not infer license from free download or public visibility.

## Approval gates

Explicit approval is required before every application or dependency install, security permission grant, external upload, account connection, destructive modification, or publication unless the user already explicitly authorized that exact class and scope in the current project context. Approval for one application or file transfer does not extend to another. Preserve originals and create versioned outputs/backups before authorized edits.

## Incident response

On suspicious archive contents, unexpected network behavior, signature failure, hash mismatch, malware alert, credential exposure or security bypass request: stop the affected operation, preserve evidence read-only, do not launch/continue, report exact outputs and recommend a safe alternative. Never claim full safety.

#!/usr/bin/env python3
"""Read-only structural, reference, manifest, and checksum validation."""
from __future__ import annotations
import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "vtuber-research", "vtuber-project-planning", "vtuber-character-artwork",
    "vtuber-artwork-reconstruction", "vtuber-psd-preparation", "vtuber-artwork-qa",
    "vtuber-live2d-production", "vtuber-2d-runtime", "vtuber-blender-character",
    "vtuber-vrm-production", "vtuber-3d-runtime", "vtuber-tracking",
    "vtuber-web-integration", "vtuber-studio-setup", "vtuber-live-operations",
    "vtuber-video-production", "vtuber-security-and-installation",
    "vtuber-quality-and-troubleshooting",
}
POLICIES = {"SECURITY_POLICY.md", "CRAFTING_APP_POLICY.md", "BLOCKER_REPORT_TEMPLATE.md"}
LINK = re.compile(r"\[[^]]*\]\(([^)]+)\)")
errors: list[str] = []


def check_links(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    for target in LINK.findall(text):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        local = target.split("#", 1)[0]
        if local and not (path.parent / local).resolve().exists():
            errors.append(f"{path.relative_to(ROOT)}: unresolved link {target!r}")
    for target in re.findall(r"`((?:\.\./|references/)[^`]+\.md)`", text):
        if not (path.parent / target).resolve().exists():
            errors.append(f"{path.relative_to(ROOT)}: unresolved path {target!r}")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


skills_root = ROOT / ".agents/skills"
actual = {p.name for p in skills_root.iterdir() if p.is_dir()} if skills_root.is_dir() else set()
if actual != EXPECTED:
    errors.append(f"canonical skill set differs: missing={sorted(EXPECTED-actual)} extra={sorted(actual-EXPECTED)}")
for name in sorted(EXPECTED):
    folder = skills_root / name
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        errors.append(f"{name}: SKILL.md missing")
        continue
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---\n") or len(text.split("---", 2)) != 3:
        errors.append(f"{name}: malformed frontmatter")
        continue
    frontmatter = text.split("---", 2)[1]
    n = re.search(r"(?m)^name:\s*([^\s#]+)\s*$", frontmatter)
    d = re.search(r"(?m)^description:\s*(\S.+)$", frontmatter)
    if not n or n.group(1) != name:
        errors.append(f"{name}: frontmatter name missing or differs from folder")
    if not d:
        errors.append(f"{name}: frontmatter description missing")
    for md in folder.rglob("*.md"):
        check_links(md)

project_specific = ROOT / "project-specific"
expected_specific = {"c001-safe-workflow", "c001-art-prep"}
actual_specific = {p.name for p in project_specific.iterdir() if p.is_dir()} if project_specific.is_dir() else set()
if actual_specific != expected_specific:
    errors.append(f"project-specific skills differ: missing={sorted(expected_specific-actual_specific)} extra={sorted(actual_specific-expected_specific)}")
for name in sorted(expected_specific):
    if not (project_specific / name / "SKILL.md").is_file():
        errors.append(f"project-specific/{name}/SKILL.md missing")

for filename in POLICIES:
    if not (ROOT / "shared" / filename).is_file():
        errors.append(f"shared/{filename} missing")
for agent in ("codex", "claude", "antigravity"):
    if not (ROOT / "adapters" / agent / "README.md").is_file():
        errors.append(f"adapters/{agent}/README.md missing")

for base in (ROOT / "shared", ROOT / "adapters", ROOT / "docs", ROOT / "project-specific"):
    for md in base.rglob("*.md"):
        check_links(md)
for md in (ROOT / "README.md", ROOT / "INSTALLATION_GUIDE.md", ROOT / "SECURITY_AUDIT.md", ROOT / "VALIDATION_REPORT.md"):
    if md.exists():
        check_links(md)

manifest = ROOT / "SKILL_MANIFEST.csv"
if manifest.is_file():
    with manifest.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if {r.get("skill") for r in rows} != EXPECTED or len(rows) != len(EXPECTED):
        errors.append("SKILL_MANIFEST.csv does not contain exactly the 18 canonical skills")
else:
    errors.append("SKILL_MANIFEST.csv missing")

sums = ROOT / "SHA256SUMS"
if sums.is_file():
    listed: dict[str, str] = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not m:
            errors.append(f"SHA256SUMS malformed line: {line[:100]}")
            continue
        digest, relative = m.groups()
        if relative in listed:
            errors.append(f"SHA256SUMS duplicate path: {relative}")
        listed[relative] = digest
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"SHA256SUMS path missing: {relative}")
        elif sha256(path) != digest:
            errors.append(f"SHA256 mismatch: {relative}")
    expected_files = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p != sums and ".git" not in p.parts}
    if set(listed) != expected_files:
        errors.append(f"SHA256SUMS file set differs: unlisted={sorted(expected_files-set(listed))} extra={sorted(set(listed)-expected_files)}")
else:
    errors.append("SHA256SUMS missing")

# Repository package must not contain artwork, models, archives, environment files, or symlinks.
for path in ROOT.rglob("*"):
    if ".git" in path.parts:
        continue
    if path.is_symlink():
        errors.append(f"symbolic link found: {path.relative_to(ROOT)}")
    if path.is_file() and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".psd", ".kra", ".ora", ".moc3", ".aom", ".zip", ".dmg"}:
        errors.append(f"unexpected binary/artwork/archive: {path.relative_to(ROOT)}")

if errors:
    print("FAIL")
    print("\n".join(f"- {e}" for e in errors))
    raise SystemExit(1)
file_count = sum(1 for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts)
print(f"PASS: {len(EXPECTED)} canonical skills, 2 isolated project-specific skills, shared policies, references, manifest, checksums, and {file_count} files")
print("NOTE: Structural validation only; it does not test discovery or execution inside Antigravity, Codex, or Claude Code.")

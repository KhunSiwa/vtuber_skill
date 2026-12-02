# Skill Dependency Map

## Main production paths

```text
vtuber-research
  └─ vtuber-project-planning
      ├─ vtuber-character-artwork
      │   └─ vtuber-artwork-reconstruction
      │       └─ vtuber-psd-preparation
      │           └─ vtuber-artwork-qa
      │               └─ vtuber-live2d-production
      │                   └─ vtuber-2d-runtime
      └─ vtuber-blender-character
          └─ vtuber-vrm-production
              └─ vtuber-3d-runtime

2D runtime or 3D runtime
  └─ vtuber-tracking
      └─ vtuber-studio-setup
          ├─ vtuber-live-operations
          └─ vtuber-video-production

Runtime + web requirements
  └─ vtuber-web-integration
```

`vtuber-security-and-installation` is a cross-cutting gate before acquiring, installing, running, uploading, or granting access to external applications, plugins, scripts, models, services, or assets. `vtuber-quality-and-troubleshooting` runs at every stage exit and whenever a criterion fails. It does not replace each skill’s domain-specific acceptance criteria.

## Checkpoints and recovery

1. **Plan gate:** unresolved target format, licensing/ownership, scope, or approvals → return to planning; do not assume Live2D, VRM, runtime, or publication rights.
2. **Artwork gate:** missing component provenance, visible seams, missing occluded content, or flatten-only source → pause downstream rigging; document manual artwork work and preserve source.
3. **Format gate:** PSD opens but layers are not independently editable, or target importer rejects the file → return to PSD prep; do not claim compatibility from extension alone.
4. **Model gate:** native project cannot reopen or deformation/physics/expression behavior is unreviewed → mark blocked/needs application, never “rig-ready.”
5. **Runtime/tracking gate:** no compatible runtime/device or no live test → mark unverified; proceed only with a clearly scoped offline/documentation task.
6. **Studio gate:** no local recording/playback and sync review → do not mark stream-ready.
7. **Publishing gate:** unresolved rights/platform specs/privacy → stop before publication.

Every recovery path retains prior versions and creates new outputs in a versioned location. Source artwork, backups, credentials and production assets must not be overwritten or uploaded as a troubleshooting shortcut.

## Resource planning fields

For each planned stage estimate disk space, memory, CPU/GPU, network access and elapsed time. If measured values are unavailable, label estimates as `INFERRED` and provide a lightweight sequential alternative. The target MacBook Pro M2 with 8 GB RAM and limited SSD is a constraint, not proof that a particular application or project will run adequately.

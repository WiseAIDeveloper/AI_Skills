---
name: ekyc-rhel-host-prep
description: Diagnose and prepare RHEL container hosts for eKYC, including Podman storage migration, Docker data-root checks, NVIDIA drivers, Container Toolkit, and CDI. Use for explicitly requested host preparation or a confirmed host prerequisite failure.
---

# eKYC RHEL Host Preparation

## Inspect

- Confirm target, RHEL version, engine/provider, rootless/rootful user, active storage/runtime settings, fault evidence, and requested repair.
- Start with read-only inspection.
- Use a project-supplied connection wrapper or existing authorized SSH connection; none is bundled.
- Verify wrapper arguments/workdir and read target-project guidance; never expose credential profiles.
- Read only the relevant reference:
  - [Container storage](references/container-storage.md): capacity, migration, database mismatch, rollback.
  - [NVIDIA runtime](references/nvidia-runtime.md): driver compatibility, Docker runtime, Podman CDI, reboot, validation.

## Repair Boundaries

- Reuse existing authorization; resolve only missing scope before host changes.
- Cover the exact target/change, affected workloads, downtime, verified backups, rollback, and post-change checks.
- Application deployment permission alone does not cover storage switches, package/repository changes, daemon restarts, or reboot.
- Stop if workloads cannot be quiesced, backups cannot be verified, or broader authorization is needed.
- Preserve old stores and configuration; an empty container list does not authorize a reset.
- Do not use destructive cleanup to make a repair pass.

## Validate and Handoff

- Verify host and affected workload behavior after repair.
- Report changes, validation evidence, and rollback paths.
- Hand remaining application deployment to `ekyc-stack-deploy` when available; otherwise describe the remaining work.
- Diagnose host faults independently of the sibling skill.

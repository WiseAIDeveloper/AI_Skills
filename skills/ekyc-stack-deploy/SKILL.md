---
name: ekyc-stack-deploy
description: Inspect, deploy, and validate WiseAI eKYC application stacks using Docker or Podman, including Compose, registry migration, encrypted images, licensing, and application health checks. Use for application deployment; host storage and GPU driver repairs belong to host preparation.
---

# eKYC Stack Deploy

## Scope and Access

- Confirm target host/profile, deployment directory, Compose files/project, engine/provider, rootless/rootful identity, and requested change.
- Resolve Docker-compatible Podman wrappers; use one engine and privilege context throughout.
- Never mutate a default host when the target is missing.
- Read [remote access](references/remote-access.md) before connecting; use a project wrapper or existing authorized SSH connection.
- If target/access is missing, inspect local artifacts and request the missing input before remote work.
- Keep inspection requests read-only; reuse authorization for specified application deployment changes.
- Resolve additional scope before storage migration, driver installation, reboot, or unrelated license replacement.
- Protect credential profiles, resolved secret-bearing Compose output, keys, licenses, and private API payloads; report selected metadata and sanitized logs.
- Back up affected files/configuration before replacement; record prior images and restoration steps.

## Deploy and Validate

- Read [Compose and registry](references/compose-and-registry.md) for services, storage, image identities, and pull diagnostics.
- Derive current versions and service names from the target; treat historical values as examples.
- For encrypted startup/license failures, read [encrypted images and licensing](references/encrypted-images-and-licensing.md); verify image identity before changing keys.
- For confirmed host storage/GPU faults, use `ekyc-rhel-host-prep` if available; otherwise report the diagnosis and required host work.
- Keep driver installation and storage migration outside automatic deployment fallback.
- Within authorized scope, pull intended images, verify digests, and deploy affected services with the detected Compose provider.
- Poll existing operations; avoid duplicate pulls/recreates and stop retries that require new evidence or broader changes.
- Read [deployment validation](references/deployment-validation.md) for service, license, GPU, route, and business-flow checks.
- Verify downloaded healthcheck artifacts before execution.

## Report

- Include target, engine/context, affected services, image digests, backups, changes, validation evidence, and unresolved failures.
- Write remote operational notes only when requested or already agreed; otherwise return the summary directly.

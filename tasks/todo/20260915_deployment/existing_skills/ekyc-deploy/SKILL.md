---
name: ekyc-deploy
description: Operate, deploy, repair, and validate the WiseAI EKYC AI engine on remote hosts using Docker or Podman and this repo's connect scripts. Use for lhdnapp/mydigi tasks involving docker-compose.yml, registry migration to wiseconsole-office.wiseai.tech, image pulls, container storage free-space checks, Podman storage relocation, NVIDIA Docker/CDI/GPU fixes, encrypted image host identity fixes, docker compose up, service healthchecks, or the EKYC healthcheck_data.zip script.
---

# EKYC Deploy

## Ground Rules

Use `connect.ps1` from Windows PowerShell for remote work. Select hosts with profiles such as `-Profile lhdnapp1`, `-Profile lhdnapp2`, or `-Profile mydigi1`; these load matching `env/.env.<profile>` files. Do not read or print `.env*` files unless the user explicitly authorizes secrets handling.

Default to `lhdnapp1` for deployment and `lhdnapp2` as the reference host when the user does not specify otherwise. If the user names a profile, target that profile. The connect scripts automatically start remote commands in `/home/onprem/latest/ai`; only add explicit `cd` when using `-NoCd`, another SSH path, or a command that must run elsewhere.

Back up before changing remote state. Preserve old compose files and container storage directories; do not remove backups unless the user explicitly asks.

## Reference Map

Read only the reference needed for the task:

- `references/remote-access.md`: connection patterns, quoting pitfalls, and safe command structure.
- `references/compose-and-registry.md`: compose inspection, registry migration, image tags, and pull verification.
- `references/podman-storage.md`: moving Podman graphroot from `/var/lib/containers/storage` to `/home/podman`.
- `references/gpu-cdi.md`: NVIDIA driver package selection, NVIDIA Container Toolkit, CDI generation, and GPU service startup failures.
- `references/deploy-and-healthcheck.md`: `docker compose up`, encrypted image host identity handling, service validation, face tamper healthcheck, and `healthcheck_data.zip`.

## Workflow

1. Inspect current state:
   - Confirm host, workdir, compose services, running containers, container engine, disk usage, and relevant image tags.
   - Read `references/remote-access.md` and `references/compose-and-registry.md`.

2. Prepare storage and images:
   - Before large EKYC pulls, confirm the active container storage filesystem has at least 100 GB free. Check `/`, `/var/lib/docker`, `/var/lib/containers`, and any custom Docker data-root or Podman graphroot.
   - If `/` is tight or pulls fail with `no space left on device`, read `references/podman-storage.md` before pulling again. On Docker hosts, do not assume `/home` helps unless it is a separate filesystem or Docker data-root is moved there.
   - Pull with `docker compose pull`; for one slow or newly pushed image, pull it directly with the host engine (`docker pull <image>` or `podman pull <image>`) and poll instead of starting duplicate pulls.
   - If encrypted image tags were rebuilt and pushed under the same tag, explicitly repull the relevant image before diagnosing key or machine-signature failures. `docker compose up --force-recreate` can still reuse the old local image.

3. Deploy:
   - Run `docker compose up -d`.
   - If a service fails with `unknown or invalid runtime name: nvidia` on Docker, verify `nvidia-container-toolkit` is installed and run `nvidia-ctk runtime configure --runtime=docker`, then restart Docker.
   - If GPU services fail on `nvidia.com/gpu=all`, read `references/gpu-cdi.md`.
   - If NVIDIA driver installation is needed first, follow the RHEL 9 A40 open-DKMS path in `references/gpu-cdi.md` and handle EPEL mirror pinning before retrying failed DKMS installs.

4. Validate:
   - Check `docker compose ps`, recent logs, GPU initialization, HTTP health endpoints, and the EKYC healthcheck package.
   - If HTTP checks return `License check failed`, read `references/deploy-and-healthcheck.md` and verify the local runtime license files and mounts before debugging the API flow.
   - For encrypted images failing decryption, `InvalidSignature`, or `no matching machine signature found`, first verify the image was freshly pulled, then read `references/deploy-and-healthcheck.md` before retrying.
   - Read `references/deploy-and-healthcheck.md`.

5. Record:
   - Add a concise remote note under `/home/onprem/latest/ai/` with commands run, backups, fixes, final service status, disk usage, and healthcheck results.
   - Keep local summary updates in `report.md` when the user asks for a report.

## Known Good Deployment

The previously validated lhdnapp1 deployment used these compose images:

- `wiseconsole-office.wiseai.tech/fastapi_ekyc:1.10.3`
- `wiseconsole-office.wiseai.tech/ai:1.9.1`
- `wiseconsole-office.wiseai.tech/fr_zmq_engine:2.0-cuda11-a40`
- `wiseconsole-office.wiseai.tech/rabbitmq:wiseai-version`
- `wiseconsole-office.wiseai.tech/face-tamper-inference:latest`

Expected healthcheck response versions:

- `ekyc-engine-manager`: `2.11.1`
- `ai_server`: `1.9.1`
- `ekyc_service`: `1.10.3`
- `rabbitmq`: `wiseai-version`
- `fr_zmq_server`: `1.1.1`
- `fr_server`: `1.0.0`

# NVIDIA Runtime

## Diagnose the layer

- Inspect OS/architecture, GPU model, running kernel, installed driver/toolkit versions, `nvidia-smi -L`, and effective container engine/context.
- For Podman inspect CDI search paths, `nvidia-ctk cdi list`, and applicable refresh services.
- For Docker inspect daemon runtime registration and the actual Compose GPU request.
- Use installed-version help and current official vendor documentation before package/runtime changes; historical commands below are not a current compatibility guarantee.
- Host `nvidia-smi` failure: investigate driver/kernel/device readiness before container configuration.
- Docker `unknown or invalid runtime name: nvidia`: verify Toolkit and Docker runtime configuration; Podman CDI generation alone does not register a Docker runtime.
- Podman `unresolvable CDI devices nvidia.com/gpu=all`: verify the driver works and a current CDI specification exposes the requested device; Docker runtime configuration alone does not repair Podman CDI.

## Driver preparation

- Before driver installation, verify:
  - OS release/architecture, GPU support, and driver branch.
  - Running/next-boot kernels, matching build packages, and DKMS prerequisites.
  - Secure Boot and module-signing requirements.
  - Repository access and package provenance.
  - Previous-driver recovery and console/reconnection access.
  - Authorized maintenance/reboot window.
- Keep package/configuration inventories and a bootable rollback kernel/driver arrangement.
- Do not switch repositories or driver branches on a speculative retry.
- Historical RHEL 9 A40 options used the `nvidia-driver:open-dkms` stream with `nvidia-open`, or compute-only `nvidia-driver-cuda` plus `kmod-nvidia-open-dkms`.
- Verify current vendor support and package availability before using either.
- A missing `dkms >= 3.1.8` required an approved EPEL source in that environment; do not blindly enable EPEL on every host.
- A regional EPEL redirect once returned proxy `403 CustomURLBlocked`.
- Approved direct `dl.fedoraproject.org` access worked.
- Diagnose current policy and back up repository configuration before an authorized mirror adjustment.
- Historical direct paths were `https://dl.fedoraproject.org/pub/epel/epel-release-latest-9.noarch.rpm` and `https://dl.fedoraproject.org/pub/epel/9/Everything/x86_64/`.
- Verify source/signatures and do not bypass access controls.
- If an external allowlist contains `mirrors.fedoraproject.orgs`, confirm the intended hostname `mirrors.fedoraproject.org`; no `whitelist.md` is bundled or required.

## Container Toolkit and engine-specific repair

- After authorization, install the approved Toolkit packages if absent.
- Imported package names were `nvidia-container-toolkit`, `libnvidia-container-tools`, and `libnvidia-container1`; verify the target repositories first.
- For Docker, preserve daemon configuration before the applicable `nvidia-ctk runtime configure --runtime=docker` operation.
- Review its changes, restart Docker only within agreed downtime, then verify runtime registration and GPU access with an approved image.
- Preserve a restoration path to the previous daemon configuration.
- For Podman, back up existing CDI configuration, then use the installed Toolkit's supported CDI generation/refresh mechanism.
- Check `/etc/cdi` and `/var/run/cdi` for stale/duplicate specs, and `nvidia-cdi-refresh.path`/`.service` where provided.
- Installation may not generate a usable spec automatically.
- Verify listed device identifiers (`nvidia.com/gpu=all`, per-device indexes/UUIDs) match current hardware.
- Do not copy an old GPU UUID.
- After an authorized reboot, reconnect and verify the running kernel, loaded driver, `nvidia-smi`, Toolkit/CDI or Docker runtime, and affected application GPU initialization.
- Diagnostic containers also require the run scope.
- If validation fails, use the prearranged rollback; do not loop through driver installs.
- Report functional evidence separately from version strings.

## Historical observations

- Imported 2026-09-15; original observation date unknown.
- Reported lhdnapp1 values:
  - GPU: A40; UUID `GPU-4372b973-0271-f1da-ff66-a7a921f26535`.
  - NVIDIA-SMI/KMD: `610.43.02`; CUDA UMD: `13.3`.
  - DKMS: `nvidia/610.43.02`; kernel: `5.14.0-687.15.1.el9_8.x86_64`.
- These unverified historical strings are not required or currently recommended versions.

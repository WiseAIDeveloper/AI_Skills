# GPU CDI

Use this when GPU-backed services fail to start or Podman reports unresolved CDI devices.

## Failure Signature

```text
setting up CDI devices: unresolvable CDI devices nvidia.com/gpu=all
```

This means the compose file requests:

```yaml
devices:
  - nvidia.com/gpu=all
```

but Podman cannot find a matching CDI spec.

## Inspect Driver and Toolkit

```powershell
.\connect.ps1 -Profile lhdnapp1 'nvidia-smi -L; command -v nvidia-ctk || true; ls -l /etc/cdi /var/run/cdi 2>/dev/null || true; nvidia-ctk cdi list 2>&1 || true'
```

Working CDI should list:

- `nvidia.com/gpu=0`
- `nvidia.com/gpu=<GPU UUID>`
- `nvidia.com/gpu=all`

The validated lhdnapp1 GPU UUID was `GPU-4372b973-0271-f1da-ff66-a7a921f26535`.

## Install NVIDIA Driver on RHEL 9

For RHEL 9.8 hosts with NVIDIA A40 GPUs, use NVIDIA's RHEL 9 x86_64 Data Center Driver RPM packages from the NVIDIA/CUDA repository. Prefer the open kernel module path for A40, because A40 is Ampere and NVIDIA recommends open GPU kernel modules for Turing and newer GPUs.

Recommended full driver package path:

```powershell
.\connect.ps1 -Profile lhdnapp1 'sudo dnf module enable -y nvidia-driver:open-dkms; sudo dnf install -y nvidia-open'
```

For a headless compute-only host, use the smaller package set:

```powershell
.\connect.ps1 -Profile lhdnapp1 'sudo dnf module enable -y nvidia-driver:open-dkms; sudo dnf install -y nvidia-driver-cuda kmod-nvidia-open-dkms'
```

If installation fails with a missing `dkms >= 3.1.8` dependency, the enabled RHEL and NVIDIA repos do not provide the needed DKMS package. Enable or whitelist EPEL, then install DKMS before retrying:

```powershell
.\connect.ps1 -Profile lhdnapp1 'sudo dnf install -y https://dl.fedoraproject.org/pub/epel/epel-release-latest-9.noarch.rpm; sudo dnf install -y dkms'
```

In this project section, regional EPEL mirror redirects were blocked by the whitelist/proxy. `download.fedoraproject.org` redirected to a regional mirror and failed with a proxy `403 CustomURLBlocked`. The direct `dl.fedoraproject.org` EPEL path worked. Pin EPEL away from metalink redirects before retrying DKMS-dependent installs:

```powershell
.\connect.ps1 -Profile lhdnapp1 'dnf config-manager --save --setopt=epel.baseurl=https://dl.fedoraproject.org/pub/epel/9/Everything/x86_64/ --setopt=epel.metalink= --setopt=epel.enabled=1 --setopt=epel-cisco-openh264.enabled=0 && dnf clean metadata --enablerepo=epel && dnf list --showduplicates dkms --enablerepo=epel'
```

Also check `whitelist.md` for the typo `mirrors.fedoraproject.orgs`; the intended host is `mirrors.fedoraproject.org`.

Before retrying the driver install, confirm the running kernel has matching build packages:

```powershell
.\connect.ps1 -Profile lhdnapp1 'uname -r; rpm -q kernel-devel-$(uname -r) kernel-headers dkms'
```

After the driver install, reboot and verify:

```powershell
.\connect.ps1 -Profile lhdnapp1 'sudo reboot'
.\connect.ps1 -Profile lhdnapp1 'nvidia-smi; rpm -qa | egrep "nvidia|cuda|dkms" | sort'
```

Validated post-reboot state from this project section:

```text
NVIDIA-SMI 610.43.02
KMD Version: 610.43.02
CUDA UMD Version: 13.3
GPU: NVIDIA A40
Kernel driver in use: nvidia
DKMS: nvidia/610.43.02 installed for 5.14.0-687.15.1.el9_8.x86_64
```

## Install Toolkit

If `nvidia-smi` sees the GPU but `nvidia-ctk` is missing and repos are available:

```powershell
.\connect.ps1 -Profile lhdnapp1 'dnf install -y nvidia-container-toolkit libnvidia-container-tools libnvidia-container1'
```

The package install should generate `/var/run/cdi/nvidia.yaml`. Verify:

```powershell
.\connect.ps1 -Profile lhdnapp1 'nvidia-ctk --version; nvidia-ctk cdi list'
```

Check refresh units:

```powershell
.\connect.ps1 -Profile lhdnapp1 'systemctl is-enabled nvidia-cdi-refresh.path nvidia-cdi-refresh.service 2>&1 || true; systemctl is-active nvidia-cdi-refresh.path nvidia-cdi-refresh.service 2>&1 || true'
```

## Validate GPU Startup

After `docker compose up -d`, check logs:

```powershell
.\connect.ps1 -Profile lhdnapp1 'cd /home/onprem/latest/ai && docker compose logs --tail=80 ai_service face-tamper-inference fr_zmq'
```

Expected clues:

- `ai_server`: `Face Detection using gpu` or TensorFlow created a GPU device.
- `face_tamper_inference`: CUDA banner, `Using device: cuda:0`, Uvicorn startup.
- `fr_zmq_server`: worker creation and `FR_PORT` logs.

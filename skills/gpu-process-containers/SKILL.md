---
name: gpu-process-containers
description: Show NVIDIA GPU processes with their Docker container names on a Linux host. Use when asked which container owns an nvidia-smi PID, what is using GPU memory, or how to include host graphics and CUDA processes in the same report.
---

# GPU Process Containers

- Run [scripts/gpu-process-containers.sh](scripts/gpu-process-containers.sh) on the Linux host that owns the GPUs so the PIDs match the host's `/proc`. Resolve the script path relative to this skill's real path if installed through a symlink.
- Tell the user which host you are checking and that the report includes graphics and compute processes. Use the current host when the request specifies no other host.
- Report GPU index, host PID, process type, process name, GPU memory, and Docker container name. Keep a row for each GPU on which a PID appears. Show the script output verbatim if the user asks for raw results.
- Interpret `host` as a readable cgroup without a recognized Docker cgroup path. `unknown` means the cgroup could not be read or a Docker container name could not be resolved. If needed, confirm a match with `docker top <container> -eo pid,comm` on the same host.

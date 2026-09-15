# Deploy and Healthcheck

## Deploy

Run from the remote deployment directory:

```powershell
.\connect.ps1 -Profile lhdnapp1 'docker compose up -d'
```

Expected containers:

- `ekyc_service`
- `ai_server`
- `fr_zmq_server`
- `rabbitmq`
- `face_tamper_inference`

Verify:

```powershell
.\connect.ps1 -Profile lhdnapp1 'docker compose ps && docker compose logs --tail=80'
```

## Encrypted Image Host Identity

Encrypted EKYC images may derive their machine signature from host identity values such as hostname and CPU. Docker containers see the host CPU, but Docker-generated hostnames, machine IDs, and MAC addresses are different by default. A signature failure can look like:

```text
Decryption failed: no matching machine signature found (tried MAC address, hostname, machine-id)
```

If the encrypted image tag was rebuilt and pushed under the same tag, repull it before debugging host identity or keys. `docker compose up --force-recreate` can recreate containers from the old local image. A stale encrypted image with a new key can fail as:

```text
cryptography.exceptions.InvalidSignature: Signature did not match digest.
FileNotFoundError: [Errno 2] No such file or directory: './decryption.py'
```

First compare host and container identity without printing key contents:

```powershell
.\connect.ps1 -Profile mydigi1 'hostname; cat /etc/machine-id 2>/dev/null || true; grep -m1 "model name" /proc/cpuinfo || true'
.\connect.ps1 -Profile mydigi1 'sudo docker run --rm --entrypoint /bin/sh wiseconsole-office.wiseai.tech/fastapi_ekyc:1.12.20.tmc.mydigi.encrypted -c "hostname; cat /etc/machine-id 2>/dev/null || true; grep -m1 \"model name\" /proc/cpuinfo || true"'
```

If hostname mismatch is suspected, mount the host hostname files into the encrypted service, preserving its existing volumes:

```yaml
volumes:
  - /etc/hostname:/etc/hostname:ro
  - /etc/hosts:/etc/hosts:ro
```

Mounting `/etc/hostname` changes the file content but not the kernel hostname returned by `hostname` or `gethostname()`. If the image checks hostname, also set the Compose service hostname to the real host value:

```yaml
hostname: mydigi-1-44fsy9473y38n38mjpjh
```

If the image also checks machine ID, add:

```yaml
volumes:
  - /etc/machine-id:/etc/machine-id:ro
```

Verify the effective Compose service identity without printing secrets:

```powershell
.\connect.ps1 -Profile mydigi1 'sudo docker compose run --rm --no-deps --entrypoint /bin/sh fastapi_app_a -c "hostname; sha256sum /etc/machine-id /etc/hostname /etc/hosts"'
```

For per-target encrypted keys delivered as JSON such as `{"keys":[{"target":"target_1","wrapped_key":"..."}]}`, use the `wrapped_key` value for the matching machine target as the Compose environment value:

```yaml
environment:
  - KEY=<wrapped_key>
```

Do not put the whole JSON payload in `KEY` unless the image explicitly expects that format.

Do not print or copy the contents of `decryptKey.key`. To inspect whether startup files exist inside the image, check only names, paths, sizes, and modes.

Known FastAPI image file check:

```powershell
.\connect.ps1 -Profile mydigi1 'sudo docker run --rm --entrypoint /bin/sh wiseconsole-office.wiseai.tech/fastapi_ekyc:1.12.20.tmc.mydigi.encrypted -c "pwd; find / -xdev \\( -name run.sh -o -name decryptKey.key -o -name decryption.py \\) -printf \"%p %s bytes %m\\n\" 2>/dev/null | sort"'
```

Expected files may include:

```text
/api_ekyc/run.sh
/api_ekyc/decryptKey.key
/api_ekyc/decryption.py
```

If the error changes from signature mismatch to missing `run.sh` or `decryptKey.key`, the host identity problem has likely moved forward and the remaining failure is in the image decrypt/startup flow or working directory. Force recreation alone may not fix that:

```powershell
.\connect.ps1 -Profile mydigi1 'sudo docker compose up -d --force-recreate fastapi_app_a'
```

When validating only `fastapi_app_a`, do not assume `http://127.0.0.1:8100` on the host will respond. In the full stack, Traefik normally owns the host-facing route. For fastapi-only tests, use `docker compose ps` and logs first; inspect container listening ports if needed.

## Local License Install

Some FastAPI deployments run in local-license mode. In that mode the app reads runtime license files from the host path mounted into the container, not from the repo-local license staging folder.

Runtime path:

```text
/opt/ekyc/license/
```

Expected files:

```text
/opt/ekyc/license/day_tracking.enc
/opt/ekyc/license/expiry.enc
```

Repo evidence:

- `utils/server_utils.py` hard-codes `LICENSE_DIR = "/opt/ekyc/license"`.
- `license/copy_to_opt.py` defaults its copy destination to `/opt/ekyc/license`.
- `license/generate_license.py` writes generated encrypted files into a local output folder first, usually `license/output` when run from the `license/` directory.

For the mydigi TMC L40 4-GPU deployment, download the runtime license files from:

```text
https://wiseconsole-stg.wiseai.tech/download/deployment/deployment-tools/ekyc-engine-compose/mydid_tmc_l40_4gpu/license/day_tracking.enc
https://wiseconsole-stg.wiseai.tech/download/deployment/deployment-tools/ekyc-engine-compose/mydid_tmc_l40_4gpu/license/expiry.enc
```

Install on the host without printing file contents:

```powershell
.\connect.ps1 -Profile mydigi1 -NoCd -- 'sudo mkdir -p /opt/ekyc/license'
.\connect.ps1 -Profile mydigi1 -NoCd -- 'sudo wget -qO /opt/ekyc/license/day_tracking.enc https://wiseconsole-stg.wiseai.tech/download/deployment/deployment-tools/ekyc-engine-compose/mydid_tmc_l40_4gpu/license/day_tracking.enc'
.\connect.ps1 -Profile mydigi1 -NoCd -- 'sudo wget -qO /opt/ekyc/license/expiry.enc https://wiseconsole-stg.wiseai.tech/download/deployment/deployment-tools/ekyc-engine-compose/mydid_tmc_l40_4gpu/license/expiry.enc'
.\connect.ps1 -Profile mydigi1 -NoCd -- 'sudo chmod 0644 /opt/ekyc/license/day_tracking.enc /opt/ekyc/license/expiry.enc'
```

Mount the license directory read-only into every encrypted service that may perform license checks, especially `fastapi_app_*` and `ai_service_*`:

```yaml
volumes:
  - /opt/ekyc/license:/opt/ekyc/license:ro
```

Recreate affected containers after changing the compose file:

```powershell
.\connect.ps1 -Profile mydigi1 'sudo docker compose up -d --force-recreate'
```

Verify the host files and container-visible files by checking only names, sizes, and modes:

```powershell
.\connect.ps1 -Profile mydigi1 -NoCd -- 'sudo ls -l /opt/ekyc/license/day_tracking.enc /opt/ekyc/license/expiry.enc'
.\connect.ps1 -Profile mydigi1 -NoCd -- 'sudo docker exec ai-fastapi_app_a-1 ls -l /opt/ekyc/license/day_tracking.enc /opt/ekyc/license/expiry.enc'
```

If the healthcheck changes from:

```text
403 License check failed
```

to:

```text
500 Internal Server Error
```

the request has likely passed the license gate. Continue with API logs, model-service connectivity, and route/load-balancer checks.

## Face Tamper Healthcheck

The face tamper service may run correctly but show unhealthy if the image healthcheck targets port `8000` while compose sets:

```yaml
network_mode: host
environment:
  - PORT=8088
```

Check the real endpoint:

```powershell
.\connect.ps1 -Profile lhdnapp1 'curl -sS -m 5 -i http://127.0.0.1:8088/health'
```

If `/health` on `8088` returns healthy, add this service-level healthcheck under `face-tamper-inference`:

```yaml
healthcheck:
  test: ["CMD-SHELL", "curl -f http://localhost:8088/health || exit 1"]
  interval: 30s
  timeout: 10s
  retries: 3
  start_period: 60s
```

Back up compose before editing. Recreate only the service:

```powershell
.\connect.ps1 -Profile lhdnapp1 'docker compose up -d face-tamper-inference && sleep 70 && docker compose ps && podman healthcheck run face_tamper_inference; echo health_exit:$?'
```

## EKYC Healthcheck Package

Run:

```powershell
.\connect.ps1 -Profile lhdnapp1 'wget -qO healthcheck_data.zip https://wiseconsole-stg.wiseai.tech/download/deployment/deployment-tools/healthcheck_data.zip && unzip -oq healthcheck_data.zip && cd healthcheck_data && bash call_ekyc.sh'
```

Successful output should call `localhost:8100` and include `status.type=success`, `code=0`, `message=OK` for:

- MyKad front
- MyKad back
- face/liveness flow

For hybrid deployments, make sure the route being healthchecked is served by the intended service group. If eKYC and EV FastAPI services all advertise the same Traefik `/mq_beta` route, eKYC healthcheck requests can be load-balanced to EV-only replicas and return misleading failures.

Expected response versions from the validated deployment:

- `ekyc-engine-manager`: `2.11.1`
- `ai_server`: `1.9.1`
- `ekyc_service`: `1.10.3`
- `rabbitmq`: `wiseai-version`
- `fr_zmq_server`: `1.1.1`
- `fr_server`: `1.0.0`

## Record Keeping

Record operational notes in the deployment directory, for example:

```text
/home/onprem/latest/ai/podman-storage-migration-record-YYYYMMDD.md
```

Include:

- source and destination hosts
- compose file backup paths
- image tags pulled
- Docker data-root or Podman graphroot before and after
- CDI/toolkit changes
- encrypted image host identity changes, including `/etc/hostname`, `/etc/hosts`, or `/etc/machine-id` mounts
- final `docker compose ps`
- final `df -h / /home`
- healthcheck result summary

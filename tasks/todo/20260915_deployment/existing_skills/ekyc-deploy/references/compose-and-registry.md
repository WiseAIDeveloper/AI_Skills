# Compose and Registry

## Inspect Compose

```powershell
.\connect.ps1 -Profile lhdnapp1 'cd /home/onprem/latest/ai && docker compose config --services'
.\connect.ps1 -Profile lhdnapp1 'cd /home/onprem/latest/ai && grep -n "image:" docker-compose.yml'
.\connect.ps1 -Profile lhdnapp1 'cd /home/onprem/latest/ai && grep -n "VERSION\\|EKYC_ENGINE" docker-compose.yml'
```

Observed version note: `EKYC_ENGINE_VERSION` may not exist. Related values from the validated deployment were:

- `EKYC_ENGINE_MANAGER_VERSION=2.11.1`
- `EKYC_SERVICE_VERSION=1.10.3`

## Registry Migration

When copying compose from a reference host, back up the destination first:

```bash
cp -p docker-compose.yml docker-compose.yml.bak.$(date +%Y%m%d%H%M%S)
```

Replace old registry references:

- From: `app-qa.wiseai.tech/docker/...`
- To: `wiseconsole-office.wiseai.tech/...`

Known image set:

- `wiseconsole-office.wiseai.tech/fastapi_ekyc:1.10.3`
- `wiseconsole-office.wiseai.tech/ai:1.9.1`
- `wiseconsole-office.wiseai.tech/fr_zmq_engine:2.0-cuda11-a40`
- `wiseconsole-office.wiseai.tech/rabbitmq:wiseai-version`
- `wiseconsole-office.wiseai.tech/face-tamper-inference:latest`

## Pull Images

Use compose first:

```powershell
.\connect.ps1 -Profile lhdnapp1 'cd /home/onprem/latest/ai && docker compose pull'
```

If a vendor rebuilds or overwrites an encrypted image tag, repull before recreating services or debugging keys. A container recreate does not guarantee Docker fetched the changed tag:

```powershell
.\connect.ps1 -Profile mydigi1 'sudo docker pull wiseconsole-office.wiseai.tech/fastapi_ekyc:1.12.20.tmc.mydigi.encrypted'
.\connect.ps1 -Profile mydigi1 'sudo docker pull wiseconsole-office.wiseai.tech/ai:1.9.12.mydigi.encrypted'
```

Expected clue when this was missed: old local encrypted image starts with a new key and fails with `cryptography.exceptions.InvalidSignature`, followed by missing decrypted files such as `./decryption.py`. After a successful pull, Docker reports `Downloaded newer image` and a new digest.

If one image is newly pushed or slow, pull it directly and poll:

```powershell
.\connect.ps1 -Profile lhdnapp1 'cd /home/onprem/latest/ai && podman pull wiseconsole-office.wiseai.tech/fr_zmq_engine:2.0-cuda11-a40'
.\connect.ps1 -Profile lhdnapp1 'pgrep -a podman || true; podman image exists wiseconsole-office.wiseai.tech/fr_zmq_engine:2.0-cuda11-a40; echo $?'
```

On Docker hosts, use Docker directly for single-image pulls:

```powershell
.\connect.ps1 -Profile mydigi1 'cd /home/onprem/latest/ai && sudo docker pull wiseconsole-office.wiseai.tech/ai:1.9.12.mydigi.encrypted'
.\connect.ps1 -Profile mydigi1 'sudo docker image ls'
```

Before pulling large EKYC images, require at least 100 GB free on the active container storage filesystem. Check the engine root and backing filesystem, not only `/home`:

```powershell
.\connect.ps1 -Profile mydigi1 'df -h / /var/lib/docker /var/lib/containers 2>/dev/null || df -h; sudo docker info 2>/dev/null | grep "Docker Root Dir" || true; sudo docker system df 2>/dev/null || true'
```

If `/home` is not a separate filesystem, moving files under `/home` will not fix Docker or Podman image unpack failures.

Verify all known images:

```bash
for img in \
  wiseconsole-office.wiseai.tech/fastapi_ekyc:1.10.3 \
  wiseconsole-office.wiseai.tech/ai:1.9.1 \
  wiseconsole-office.wiseai.tech/rabbitmq:wiseai-version \
  wiseconsole-office.wiseai.tech/face-tamper-inference:latest \
  wiseconsole-office.wiseai.tech/fr_zmq_engine:2.0-cuda11-a40
do
  if podman image exists "$img"; then echo "present $img"; else echo "missing $img"; fi
done
```

## Registry Failure Clues

- `manifest unknown`: tag or repository is not present in the registry.
- `TLS handshake timeout`: registry/network is reachable enough to attempt TLS but not stable; retry later or check registry path.
- `no space left on device`: inspect Docker data-root or Podman graphroot and read `podman-storage.md`. Large encrypted AI images may need substantial transient unpack space even when the compressed pull looks smaller.

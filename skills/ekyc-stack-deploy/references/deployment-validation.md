# Deployment Validation

## Validate the actual service set

- Use the detected provider to deploy authorized services from the verified directory and inspect state/health.
- Collect sanitized recent errors, restarts, model readiness, license readability, GPU initialization where applicable, and bounded HTTP health results.
- A running container or successful health endpoint alone does not prove the eKYC flow works.
- GPU startup clues in the imported stack included AI face detection using GPU/TensorFlow device creation, Face Tamper `Using device: cuda:0` with server startup, and FR worker/`FR_PORT` initialization.
- Validate current expectations; hand driver/runtime faults to host preparation.
- For FastAPI-only tests, port 8100 may belong to Traefik in the full deployment.
- Discover the effective route and listening ports.
- On hybrid stacks, verify `/mq_beta` targets the intended eKYC service group: EV-only replicas advertising the same route can receive incompatible requests.
- Do not infer routing from a successful sample without routing evidence.

## Face Tamper healthcheck

- A historical mismatch used an image healthcheck on port 8000 while Compose configured host networking and `PORT=8088`.
- Confirm both the actual listener and the healthcheck before editing.
- If the configured endpoint is healthy, a service-level override can use:

```yaml
healthcheck:
  test: ["CMD-SHELL", "curl -f http://localhost:8088/health || exit 1"]
  interval: 30s
  timeout: 10s
  retries: 3
  start_period: 60s
```

- Use the current port and an executable available inside the image.
- Back up Compose, validate it, recreate only the affected service, and poll through the healthcheck startup period.
- Use `podman healthcheck run` only for an actual Podman container; do not mix engines.

## eKYC business checks

- Historical package source: `https://wiseconsole-stg.wiseai.tech/download/deployment/deployment-tools/healthcheck_data.zip` (imported 2026-09-15; observation date unknown).
- Before download/execution, identify an approved version and trusted checksum or signature.
- Verify bytes against that trusted source; a locally calculated hash alone is not verification.
- If integrity evidence is unavailable, pause script execution and report that limitation.
- Stage the archive separately; reject unsafe extraction paths.
- Inspect scripts, dependencies, and the intended endpoint before execution.
- Record source URL, version, and verified digest.
- Running `call_ekyc.sh` sends business requests and requires that scope to be authorized.
- Use approved test data; do not print private request/response bodies.
- The imported check called localhost:8100 for MyKad front, MyKad back, and face/liveness, expecting `status.type=success`, `code=0`, and `message=OK`.
- Verify all intended flows and versions against the current release requirements.

## Historical deployment baseline

- Imported 2026-09-15 from the supplied eKYC skill.
- Original validation date was not recorded; this is unverified historical evidence for lhdnapp1, not a currently known-good or reproducible baseline.
- No image digests were supplied, including for `latest`.

| Image at wiseconsole-office.wiseai.tech | Tag |
| --- | --- |
| fastapi_ekyc | 1.10.3 |
| ai | 1.9.1 |
| fr_zmq_engine | 2.0-cuda11-a40 |
| rabbitmq | wiseai-version |
| face-tamper-inference | latest |

- Historical response versions: engine manager `2.11.1`, AI server `1.9.1`, eKYC service `1.10.3`, RabbitMQ `wiseai-version`, FR ZMQ server `1.1.1`, FR server `1.0.0`.
- Compose used `EKYC_ENGINE_MANAGER_VERSION` and `EKYC_SERVICE_VERSION`; `EKYC_ENGINE_VERSION` might be absent.
- Container names included `ekyc_service`, `ai_server`, `fr_zmq_server`, `rabbitmq`, and `face_tamper_inference`; derive current service/container mappings live.

## Records

- Summarize target, image digests, backups/rollback, configuration/identity changes, relevant host changes, final status/free space, healthcheck artifact provenance, and business results.
- A remote note such as `/home/onprem/latest/ai/<operation>-YYYYMMDD.md` is optional and requires requested/agreed remote record keeping.

# Encrypted Images and Licensing

## Image identity first

- Record the running and intended image IDs/digests.
- A mutable encrypted tag may have been rebuilt: an old image with a new key can raise `cryptography.exceptions.InvalidSignature` and then report missing `./decryption.py`.
- Pull the intended revision within authorized scope before key changes; `up --force-recreate` alone may reuse the stale image.
- For `no matching machine signature found`, compare the host and container hostname, CPU metadata, and relevant identity-file hashes without exposing keys.
- Starting diagnostic containers is a mutation: use it only within the authorized task.
- Keep machine identifiers out of public reports.
- If the vendor's image contract confirms hostname binding, preserve existing mounts and add only the required read-only host files (`/etc/hostname`, `/etc/hosts`, or `/etc/machine-id`).
- Mounting `/etc/hostname` does not change `gethostname()`; a matching Compose `hostname` may also be required.
- Obtain the actual target value, never copy a historical hostname.
- Back up Compose before changing identity and recreate only affected services.
- When vendor-supplied JSON contains `keys` entries with `target` and `wrapped_key`, select the matching target's wrapped value only if that image expects `KEY` in that format.
- Do not substitute the whole JSON or output either value.
- Do not read/print `decryptKey.key`; inspect names, sizes, modes, and paths only.
- Historical FastAPI startup paths included `/api_ekyc/run.sh`, `/api_ekyc/decryptKey.key`, and `/api_ekyc/decryption.py`.
- Missing startup files after a signature error are diagnostic clues, not proof that decryption now works.
- Check image packaging and working directory before another recreate.

## Local-license mode

- Confirm license mode and the application's actual runtime path/mount.
- In the imported implementation, `utils/server_utils.py` used `/opt/ekyc/license`, `license/copy_to_opt.py` copied there, and `license/generate_license.py` staged output separately under `license/output`.
- Repository staging files alone did not license the running container.
- Expected runtime filenames were `day_tracking.enc` and `expiry.enc`.
- For an authorized license installation:
  - Confirm target-specific source, provenance, and integrity.
  - Stage downloads securely; verify expected files are nonempty.
  - Back up runtime files and permissions.
  - Replace only after validation.
- Do not download straight over working files.
- Use the minimum permissions needed by the container user, not a blanket world-readable mode.
- Mount the verified license directory read-only into every service that checks it, preserving existing volumes.
- Inspect host and container-visible file metadata and readability as the service user; never print file contents.
- Recreate only the affected services when mounts change, then check the license gate and full API flow.
- A change from `403 License check failed` to HTTP 500 may indicate progress but does not prove license validity or application health.
- Corroborate with sanitized application evidence and model/route checks.

## Imported source clues

- Imported 2026-09-15; original observation date unknown.
- MyDigi encrypted examples were `fastapi_ekyc:1.12.20.tmc.mydigi.encrypted` and `ai:1.9.12.mydigi.encrypted` at `wiseconsole-office.wiseai.tech`.
- Historical service names included `fastapi_app_a` and `ai_service_*`; confirm current names.
- The TMC L40 4-GPU license files were under `https://wiseconsole-stg.wiseai.tech/download/deployment/deployment-tools/ekyc-engine-compose/mydid_tmc_l40_4gpu/license/`, with the two filenames above.
- This is a historical location, not approval to fetch/install those licenses for another target.
- No digest or current validity was supplied.

---
name: extract-session
description: Export all available liveness or eKYC session files and database records using the standalone Issue Extractor. Ask where to save the export, offering /mnt5/client_issues/idfraud/mcash/ as the default. Use for session data exports, not Codex conversations or browser login sessions.
---

# Extract session

Use the standalone Issue Extractor to download every stored file for the requested session, including MyKad originals, OCR images and results, face images, videos, and other attachments, plus complete matching database rows.

## Inputs

- Obtain the session ID or explicit list of IDs from the conversation. Ask for missing IDs; never choose unrelated sessions as examples.
- Unless a destination has already been specified for this extraction, ask: “Where should I extract the session? The default is `/mnt5/client_issues/idfraud/mcash/`.” Offer the default first when the text-input tool supports suggested answers. If IDs are also missing, ask for both together.
- An explicit destination or “use the default” answers the question. Do not ask again once answered. Wait for the destination answer before extraction; continue read-only preparation while waiting.
- Default to `AUTO` unless the user specifies `LIVE`, `MIMOS`, or `DEMO`. AUTO selects the first matching environment in that order.

## Required export folder naming

- Before submitting any export, resolve the case or session identifiers and build the required parent folder `<selected-root>/YYYY-MM-DD_<device>_case-<case-id>/`. Resolve a numeric case ID to its session UUID in the selected environment using read-only access. If the match is ambiguous, ask which session to export.
- Use the requested export date, or today's date in `Asia/Kuala_Lumpur` if none was supplied. Format the verified manufacturer and model as lowercase, hyphen-separated words, such as `xiaomi-mi-8`. Use `unknown-device` when the device is unknown and `mixed-devices` for an unanchored batch spanning models.
- Use the originating case ID for every session in a related batch. For a single session without a case ID, use `session-<session-uuid>` as the final component. For a batch without an originating case, use `batch`. Use letters, digits, and hyphens within each component, with underscores as separators.
- Use a supplied final parent path as-is only when its basename matches the required format for the export. Treat a bare root or a manually named folder as a base and create the required parent beneath it. If the user requires an exact path that does not match the format, resolve the conflict before submitting an export.
- Apply this rule to manual, temporary, and staged exports as well. Pass the full named parent explicitly as `destination` on every `POST /exports` request. Never submit a bare base path or omit `destination`. Announce the chosen parent and any default date, device label, or environment before submitting.
- Issue Extractor creates the session UUID subfolder. On collision, it appends `_YYYYMMDDTHHMMSS_<8-hex>` using UTC. Verify that the returned session folder is directly inside the named parent. When moving a staged export into its final location, keep the named parent and UUID subfolders and verify them there.
- Example parent: `/mnt5/client_issues/liveness/mydid/2026-12-08_xiaomi-mi-8_case-78083205/`.

## Standalone service

| Item | Location |
| --- | --- |
| Issue Extractor | `http://10.1.1.49:8212` |
| Source folder on .49 | `/home/jingjie/services/issue extractor` |
| Container | `issue_extractor` |
| New extraction code | `/home/jingjie/services/issue extractor/issue_extractor/extraction.py` |
| Job records | `/home/jingjie/services/issue extractor/data/jobs/` |
| Default destination | `/mnt5/client_issues/idfraud/mcash/` |

Alex's original Issue Manager at `10.1.1.49:8208`, container `liveness_issue_platform`, and source `/home/alexkoh/liveness_issue_reporting` are separate. Do not modify or deploy that service for this workflow. Its copied helpers are already included in the new project.

Verify `/health` and read the new source if the API or paths differ. If running elsewhere, use existing configured access to .49. Do not invent credentials, dump `.env`, or print Docker environments. The new service has its own private configuration and job data.

## Run an export

1. Send `POST /exports` with the session UUID as `session_id`, the required named parent as `destination`, and the selected `mode`. Use structured JSON and bounded timeouts.
2. Retain the returned job `id`. Poll `GET /exports/{id}` until the job leaves `queued` or `running`. Keep progress updates concise; do not submit duplicate jobs merely because a request or poll timed out. Check persisted job records if necessary.
3. Interpret `success`, `partial`, `not_found`, `failed`, and `interrupted` distinctly. Surface errors or warnings. An interrupted export retains its files; a new export creates a fresh folder.
4. Verify the returned host destination and `export_manifest.json`. Check file counts, MyKad availability, and checksums when host access is available. Do not claim local verification if only the API result was available.

The deployment mounts `/mnt5/client_issues` into the new container at the same path. Destinations must be under configured export roots. If the user selects another root, inspect the new service's Compose mounts and `EXTRACTOR_ALLOWED_ROOTS`; add the authorized destination to this service when necessary and use normal escalation for protected filesystem or Docker operations. Never silently substitute a different folder or restart Alex's service.

## Output and completeness

- `files/` contains every OSS object under the exact `<session-id>/` prefix, preserving original filenames and nested folders. Listing is paginated; no image count or filename allowlist applies. MyKad images and OCR JSON are included here when present.
- `database/session.json`, `database/session_sdk.json`, and `database/ekyc_response.json` contain all columns of matching rows; nonempty tables also have flattened CSV files. Database access is read-only.
- `oss_listing.json` records discovered objects. `export_manifest.json` records environment, destination, counts, relative paths, SHA-256 checksums, and errors.
- “All” means all available stored files in the selected environment and rows from these three session tables. It does not generate additional video frames, run model reproduction, or dump unrelated database tables. Honor explicit requests for additional processing separately.
- A failed download should preserve other files and return a partial result. Check that each listed OSS key has a corresponding exported artifact before claiming a complete file export. Empty listings alone are not success.

Finish with the session ID, exact host destination, environment, stored-file and database-row counts, and any missing documents or failed sources. Never display document contents or personal database fields merely to prove files exist.

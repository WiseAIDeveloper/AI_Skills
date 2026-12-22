---
name: extract-session
description: Export liveness or eKYC session files and database records using the standalone Issue Extractor. Suggest a destination based on the component and client, or use the path the user provides.
---

# Extract session

Use the standalone Issue Extractor to download every stored file for the requested session, including MyKad originals, OCR images and results, face images, videos, and other attachments, plus complete matching database rows.

## Inputs

- Obtain the requested case or session IDs. Resolve a case ID to its session UUID in the selected environment using read-only access. Ask for missing IDs or an environment choice when the case match is ambiguous.
- Default to `AUTO` unless the user specifies `LIVE`, `MIMOS`, or `DEMO`. AUTO selects the first matching environment in that order.

## Suggest the export path

- If the user explicitly provides a complete folder path for the export, use it as given. An explicit path takes precedence over the suggested layout, and missing naming details do not require a follow-up in this case.
- Otherwise, suggest `/mnt5/client_issues/<component>/<client>/YYYY-MM-DD_<remark>/<uuid_or_caseid>/` for single, batch, manual, and temporary exports. If the user supplies only a base directory, keep that base and add the applicable missing folders.
- Get the component, client, and remark from the user's request, available export data, or read-only case metadata. Ask directly for any values that remain missing or ambiguous before submitting an export. Use the requested export date, or today's date in `Asia/Kuala_Lumpur` if none was supplied.
- Before submitting, show the proposed full path or the shared parent for a batch. State any default date or environment. For example, `/mnt5/client_issues/liveness/mydid/2026-12-21_liveness-review/79374383/`.
- Pass the chosen parent explicitly as the API `destination`. Issue Extractor creates the UUID child folder and adds a UTC timestamp and an eight-character suffix on collision. If the user explicitly supplied the exact session folder, use it as the final location. When Issue Extractor returns a different child name, verify the result and place it in the supplied folder without overwriting existing data. Verify the final path and the manifest's session UUID.

## Standalone service

| Item | Location |
| --- | --- |
| Issue Extractor | `http://10.1.1.49:8212` |
| Source folder on .49 | `/home/jingjie/services/issue extractor` |
| Container | `issue_extractor` |
| New extraction code | `/home/jingjie/services/issue extractor/issue_extractor/extraction.py` |
| Job records | `/home/jingjie/services/issue extractor/data/jobs/` |

Alex's original Issue Manager at `10.1.1.49:8208`, container `liveness_issue_platform`, and source `/home/alexkoh/liveness_issue_reporting` are separate. Do not modify or deploy that service for this workflow. Its copied helpers are already included in the new project.

Verify `/health` and read the new source if the API or paths differ. If running elsewhere, use existing configured access to .49. Do not invent credentials, dump `.env`, or print Docker environments. The new service has its own private configuration and job data.

## Run an export

1. Send `POST /exports` with the session UUID as `session_id`, the chosen parent as `destination`, and the selected `mode`. Use structured JSON and bounded timeouts.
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

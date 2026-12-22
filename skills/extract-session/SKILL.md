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

- Use `<selected-root>/YYYY-MM-DD_<remark>/<uuid-or-case-id>/` for every export, including manual, temporary, and batch exports. Keep the remark short and within one folder name. Use the user's remark when supplied, otherwise use a short description of the request.
- Use the requested export date, or today's date in `Asia/Kuala_Lumpur` if none was supplied. Treat a supplied path as the base unless it already names the matching dated remark folder. Announce the chosen parent and any default values before submitting.
- Pass the dated remark folder explicitly as `destination` on every `POST /exports` request. Use the session UUID for `session_id`. Resolve a case ID to its session UUID in the selected environment using read-only access. Ask which session to export if the match is ambiguous.
- Issue Extractor creates the UUID child folder. On collision it adds a UTC timestamp and an eight-character suffix. A case ID can also name the child folder when organizing a verified export by case. Keep the dated remark parent when archiving, and verify the final child path and the manifest's session UUID.
- Example: `/mnt5/client_issues/liveness/mydid/2026-12-21_liveness-review/79374383/`.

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

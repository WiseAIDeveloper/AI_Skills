---
name: issue-investigation
description: Investigate a WiseAI eKYC or liveness session issue by exporting the session, replaying relevant inference, and summarizing the findings in chat. Use when asked to pull a session and check, reproduce, or explain the issue.
---

# Issue Investigation

Resolve links from this skill's real path if it was loaded through a symlink.

1. Get the session UUID or case ID and destination directory from the request. Ask for any missing inputs together. Request the directory in a free-text field with no preset choices or default, then wait for the user's answer. Proceed directly when both inputs are supplied. Use the reported symptom to guide the replay when available.
2. Follow [Extract Session](../extract-session/SKILL.md) to run the export and verify the returned path and manifest. The destination always comes from the user. If the export is partial, continue with verified inputs and report what was missing. If the export supplies no usable inputs, summarize the available evidence and the blocker.
3. Choose checks from the symptom, stored session results, database status, and available original inputs. For MyKad OCR, replay each relevant side on its original image. Replay liveness with the original video. Use `face_all` for face comparison only when the original video and intended reference image are available. For an unspecified issue, use the stored failure status to choose the checks and run the applicable checks when the inputs and document type are clear. Ask a focused question only if a necessary input or choice cannot be resolved from the export.
4. Run the checks using the [eKYC inference workflow](../ai-team/references/ekyc-inference/workflow.md). Announce the selected server before uploading files. Keep raw responses in a restricted directory within the export and preserve the original files and responses. Run independent checks even if another check fails.
5. Compare replay responses with the stored engine results and database outcome. Check field values, validity flags, status codes, and component versions where present. For OCR mismatches, compare raw recognized lines with the final parsed fields to locate the failure stage. Use relevant source or logs to confirm a root cause when available.
6. Reply in the same chat with the outcome first. State the session ID, export environment and path, inference server and checks, whether the original failure reproduced, the evidence for the diagnosis, and any missing inputs or unresolved causes. Link to the export or replay artifacts. Keep document contents, personal identifiers, and raw responses out of chat.

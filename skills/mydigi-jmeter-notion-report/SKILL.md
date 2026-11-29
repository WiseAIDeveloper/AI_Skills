---
name: mydigi-jmeter-notion-report
description: Create, update, export, and verify MyDigi JMeter comparison reports in Notion using completed-stage metrics, highest-common-stage summaries, and safe aggregate error analysis. Use for MyDigi performance report publishing or review.
---

# MyDigi JMeter Report in Notion

## Scope and Dependencies

- Use readable MyDigi artifacts and a connected Notion tool with destination access; this skill is standalone.
- For remote sources, verify a project-supplied wrapper/profile or existing authorized connection; none is bundled.
- If access is unavailable, complete possible local analysis, label it draft, and report publishing as incomplete.
- Never launch tests to gather report data.
- Confirm destination, engine versions/request paths, test families, and run order from existing context.
- Clarify only ambiguity that changes the result set or destination.
- Support static-image EKYC, merged 1eKYC + 3EV, EV-only, and Caleb EKYC when explicitly requested.
- Treat create/update/export requests as authorization for the requested Notion write; keep review/analysis/draft requests read-only.

## Gather Evidence

- Read applicable local and target-project `AGENTS.md`; derive paths/schedules from current artifacts.
- Search for the named report and fetch the exact destination before editing.
- For a verified `jmetermaster` wrapper/source, the read-only pattern is `bash connect.sh --profile jmetermaster --no-cd '<read-only command>'`.
- Protect credential profiles, authorization headers, private request/response bodies, and configured worker identities.
- Locate result directories, JTL files, and `timeSummary.csv`; re-read runners when configuration matters.
- Require a complete summary row and readable matching JTL, consistent run/stage identity, and no contradictory interruption evidence for completed benchmarks.
- Investigate count/duration discrepancies; keep forced-stop, conflicting, or incomplete stages diagnostic until resolved.

## Calculate Metrics

- Detect format/schema; use a real CSV parser or an XML parser with external entities disabled.
- Verify timestamp units, success fields, and sample inclusion rules; formulas below assume milliseconds.
- Report unavailable metrics with reasons for empty/malformed data or nonpositive duration.
- Define TPS samples; avoid counting transaction-controller parents and children as separate business transactions.
- For each completed stage:
  - `start = min(timeStamp)`
  - `end = max(timeStamp + elapsed)`
  - `duration_seconds = (end - start) / 1000`
  - `TPS = sample_count / duration_seconds`
  - Calculate sample count, average/maximum latency, failures, and error rate.
  - Count requests ≥60 seconds and ≥300 seconds when diagnosing saturation.
- Include drain time in the full JTL window; do not substitute configured hold duration.
- For merged JTLs:
  - Classify EKYC/EV using verified labels or thread groups.
  - Calculate whole/EKYC/EV TPS over the same full-stage window.
  - Verify disjoint, exhaustive classification and component counts; report unclassified samples.
  - Show enough precision to reconcile component TPS; disclose residual rounding without altering measured values.
- Claim routing or worker participation only with direct JTL/log identity evidence.

## Analyze Errors

- Group failures by test, stage, sanitized sampler label, and response code/exception.
- Format the dominant category as `<share>% (<count>/<stage failures>) <code or exception> on <sampler>`.
- Use all stage failures as the denominator; with zero failures, dominant share is not applicable.
- Use aggregate categories such as HTTP 400/401/408/500/502 or `NoHttpResponseException`.
- Remove tokens/personal data from labels and categories; disclose private response messages/bodies only with explicit user authorization.
- Keep conclusions bounded by evidence:
  - No-response exceptions show a connection ended without an HTTP response, not the responsible layer.
  - HTTP 401 during overload alone does not prove bad credentials, especially after lower-stage success with the same configuration.
  - Failures across session creation and multiple samplers suggest a broader overload cascade, not a proven single cause.
  - Long successful requests can indicate saturation before error rates rise.
  - Treat repeated timeout boundaries as hypotheses until proxy, Tomcat, application, or monitoring evidence identifies the layer.

## Compare Runs

- Honor requested order; otherwise use previous engine direct App15 → previous engine via MyDigi → new engine via MyDigi.
- Include every completed stage, largest completed zero-error stage, and largest completed-volume stage per run/workload.
- Mark missing comparable runs unavailable.
- For each version comparison:
  - Match paths, schedules, workload proportions, thread semantics, and sample definitions; normally compare old/new via MyDigi.
  - Select and display the highest completed stage shared by both versions.
  - Show TPS old → new and `100 × (new_tps / old_tps - 1)`; relative change is unavailable when old TPS is zero.
  - Show error rate old → new and `new_error_rate - old_error_rate` in percentage points.
  - Show dominant new-engine error category, count, and share at that stage.
- Never compare unmatched 200/500/800-thread stages against an old run ending at 100 threads.

## Write and Verify

- Read [report format](references/report-format.md) when drafting tables and the executive summary.
- Discover current Notion tool schemas and enhanced-Markdown documentation when exposed; avoid stale resource/API assumptions.
- Fetch the exact destination and relevant sources; pause writes if the connector, page access, or destination is unresolved.
- Prefer targeted edits; replace the whole page only when blank or explicitly authorized.
- Preserve child pages, database blocks, and unrelated content even during authorized prose rewrites.
- Refetch before editing when concurrent changes may make replacements stale.
- Fetch after writing; verify saved summary, ordering, totals, sources, and child content.
- If the write outcome is uncertain, fetch before retrying to prevent duplicates.
- Before handoff, check completed-stage status, comparable schedules/paths, shared TPS windows, component rounding, and error totals/denominators.
- Keep long-request counts separate from failures; check that output contains no credentials, worker identities, or private payloads.
- Return the page link, key comparison outcomes, unavailable comparisons, and validation performed.

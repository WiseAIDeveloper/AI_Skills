---
name: report-in-notion
description: Create, update, export, and verify MyDigi JMeter stress-test reports in Notion. Use this subskill whenever a user asks to publish JMeter results to Notion, build completed-stage comparison tables, compare MyDigi engine versions, add a highest-common-stage executive summary, or analyze JTL error patterns in a Notion report.
---

# MyDigi JMeter Report in Notion

Follow the parent `../SKILL.md` for test-family selection, remote access, secrets, and JTL safety. This subskill governs the report-export workflow and output requirements.

## Establish the Scope

Determine the destination Notion page, engine versions or request paths, test families, and desired ordering from the request and conversation. Reuse known context instead of asking the user to repeat it. Ask only when ambiguity would select a different result set or overwrite the wrong page.

Supported report families are:

- Static-image EKYC
- Merged 1eKYC + 3EV
- EV-only
- Caleb EKYC when explicitly requested

Treat create/update/export language as authorization to write the requested Notion report. For review, analysis, or draft-only requests, remain read-only.

## Gather Sources

1. Read applicable `AGENTS.md` files and the parent skill.
2. Search Notion for the named report first, then fetch the exact page before editing it.
3. On `jmetermaster`, use only:

   ```bash
   bash connect.sh --profile jmetermaster --no-cd '<read-only command>'
   ```

4. Never read or print credential profiles, authorization headers, request payloads, response bodies, or configured worker identities.
5. Identify result directories, JTL files, and `timeSummary.csv` records. Re-read current runner behavior when configuration matters.
6. Treat a stage as completed only when it has a complete `timeSummary.csv` row and a corresponding readable JTL. Report forced-stop or incomplete stages only as diagnostic saturation signals.

## Calculate Stage Metrics

Parse JTLs with a real CSV parser. Quoted fields make delimiter-only shell parsing unsafe.

For every completed stage:

- `start = minimum(timeStamp)`
- `end = maximum(timeStamp + elapsed)`
- `duration_seconds = (end - start) / 1000`
- `TPS = sample_count / duration_seconds`
- Calculate samples, average latency, maximum latency, failure count, and error rate.
- Count requests lasting at least 60 seconds and at least 300 seconds when diagnosing saturation.

Use the full JTL elapsed window, including drain time. Do not use only the configured hold duration.

For merged JTLs:

- Classify EKYC and EV samples from verified label prefixes or thread-group evidence.
- Calculate whole, EKYC, and EV TPS over the same full-stage window.
- Display enough precision that rounded EKYC TPS plus rounded EV TPS reconciles with displayed whole TPS.
- Do not claim backend routing or worker participation unless the JTL or distributed logs contain direct identity evidence.

## Analyze Errors Safely

Group failed samples by test, stage, sampler label, and response code. Report the dominant category as:

```text
<share>% (<dominant count>/<stage failures>) <response code or exception> on <sampler>
```

Use aggregate categories such as HTTP 400, HTTP 401, HTTP 500, HTTP 502, HTTP 408, or `NoHttpResponseException`. Do not print response messages or bodies from private JTLs unless the user explicitly authorizes that disclosure.

Keep interpretation evidence-bounded:

- `NoHttpResponseException` means the connection ended without an HTTP response; it does not identify the responsible proxy or application layer.
- HTTP 401 at overload does not alone prove bad credentials when lower stages used the same configuration successfully.
- Errors spread across session creation and multiple workflow samplers indicate a broader overload cascade; they do not prove a single root cause.
- Long successful requests can reveal saturation before the JMeter error rate becomes large.
- Treat repeated timeout boundaries as a configuration or connection-lifetime hypothesis until proxy, Tomcat, application, and monitoring evidence identifies the layer.

## Build Comparisons

Honor the user's requested run order. When none is specified, use:

1. Previous engine direct App15
2. Previous engine via MyDigi
3. New engine via MyDigi

For each run and workload, include every completed stage in the detailed tables. Also report:

- Largest completed 0%-error stage
- Largest completed-volume stage
- Missing comparable runs as unavailable rather than inferred

For a version-to-version executive summary:

1. Compare only equivalent paths, normally old MyDigi to new MyDigi.
2. Select the highest completed stage shared by both versions for each workload.
3. Show the exact shared stage.
4. Show `TPS: old → new` and the relative change:

   ```text
   ((new_tps / old_tps) - 1) × 100
   ```

5. Show `Error rate: old → new` and the percentage-point change:

   ```text
   new_error_rate - old_error_rate
   ```

6. Show the dominant new-engine error category and its share of failures at that shared stage.

Do not compare a new 200/500/800-thread stage with an old run that stopped at 100 threads.

## Write the Notion Report

Before writing, read `notion://docs/enhanced-markdown-spec`. Use the connected Notion tools directly:

1. Search for the report.
2. Fetch the destination page and relevant Notion sources.
3. For an existing page, prefer targeted `update_content` replacements and include `properties: {}`. Replace the full page only when it is blank or the user explicitly requests a rewrite.
4. Preserve child-page and database blocks. Never authorize their deletion implicitly.
5. Fetch the page again after writing and verify saved content, table ordering, totals, citations, and summary values.

Use this report structure:

```text
# Executive summary — MyDigi same-stage comparison
Scope and highest-shared-stage comparison table
Short outcome callout
Table of contents
# Comparison scope
Comparability and TPS-window notes
## <workload> — completed stages
### <workload> highlights
## New-engine error analysis
### <workload>
## Interpretation
## Sources
```

The executive-summary table should normally contain five columns:

1. Workload
2. Max same stage
3. TPS: old → new
4. Error rate: old → new
5. Dominant new-engine error

Keep detailed tables auditable with run, stage, samples, TPS, average latency, maximum latency, and error rate. Add whole/EKYC/EV TPS columns for merged traffic.

## Final Checks

Before handoff, verify:

- Only completed stages are presented as benchmarks.
- Highest-shared-stage comparisons use equivalent paths and schedules.
- Full-window TPS calculations use the same duration basis.
- Merged TPS values reconcile after rounding.
- Error counts sum to stage failures and dominant shares use the correct denominator.
- Long-running request counts are separate from failed-sample counts.
- No credentials, internal worker identities, request payloads, or response bodies appear.
- The saved Notion page starts with the requested summary and retains its sources and child content.

Return the Notion page link, the most important comparison outcomes, any unavailable comparison, and what validation was performed.

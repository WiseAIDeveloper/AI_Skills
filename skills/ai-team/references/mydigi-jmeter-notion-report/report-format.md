# Report Format

- Use this outline unless the user or destination has a required structure:

```text
# Executive summary — MyDigi same-stage comparison
Scope and highest-shared-stage comparison table
Short outcome callout
Table of contents
# Comparison scope
Comparability, sample definition, and full TPS-window notes
## <workload> — completed stages
### <workload> highlights
## New-engine error analysis
### <workload>
## Interpretation
## Sources
```

- Executive table columns:
  - Workload and highest shared completed stage.
  - TPS old → new and relative change.
  - Error rate old → new and percentage-point change.
  - Dominant new-engine error, count, and share of failures.

- Detailed tables include run, stage, samples, full-window TPS, average latency, maximum latency, and error rate.
- For merged traffic include whole/EKYC/EV TPS over one shared window and an unclassified category if needed.
- Explain residual rounding.
- Keep diagnostic partial stages out of benchmark tables.
- Include every completed stage, largest completed zero-error stage, and largest completed-volume stage for each run/workload.
- Preserve requested run order.
- Clearly label unavailable comparisons and distinguish direct-App15 from via-MyDigi paths.
- Sources should link to the exact relevant Notion pages or identify source result files, run/stage IDs, and completion records.
- Do not invent web URLs for local files.
- The saved summary must agree with detailed tables and cite its evidence without exposing private payloads or worker identities.

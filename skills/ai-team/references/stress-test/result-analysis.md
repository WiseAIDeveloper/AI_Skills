# Result Analysis

## Completion Evidence

- Use the runner's stage contract, process exit/completion logs, expected schedule, and readable JTL together.
- A file that stopped growing, an exit code alone, or a planned hold duration is not sufficient evidence of a completed stage.
- For MyDigi, require a complete `timeSummary.csv` row and its corresponding readable JTL, with no contradictory interruption evidence.
- Investigate mismatched counts/durations or run identifiers before including a stage as a benchmark.
- A forced-stop, partial, missing, or contradictory stage is diagnostic evidence only.
- Distinguish proven completion, incomplete execution, and unavailable evidence.
- Do not discard slow draining requests to make a completed run look faster.

## Metrics

- For valid timestamped samples (JMeter default milliseconds):

```text
start = min(timeStamp)
end = max(timeStamp + elapsed)
duration_seconds = (end - start) / 1000
TPS = sample_count / duration_seconds
error_rate_percent = 100 * failed_samples / sample_count
```

- Verify timestamp units and elapsed schema.
- If data are empty, malformed, or duration is nonpositive, report unavailable metrics and the reason.
- Do not divide by zero or silently discard malformed records.
- Report samples, failures, mean and maximum latency, and percentiles only if calculated from the actual samples.
- Count requests >=60 seconds and >=300 seconds separately when useful for saturation analysis.
- Define the counted sample set: JTLs may contain transaction-controller parent samples plus child requests.
- Do not call aggregate sampler TPS completed eKYC transactions per second without a verified business-transaction mapping.
- Preserve the same inclusion rules across comparisons.
- For mixed workloads classify by verified labels/thread-group evidence, report unknown/unclassified samples, and compute whole and each component over the same full-stage window.
- Component counts and unrounded TPS must sum to the whole for an exhaustive disjoint classification.
- Keep enough display precision and disclose residual rounding; never alter measured component values to force equality.

## Comparisons and Errors

- Compare equivalent paths, workload composition, thread semantics, schedules, and sample definitions.
- Use the highest completed common stage for a same-stage summary, not unmatched maxima.
- Report unavailable counterparts explicitly.
- TPS relative change is `100 * (new / old - 1)` when old TPS is positive; otherwise unavailable.
- Error-rate change is new minus old in percentage points.
- A zero error rate does not establish acceptable latency or capacity.
- Group failures by workload/stage, safe sampler label, and response-code/exception category.
- Dominant share uses all stage failures as denominator; no failures means the dominant category is not applicable.
- Sanitize labels/categories that embed personal data or tokens.
- Do not output private response messages/bodies.
- HTTP 401 alone does not prove bad credentials; no-response exceptions do not identify a failing infrastructure layer.
- Multiple failing samplers may suggest a broader cascade but do not prove root cause.
- Repeated timeout boundaries require server/proxy/monitoring evidence before attribution.

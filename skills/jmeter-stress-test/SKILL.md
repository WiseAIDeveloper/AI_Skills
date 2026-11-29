---
name: jmeter-stress-test
description: Inspect JMeter plans and runners, run authorized local or distributed load tests, and analyze JTL performance results for any project. Use for thread counts, worker participation, load stages, throughput, latency, and test failures.
---

# JMeter Stress Test

## Scope and Inputs

- Identify the request: inspection, explanation, execution, or analysis.
- Confirm project, target, JMX/runner, workload/stages, local/distributed mode, and result location.
- Read [MyDigi reference](references/mydigi.md) only for MyDigi; never default to that environment or a remote master.
- Use project-supplied JMeter, plugins, test data, and remote wrappers/profiles.
- Inspect available artifacts while resolving missing dependencies/access; wait for required inputs before dependent work.
- Protect credentials, authorization values, private payloads, and configured worker identities; report worker count unless identities are explicitly needed.

## Inspect

- Keep inspection-only requests read-only; do not launch JMeter or execute runners.
- Parse JMX as XML; inspect runner logic for thread groups, schedule overrides, target/auth injection, loops, timers, CSV inputs, plugins, and output settings.
- Extract safe fields; use `bash -n` for shell syntax checks.
- Check result timestamps/sizes and warning/error counts without dumping logs.

## Determine Load

- Check whether the runner distributes the full plan, partitions work, or overrides per-worker properties.
- For normal distributed execution: `threads per group = per-worker threads × participating workers`.
- Sum concurrently active groups and account for schedules.
- The controller generates load only if separately configured to do so.
- Distinguish configured workers from proven participants; use JTL hostnames or corroborating distributed logs.
- Successful samples alone do not prove every worker participated.

## Prepare and Run

- Treat execution requests as authorization for only the specified test scope.
- Before launch, establish target, workload, per-worker/total load, stage durations, worker availability/compatibility, result path, and agreed abort limits.
- Resolve materially missing target/load choices; inspection permission does not authorize execution.
- Verify runner/plugin/data dependencies, appropriate reachability checks, and output collisions.
- Use a new result directory; preserve existing JTLs and record effective configuration without secrets.
- Prepare monitoring for CPU, RAM, disk, GPU memory/utilization, and inbound/outbound bandwidth as applicable.
- Start one run; monitor progress, service health, error/latency limits, and maximum runtime as agreed.
- Stop only that run when abort limits are breached; do not automatically increase load or retry interrupted tests.
- Collect JTL, controller/worker completion evidence, exit status, and stage summaries.
- Mark interrupted/unverified stages diagnostic; report actual load evidence and deviations from requested settings.

## Analyze and Report

- Read [result analysis](references/result-analysis.md) for completion, metrics, comparisons, and safe error reporting.
- Detect JTL format/schema from content and configuration.
- Parse CSV with a CSV parser supporting quoted commas/newlines; parse XML with external entities disabled.
- Verify save-service configuration for headerless/alternate schemas; never invent missing timestamps or success fields.
- Report source files, completion evidence, load model, proven worker participation, full-window throughput, latency, error rate, and comparison limits.
- Assess zero failures and high latency separately; conclude from measured evidence.
- Publish externally only when authorized; use `mydigi-jmeter-notion-report` for requested MyDigi Notion reports if available.

## Flow
- Preparation
  - Prepare Test Plan
  - Prepare Test Environment
  - Prepare Executor Environment
  - Prepare Monitoring Process
    - Resource monitoring should include: 
      - Base Computing Resource: CPU, RAM, Disk
      - GPU Resource: GPU Mem, GPU Utils
      - Network Resource: Inbound Bandwidth, Outbound Bandwidth
- Executing Test Plan
- Record Test Plan
- Analyse Test Plan
- Conclude Test Plan

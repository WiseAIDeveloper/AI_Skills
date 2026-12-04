# MyDigi Reference

- Use only for MyDigi work.
- The project must supply `connect.sh` and its profile; neither is bundled.
- Verify wrapper options before using `bash connect.sh --profile jmetermaster --no-cd '<command>'`.
- Do not inspect or print `env/.env.jmetermaster`.
- If the wrapper is absent, use an existing authorized access method or request access; no hard-coded fallback connection.
- The paths/model below were imported on 2026-09-15.
- Reinspect the current runner; these are not universal JMeter defaults.

## Select the Test Family

- Select the requested test family from these historical paths:

| Test                                 | Folder                                         | Primary runner                         |
| ------------------------------------ | ---------------------------------------------- | -------------------------------------- |
| Caleb EKYC                           | `/home/new_reports/caleb_ekyc_L20`           | `ultimate_run_test_ekyc.sh`          |
| Caleb e-verification                 | `/home/new_reports/caleb_e-verification_L20` | `ultimate_run_test_eVerification.sh` |
| Static-image EKYC                    | `/home/new_reports/static_image_ekyc`        | `run_static_image.sh`                |
| Combined EKYC + EV (`caleb_merge`) | `/home/new_reports/caleb_merged_L20`         | `ultimate_run_test_merged.sh`        |

- Treat the first three as the user's usual separate test families.
- Treat `caleb_merge` as the additional combined workflow.
- If a known path is absent, search by name under `/home` before assuming it moved.
- Confirm which family the user means when a request is ambiguous and the choice would change or launch a test.
- Treat remote configuration as mutable.
- Re-read the runner for current behavior, but never print `AUTH_TOKEN` or the values of `REMOTE_HOSTS`.
- Report only the worker count unless the user explicitly needs host identities.

## Explain the Combined Execution Model

### Runner behavior

1. Merges the current EKYC and e-verification source JMX files into one plan.
2. Copies the merged plan to a temporary plan for each run.
3. Replaces both Ultimate Thread Group schedules with `xmlstarlet`.
4. Replaces HTTP sampler protocol, domain, port, and authorization configuration.
5. Starts non-GUI distributed JMeter with `-n -t <plan> -l <jtl> -R <workers>`.
6. Collects all returned samples in one JTL file.

- Do not describe the source JMX files as independently assigned to workers.
- Every remote worker receives the complete merged plan and runs both thread groups.
- JMeter normally applies the configured thread count on every worker:

```text
effective threads per group = configured group threads x participating workers
```

- The master coordinates the run; the remote workers generate target traffic.
- Distinguish configured workers from workers proven to have participated.

## Historical Baseline — 2026-08-06

- Target: `https://myidgpu.digital-id.my` using implicit port 443.
- Configured remote workers: 4.
- Run list: `smoke` only.
- EKYC schedule per worker: 2 threads, 0-second delay, 5-second startup, 10-second hold, 5-second shutdown.
- EV schedule per worker: the same.
- Expected peak with all four workers: 8 EKYC plus 8 EV threads, about 16 total.
- Result: 95 samples, 95 successful, 0 failed.
- Aggregate response time: 3.067 seconds average and 12.441 seconds maximum.
- Result labels: generate session, front, verify liveness, back, update user info, and video.
- Verify these values live before reporting them as current.
- The historical JTL lacked worker hostnames.
- Its 95 successful samples did not independently prove that all four configured workers contributed.
- Verify distributed logs when participation matters.
- Apply current runtime safeguards and completion analysis from the main skill.

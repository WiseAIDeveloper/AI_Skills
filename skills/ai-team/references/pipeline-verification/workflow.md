# ML Pipeline Verification

- Identify the project's real train, evaluate, and inference entry points. Use a small, fixed dataset and an isolated evidence directory. Record the dataset, split, checkpoint, and metric protocol so the run can be reproduced.
- Use the target repository’s adapter when available. For a new project, connect its entry points to the [shared runner](verification_runner.py). Keep dataset locations, frameworks, metrics, thresholds, and model-specific assertions in the project adapter.
- Define expected outputs and tolerances before running. Require stage-specific evidence from the actual run.

## Independent test execution

- When asked to test a pipeline with this skill, delegate the run to a fresh-context agent before starting any pipeline stages. Spawn it without inherited conversation history and provide only the project location, this skill path, the target adapter, and the user's test scope.
- The fresh agent runs the checks directly and returns the command, exit code, stage results, and evidence paths. The coordinating agent checks those artifacts before reporting the outcome.

## Pass criteria

- **Training:** Complete five epochs. Verify the saved checkpoint and use the real epoch history to produce a readable training loss graph. Include validation loss when recorded and keep the raw history.
- **Evaluation:** Reload the new checkpoint and score the fixed evaluation cohort. Check prediction and metric invariants against ground truth, and use a small known-answer fixture for the metric where practical. Apply task-specific performance thresholds when specified.
- **Model selection:** Compare at least two compatible candidates on the same cohort and metric protocol. Record candidate identities, metric direction, the historical comparison or weighted ranking rule, and the tie-break. Verify that the selected checkpoint matches the rule.
- **Model analysis:** Analyze the winner on a meaningful task-specific slice or error category. Run and validate Grad-CAM when the model and task support it. Record the reason when Grad-CAM is skipped.
- **Inference:** Reload the winner through the project's normal prediction path and verify the output on a fixed input against task-specific expectations.

## Optional registry adoption checks

- **Data registry:** Verify the project's actual published dataset using its configured mode. Pull from its registry directory using an immutable version, confirm the project and dataset identity, and supply the restored data to the same run's real training and evaluation. Record the registry version and verify that both stages used the corresponding cohort. A missing directory, incompatible mode, or unusable dataset fails the check.
  - **A, full dataset:** Verify the manifest and restore media, annotations, and metadata from the registry. Resolve the selected files inside the restored dataset.
  - **B, directory index:** Restore the versioned index and metadata, then resolve the media and annotations from the indexed external storage paths.
- Run only the configured data mode. Leave the other mode out of the run. Use the project's published data and report the mode, pinned URI, and training and evaluation evidence.
- **Model registry:** Register the selected checkpoint and its provenance in a test registry. Restore an immutable model version into a fresh directory, verify hashes and the run-to-model link, and reproduce inference through the normal prediction path.
- Enable each check explicitly. The five core stages run without registry access. An enabled check reports its own result and makes the command fail if its criteria are unmet.

## Runner contract

- Provide a workflow object with `training()`, `evaluation()`, `selection()`, `analysis()`, and `inference()`. Each method calls the real project workflow, raises on a failed check, and returns a nonempty JSON-serializable evidence dictionary. Training returns `epochs` from the completed run and `loss_graph` as a path in the evidence directory.
- Call `run(workflow, output)` from the adapter's entry point and use its return value as the process exit code. The runner creates a fresh directory and writes `verification.json` after each stage. Use `plot_loss()` to generate and check a PNG from epoch histories when the project has no existing chart exporter. The plotting helper needs Matplotlib.
- Exit code 0 requires all five checks to pass. Failures return 1 and block dependent stages. Analysis and inference both depend on model selection, so inference can still run after an analysis failure.
- Pass `data_registry` or `model_registry` in `run(workflow, output, optional=...)`. For data adoption, implement `restore_dataset()` to prepare real registry inputs before training and `data_registry()` to verify their use after evaluation. The model registry check needs passing inference to compare the restored model against the selected local checkpoint.

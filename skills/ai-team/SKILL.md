---
name: ai-team
description: Set up, deploy, troubleshoot, or validate the WiseAI eKYC stack (Ekyc Engine or WiseAI AI Engine). Also use for ML pipeline verification, eKYC inference checks, the data registry (lakeFS), the model registry (MLflow), eKYC RHEL container/GPU host prep, NVIDIA GPU process and Docker container lookup, liveness or eKYC session exports, stress testing and JTL analysis (JMeter), and MyDigi performance reports in Notion.
---

# AI Team

When adding a new skill, workflow, or reference to AI_Skills, follow the [workflow writing and publishing guide](references/writing-workflows.md).

Read the workflow that matches the requested outcome before acting. Follow a linked workflow when the task reaches that handoff.

- **Ekyc Engine or WiseAI AI Engine:** Use [eKYC stack deployment](references/ekyc-stack-deploy/workflow.md) for application setup, deployment, troubleshooting, and health checks. Interpret “AI engine” as the eKYC stack when the context is WiseAI deployment.
- **eKYC on RHEL:** Use [RHEL host preparation](references/ekyc-rhel-host-prep/workflow.md) for requested host setup or confirmed container storage or NVIDIA runtime faults.
- Use [GPU Process Containers](../gpu-process-containers/SKILL.md) to match NVIDIA GPU processes to Docker container names.
- Use the [eKYC inference workflow](references/ekyc-inference/workflow.md) to run a document, face, or liveness prediction check.
- **eKYC issue investigation:** Use [Issue Investigation](../issue-investigation/SKILL.md) to extract a session, replay the relevant checks, and summarize the findings in chat.
- **ML Pipeline Verification:** Use the [verification workflow](references/pipeline-verification/workflow.md) to test training, evaluation, model selection, model analysis, inference, and optional registry adoption through a project adapter.
- **Liveness or eKYC session export:** Use the [session extraction workflow](references/extract-session.md) to export stored files and matching database records through Issue Extractor.
- **Data Registry:** Use the [lakeFS workflow](references/data-registry.md) to connect, discover datasets, and download pinned snapshots or issue folders.
- **Model Registry:** Use the [MLflow workflow](references/model-registry.md) to find registered models and their versions.
- **Stress Test:** Use the [JMeter workflow](references/stress-test/workflow.md) to inspect plans, run authorized load tests, or analyze JTL results.
- **MyDigi performance reports in Notion:** Use [MyDigi JMeter reporting](references/mydigi-jmeter-notion-report/workflow.md) to compare existing runs and publish or review reports.

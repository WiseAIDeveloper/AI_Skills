# Project description

This repository maintains reusable agent skills for deployment, host preparation, and performance testing/reporting.

# Getting Started

Read the target skill's `SKILL.md` before changing it. Keep additions concise and project-scoped.

# Architecture

Reusable skills live in `skills/<skill-name>/`, each with its own `SKILL.md`. Use `agents/openai.yaml` for UI metadata, `evals/evals.json` for behavioral cases, and `references/` for detailed guidance.

# Features

- Valid skill metadata and instructions
- General JMeter stress testing with optional MyDigi reference material
- eKYC stack deployment and RHEL container/GPU host preparation
- MyDigi JMeter comparison reports in Notion

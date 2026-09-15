# Project description

This repository maintains reusable agent skills and the root `ai-skills` maintenance skill.

# Getting Started

Read `SKILL.md` before changing the skill. Keep additions concise and project-scoped.

# Architecture

`SKILL.md` is the maintenance entry point. Reusable skills live in `skills/<skill-name>/`, each with its own `SKILL.md`. Use `agents/openai.yaml` for UI metadata and `scripts/`, `references/`, or `assets/` for optional resources.

# Features

- Valid skill metadata and instructions
- General JMeter stress testing with optional MyDigi reference material
- Room for optional bundled resources

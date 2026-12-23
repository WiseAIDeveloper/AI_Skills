# Project description

This repository maintains reusable agent skills for deployment, host preparation, and performance testing/reporting.

# Getting Started

- Read `skills/ai-team/SKILL.md` and the relevant workflow before editing. When adding a skill, workflow, or reference, follow the [writing and publishing guide](skills/ai-team/references/writing-workflows.md).
- The shared checkout is `/home/common/ai-skills`. Codex loads `$ai-team` through a direct link to its skill directory.

  ```sh
  sudo install -d -m 0755 /etc/codex/skills
  sudo ln -sfnT /home/common/ai-skills/skills/ai-team /etc/codex/skills/ai-team
  ```

- From the checkout, run `./scripts/link-codex-skills.sh` to link all standalone skills into `~/.agents/skills/`. Run it again when adding skills. It keeps existing correct links and reports conflicting paths.
- Start a fresh Codex session after adding links or updating a skill.

# Architecture

- `$ai-team` is the Codex entry point. Keep its UI metadata in `agents/openai.yaml`.
- Start each workflow as one Markdown file in `skills/ai-team/references/`. Give it a folder with `workflow.md` once it has supporting guides, scripts, or evals. Reserve `SKILL.md` for the entry point.

# Features

- Session exports via Issue Extractor
- General JMeter stress testing with optional MyDigi reference material
- eKYC stack deployment and RHEL container/GPU host preparation
- MyDigi JMeter comparison reports in Notion

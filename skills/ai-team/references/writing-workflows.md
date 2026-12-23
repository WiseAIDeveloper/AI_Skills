# Writing a new AI Team workflow

- Write instructions in point form. Use one action or rule per bullet.
- Name the action and its target precisely. Include the exact command, path, or condition when it matters.
- Use a numbered list when steps must run in order.
- For each configuration default, instruct the agent to tell the user the setting and selected value before using it. Include defaults inherited from tools or linked workflows. For automatic resolution, announce the mode before running and report the resolved value when known. Keep credentials and secrets out of the announcement.

## Set up a new standalone skill

1. Create `skills/<skill-name>/SKILL.md`.
2. From the checkout root, run `./scripts/link-codex-skills.sh` as the Codex user to register the new skill in `~/.agents/skills/`.
3. Verify that `~/.agents/skills/<skill-name>/SKILL.md` resolves to the new manifest in the checkout.

## Publish each addition

1. Verify the new skill, workflow, or reference and its entry-point links.
2. Stage and commit the new files and the related changes for that addition.
3. Push the commit to the current branch's upstream. Confirm that the push succeeds and report any failure.

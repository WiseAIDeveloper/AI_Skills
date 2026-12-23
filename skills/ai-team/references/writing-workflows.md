# Writing a new AI Team workflow

- Write instructions in point form. Use one action or rule per bullet.
- Name the action and its target precisely. Include the exact command, path, or condition when it matters.
- Use a numbered list when steps must run in order.
- For each configuration default, instruct the agent to tell the user the setting and selected value before using it. Include defaults inherited from tools or linked workflows. For automatic resolution, announce the mode before running and report the resolved value when known. Keep credentials and secrets out of the announcement.

## Publish each addition

1. For a new standalone skill, run `./scripts/link-codex-skills.sh` from the checkout to register it in `~/.agents/skills/`.
2. Verify the new skill, workflow, or reference and its entry-point links.
3. Stage and commit the new files and the related changes for that addition.
4. Push the commit to the current branch's upstream. Confirm that the push succeeds and report any failure.

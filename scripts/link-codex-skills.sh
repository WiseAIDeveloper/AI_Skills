#!/usr/bin/env bash
set -eu

if (( $# > 1 )); then
  printf 'Usage: %s [codex-skills-directory]\n' "$0" >&2
  exit 2
fi

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
destination=${1:-"$HOME/.agents/skills"}
mkdir -p -- "$destination"

status=0
shopt -s nullglob
for manifest in "$repo"/skills/*/SKILL.md; do
  skill_dir=${manifest%/SKILL.md}
  name=${skill_dir##*/}
  if [[ $name == ai-team ]]; then
    continue
  fi

  link="$destination/$name"
  if [[ -L $link && $(readlink -f -- "$link") == "$(realpath -- "$skill_dir")" ]]; then
    printf 'Already linked: %s\n' "$link"
  elif [[ -e $link || -L $link ]]; then
    printf 'Conflict: %s already exists. Expected a link to %s\n' "$link" "$skill_dir" >&2
    status=1
  elif ln -sT -- "$skill_dir" "$link"; then
    printf 'Linked: %s -> %s\n' "$link" "$skill_dir"
  else
    status=1
  fi
done

exit "$status"

#!/usr/bin/env bash
set -o pipefail

snapshot=$(LC_ALL=C nvidia-smi) || exit 1
printf 'GPU\tPID\tTYPE\tPROCESS\tGPU MEMORY\tHOST / CONTAINER\n'

awk '
  /^\| Processes:/ { processes = 1 }
  processes && $1 == "|" && $2 ~ /^[0-9]+$/ && $5 ~ /^[0-9]+$/ {
    process = $7
    for (i = 8; i < NF - 1; i++) {
      process = process " " $i
    }
    printf "%s\t%s\t%s\t%s\t%s\n", $2, $5, $6, process, $(NF - 1)
  }
' <<< "$snapshot" |
while IFS=$'\t' read -r gpu pid type process memory; do
  owner=unknown
  if cgroup=$(cat "/proc/$pid/cgroup" 2>/dev/null); then
    scope_pattern='/docker-([0-9a-f]{64})\.scope(/|$)'
    path_pattern='/docker/([0-9a-f]{64})(/|$)'
    owner=host
    while IFS= read -r path; do
      if [[ $path =~ $scope_pattern || $path =~ $path_pattern ]]; then
        name=$(docker inspect --type container --format '{{.Name}}' "${BASH_REMATCH[1]}" 2>/dev/null)
        owner=${name#/}
        owner=${owner:-unknown}
        break
      fi
    done <<< "$cgroup"
  fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$gpu" "$pid" "$type" "$process" "$memory" "$owner"
done

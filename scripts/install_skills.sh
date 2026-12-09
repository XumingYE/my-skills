#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"

TARGETS=(
  "${HOME}/.agents/skills"
  "${CODEX_HOME:-${HOME}/.codex}/skills"
  "${HOME}/.claude/skills"
)

for target_dir in "${TARGETS[@]}"; do
  mkdir -p "${target_dir}"
  for skill_dir in "${SKILLS_SRC}"/*; do
    [[ -d "${skill_dir}" ]] || continue
    skill_name="$(basename "${skill_dir}")"
    dest="${target_dir}/${skill_name}"
    ln -sfn "${skill_dir}" "${dest}"
    echo "Installed ${skill_name} -> ${dest}"
  done
done

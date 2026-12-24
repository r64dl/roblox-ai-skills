#!/usr/bin/env bash
# Copy the skills into an assistant's skills folder.
#   ./install.sh claude              every skill
#   ./install.sh claude systems ui   only these categories
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
case "${1:-}" in
  claude | codex | cursor | gemini | copilot) target="$HOME/.$1/skills" ;;
  *)
    echo "Usage: ./install.sh claude|codex|cursor|gemini|copilot [category ...]"
    echo "Categories: $(sed -n 's/^  category: //p' "$here"/skills/*/SKILL.md | sort -u | tr '\n' ' ')"
    exit 1
    ;;
esac
shift

mkdir -p "$target"
count=0
for folder in "$here"/skills/*/; do
  name="$(basename "$folder")"
  category="$(sed -n 's/^  category: //p' "$folder/SKILL.md" | head -n 1)"
  if [ "$#" -gt 0 ] && [[ " $* " != *" $category "* ]]; then
    continue
  fi
  rm -rf "${target:?}/$name" # replace an older copy of the same skill
  cp -R "${folder%/}" "$target/$name"
  count=$((count + 1))
done

if [ "$count" -eq 0 ]; then
  echo "No skills matched: $*"
  exit 1
fi
echo "Installed $count skills in $target. Restart your assistant to load them."

#!/bin/sh
# Build one ZIP per skill into dist/. Each ZIP holds the skill folder at its top level.
cd "$(dirname "$0")"
rm -rf dist && mkdir dist
for d in */skills/*/; do
  d=${d%/}; name=$(basename "$d")
  if [ -f "$d/SKILL.md" ]; then (cd "$(dirname "$d")" && zip -qrD "../../dist/$name.zip" "$name" -x '*.DS_Store'); fi
done
ls dist

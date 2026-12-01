#!/bin/sh
# Rebuild each skill's ZIP after a change. The ZIP holds the skill folder at its top level.
cd "$(dirname "$0")"
for d in */; do
  d=${d%/}
  if [ -f "$d/SKILL.md" ]; then rm -f "$d.zip" && zip -qrD "$d.zip" "$d" -x '*.DS_Store'; fi
done

#!/bin/bash
# Every 5 minutes, copy the Z_180 run files to the Office branch z180-run and push, so nothing is lost.
# (The Office .gitignore excludes *.log, so the files are added explicitly with -f.)
SRC="$(cd "$(dirname "$0")" && pwd)"
WT="${OFFICE_RUN_WORKTREE:?set OFFICE_RUN_WORKTREE to a checkout of branch z180-run}"
REL=results/fuglede-dim1/lantern/z180/run
FILES="om_180.bin om_180.ckpt om_180.level omega_par180.log omega_ckpt180.log prop_180.jsonl prop_180.json prop180.log supervisor.log"
while true; do
  mkdir -p $WT/$REL
  cd $WT
  for f in $FILES; do
    if [ -f $SRC/$f ]; then cp -p $SRC/$f $REL/ && git add -f $REL/$f; fi
  done
  if ! git diff --cached --quiet; then
    git commit -q -m "z180 run checkpoint $(date -u +%FT%TZ)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Nkwbm9G7MyjCjJukgxYods"
    for i in 1 2 3 4; do git push -q -u origin z180-run && break || sleep $((2**i)); done
    echo "$(date -u +%FT%TZ) pushed checkpoint $(git rev-parse --short HEAD)"
  fi
  if grep -q "supervisor finished" $SRC/supervisor.log 2>/dev/null && git diff --quiet && git diff --cached --quiet; then echo "persister done" >> $SRC/supervisor.log; break; fi
  sleep 300
done

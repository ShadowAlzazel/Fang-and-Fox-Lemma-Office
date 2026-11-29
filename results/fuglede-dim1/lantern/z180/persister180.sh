#!/bin/bash
# Every 5 minutes, copy the Z_180 run files to the Office branch z180-run and push, so nothing is lost.
# (The Office .gitignore excludes *.log, so files are added explicitly with -f.) The file list is re-read
# every round, so journals created later are picked up.
SRC="$(cd "$(dirname "$0")" && pwd)"
WT="${OFFICE_RUN_WORKTREE:?set OFFICE_RUN_WORKTREE to a checkout of branch z180-run}"
REL=results/fuglede-dim1/lantern/z180/run
while true; do
  mkdir -p $WT/$REL
  cd $SRC
  FILES="$(ls om_180.ckpt om_180.level omega_ckpt180.log omega_par180.log supervisor.log pairs_180.json bounds_pairs_180.json pairs_180*.jsonl pairs_180*.summary.json stage2*.log rest_r*.json 2>/dev/null)"
  cd $WT
  for f in $FILES; do cp -p $SRC/$f $REL/ && git add -f $REL/$f; done
  if ! git diff --cached --quiet; then
    git commit -q -m "z180 run checkpoint $(date -u +%FT%TZ)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Nkwbm9G7MyjCjJukgxYods"
    for i in 1 2 3 4; do git push -q -u origin z180-run && break || sleep $((2**i)); done
    echo "$(date -u +%FT%TZ) pushed checkpoint $(git rev-parse --short HEAD)"
  fi
  if grep -q "supervisor finished" $SRC/supervisor.log 2>/dev/null && tail -1 $SRC/supervisor.log | grep -q "supervisor finished" && git diff --quiet && git diff --cached --quiet; then echo "persister done" >> $SRC/supervisor.log; break; fi
  sleep 300
done

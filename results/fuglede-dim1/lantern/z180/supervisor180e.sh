#!/bin/bash
# Finish the Z_180 census: pool every undecided pair from all journals, re-split, escalate, audit.
cd "$(dirname "$0")"
log() { echo "$(date -u +%FT%TZ) $*" >> supervisor.log; }
log "supervisor E started (fiber lemma first; forced divisors get a third of the limit): $(python3 remaining.py)"
round=0
for spec in "4 1 900" "2 2 3600" "1 4 7200"; do
  set -- $spec; shards=$1; workers=$2; limit=$3; round=$((round+1))
  python3 remaining.py rest_e$round.json > /dev/null
  n=$(python3 -c "import json;print(len(json.load(open('rest_e$round.json'))['pairs']))")
  [ "$n" -eq 0 ] && break
  log "round $round: $n pairs, $shards shards x $workers workers, limit $limit s"
  for ((i=0; i<shards; i++)); do
    SPLIT_GROUPS=1 PAIRS_FILE=rest_e$round.json JOURNAL_TAG=_e$round CPSAT_WORKERS=$workers python3 realize_pairs.py 180 $limit $i $shards >> stage2_e${round}_s$i.log 2>&1 &
  done
  wait
done
AUDIT=$(python3 remaining.py)
log "final audit: $AUDIT"
python3 -c "import json,sys; a=json.loads(sys.argv[1]); sys.exit(0 if a['undecided']==0 and a['candidates']==0 else 1)" "$AUDIT" && log "stage 2 DONE: every pair decided, no candidate" || log "stage 2 NOT complete (see audit)"
log "supervisor finished"

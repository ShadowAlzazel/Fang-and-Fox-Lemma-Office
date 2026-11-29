#!/bin/bash
# Z_180 census, stage 2 over (shadow, size) pairs: exact omega for levels <= 11 (checkpoint), bounds above.
cd "$(dirname "$0")"
log() { echo "$(date -u +%FT%TZ) $*" >> supervisor.log; }
alldone() { for i in 0 1 2 3; do tail -1 stage2_s$i.log 2>/dev/null | grep -q '^DONE' || return 1; done; return 0; }
log "supervisor (pairs) started: $(python3 -c "import json;print(len(json.load(open('pairs_180.json'))['pairs']))") pairs"
log "pass 1: 4 shards x 1 worker, limit 120 s"
for i in 0 1 2 3; do CPSAT_WORKERS=1 python3 realize_pairs.py 180 120 $i 4 >> stage2_s$i.log 2>&1 & done; wait
for limit in 900 3600; do
  alldone && break
  log "retry pass: shards in turn x 4 workers, limit $limit s"
  for i in 0 1 2 3; do tail -1 stage2_s$i.log | grep -q '^DONE' || CPSAT_WORKERS=4 python3 realize_pairs.py 180 $limit $i 4 >> stage2_s$i.log 2>&1; done
done
alldone && log "stage 2 DONE (all shards)" || log "stage 2 INCOMPLETE after all passes"
log "supervisor finished"

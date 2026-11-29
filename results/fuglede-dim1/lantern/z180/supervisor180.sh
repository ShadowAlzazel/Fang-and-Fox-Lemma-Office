#!/bin/bash
# Keeps the Z_180 census going: stage 1 (clique numbers), then stage 2 (realizability), restarting what dies.
cd "$(dirname "$0")"
log() { echo "$(date -u +%FT%TZ) $*" >> supervisor.log; }
log "supervisor started"
while [ ! -s om_180.bin ]; do
  if pgrep -f "omega_par 180" > /dev/null || pgrep -f "omega_ckpt 180" > /dev/null; then sleep 30; continue; fi
  if [ -f om_180.tmp ] && [ "$(stat -c %s om_180.tmp)" -eq 131072 ]; then mv om_180.tmp om_180.bin; break; fi
  log "no clique run alive and no output: starting omega_ckpt (resumes from om_180.ckpt if present)"
  OMP_NUM_THREADS=4 ./omega_ckpt 180 > om_180.ckout 2>> omega_ckpt180.log
  if [ "$(stat -c %s om_180.ckout 2>/dev/null)" -eq 131072 ] 2>/dev/null; then mv om_180.ckout om_180.bin; fi
done
log "stage 1 done: om_180.bin $(stat -c %s om_180.bin) bytes"
for limit in 120 120 600 1800; do
  log "stage 2 pass, time limit $limit s"
  python3 realize_prop.py 180 $limit >> prop180.log 2>&1
  if tail -1 prop180.log | grep -q '^DONE'; then log "stage 2 DONE"; break; fi
done
log "supervisor finished"

#!/bin/bash
# Z_36: fix the top element 35 in A (translation invariance), enumerate the other 35 elements as 8 prefixes x 2^32
cd "$(dirname "$0")"
for wave in "8 9 10 11" "12 13 14 15"; do
  for p in $wave; do ./realized 36 32 $p > realized_out/r36_$p.tmp && mv realized_out/r36_$p.tmp realized_out/r36_$p.txt & done
  wait
done
sort -u realized_out/r36_*.txt > realized_out/r36.txt
echo "N=36 done: $(wc -l < realized_out/r36.txt) realized pairs"

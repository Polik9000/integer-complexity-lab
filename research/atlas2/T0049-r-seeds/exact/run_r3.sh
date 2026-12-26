#!/bin/bash
cd "$(dirname "$0")"
for args in "1 1,1,1 0" "1 1,1,1 1" "2 1,1,1 0" "1 2,1,1 0" "1 1,2,1 0" "1 1,1,2 0"; do
  t0=$(date +%s.%N); python3 lowcost.py $args 0; t1=$(date +%s.%N); echo "  time $(echo "$t1 - $t0" | bc) s"
done

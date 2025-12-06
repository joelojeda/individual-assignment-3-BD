#!/bin/bash

OUTFILE="results_parallel.csv"
RUNS=10
SIZES=(128 256 512 1028)
PROCS=(1 2 3 4 5 6 7 8 16)
SCRIPT="matrix_parallel.py"

echo "n,runs,processes,time_sec,time_per_run_sec,memory_mb" > "$OUTFILE"

for n in "${SIZES[@]}"; do
  for p in "${PROCS[@]}"; do

    echo -e "\n--- Running n=$n, processes=$p ---"

    OUTPUT=$(python3 "$SCRIPT" "$n" "$RUNS" "$p")
    echo "$OUTPUT"

    LINE=$(echo "$OUTPUT" | grep "PythonParallel")

    TIME=$(echo "$LINE"      | grep -oP 'time=\K[\d.]+')
    TIMEPER=$(echo "$LINE"   | grep -oP 'timePerRun=\K[\d.]+')
    MEM=$(echo "$LINE"       | grep -oP 'memoryUsed=\K[\d.]+')

    echo "$n,$RUNS,$p,$TIME,$TIMEPER,$MEM" >> "$OUTFILE"

  done
done

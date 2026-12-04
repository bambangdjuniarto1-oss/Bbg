#!/bin/bash
# Render semua adegan "Bedah Bisnis: Rp400 miliar muter di Bandung tiap Persib main". Pemakaian: bash render/render_ekp.sh OUTDIR [RES] [SAMPLES] [ADEGAN...]
export PSB_TEX=${PSB_TEX:-/tmp/claude-0/-home-user-Bbg/e4570b9b-8bb7-5f4c-a29b-693bb3cf9daa/scratchpad/ekp/tex}
OUT=${1:-out/ekp}; RES=${2:-864x1536}; SMP=${3:-4}; shift 3 2>/dev/null
SC=${@:-$(seq -f "E%02g" 1 26)}
cd "$(dirname "$0")/.."
for s in $SC; do echo "$(date +%H:%M:%S) start $s"; python3 render/scenes_ekp.py -- --scene $s --out "$OUT/$s" --res $RES --samples $SMP 2>&1 | grep -E "DONE|Error|Traceback|line [0-9]"; done
echo "ALL DONE"

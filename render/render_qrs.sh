#!/bin/bash
# Render semua adegan "QRIS: 800 transaksi per detik, bisnisnya dari mana". Pemakaian: bash render/render_qrs.sh OUTDIR [RES] [SAMPLES] [ADEGAN...]
export PSB_TEX=${PSB_TEX:-/tmp/claude-0/-home-user-Bbg/e4570b9b-8bb7-5f4c-a29b-693bb3cf9daa/scratchpad/qrs/tex}
OUT=${1:-out/qrs}; RES=${2:-864x1536}; SMP=${3:-4}; shift 3 2>/dev/null
SC=${@:-$(seq -f "Q%02g" 1 24)}
cd "$(dirname "$0")/.."
for s in $SC; do echo "$(date +%H:%M:%S) start $s"; python3 render/scenes_qrs.py -- --scene $s --out "$OUT/$s" --res $RES --samples $SMP 2>&1 | grep -E "DONE|Error|Traceback"; done
echo "ALL DONE"

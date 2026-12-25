#!/bin/bash
# Render semua adegan "Bedah Bisnis: Manchester United: pendapatan rekor, tapi juru kunci saat Natal". Pemakaian:
#   bash render/render_mun.sh OUTDIR [RES] [SAMPLES] [ADEGAN...]
export PSB_TEX=${PSB_TEX:-/tmp/claude-0/s/657525857306/scratchpad/mun/tex}
OUT=${1:-out/mun}; RES=${2:-864x1536}; SMP=${3:-4}; shift 3 2>/dev/null
SC=${@:-$(seq -f "S%02g" 1 15)}
cd "$(dirname "$0")/.."
for s in $SC; do echo "$(date +%H:%M:%S) start $s"; python3 render/scenes_mun.py -- --scene $s --out "$OUT/$s" --res $RES --samples $SMP ${FRAMES:+--frames $FRAMES} 2>&1 | grep -E "DONE|Error|Traceback|line [0-9]"; done
echo "ALL DONE"

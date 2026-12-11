#!/bin/bash
# Render semua adegan "Bedah Bisnis: Gorengan, tepung & bisnis dekat kekuasaan". Pemakaian:
#   bash render/render_tpg.sh OUTDIR [RES] [SAMPLES] [ADEGAN...]
export PSB_TEX=${PSB_TEX:-/tmp/claude-0/s/657525857306/scratchpad/tpg/tex}
OUT=${1:-out/tpg}; RES=${2:-864x1536}; SMP=${3:-4}; shift 3 2>/dev/null
SC=${@:-$(seq -f "T%02g" 1 26)}
cd "$(dirname "$0")/.."
for s in $SC; do echo "$(date +%H:%M:%S) start $s"; python3 render/scenes_tpg.py -- --scene $s --out "$OUT/$s" --res $RES --samples $SMP ${FRAMES:+--frames $FRAMES} 2>&1 | grep -E "DONE|Error|Traceback|line [0-9]"; done
echo "ALL DONE"

#!/bin/bash
# Render semua adegan "Bedah Bisnis: Paket BBQ malam tahun baru". Pemakaian:
#   bash render/render_jbt.sh OUTDIR [RES] [SAMPLES] [ADEGAN...]
export PSB_TEX=${PSB_TEX:-/tmp/claude-0/s/657525857306/scratchpad/jbt/tex}
OUT=${1:-out/jbt}; RES=${2:-864x1536}; SMP=${3:-4}; shift 3 2>/dev/null
SC=${@:-$(seq -f "J%02g" 1 25)}
cd "$(dirname "$0")/.."
for s in $SC; do echo "$(date +%H:%M:%S) start $s"; python3 render/scenes_jbt.py -- --scene $s --out "$OUT/$s" --res $RES --samples $SMP ${FRAMES:+--frames $FRAMES} 2>&1 | grep -E "DONE|Error|Traceback|line [0-9]"; done
echo "ALL DONE"

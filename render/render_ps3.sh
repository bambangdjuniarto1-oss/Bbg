#!/bin/bash
# Render semua adegan "Bedah Bisnis: Persib: hadiah juara cuma cukup gaji sebulan". Pemakaian:
#   bash render/render_ps3.sh OUTDIR [RES] [SAMPLES] [ADEGAN...]
export PSB_TEX=${PSB_TEX:-/tmp/claude-0/s/657525857306/scratchpad/ps3/tex}
OUT=${1:-out/ps3}; RES=${2:-864x1536}; SMP=${3:-4}; shift 3 2>/dev/null
SC=${@:-$(seq -f "P%02g" 1 23)}
cd "$(dirname "$0")/.."
for s in $SC; do echo "$(date +%H:%M:%S) start $s"; python3 render/scenes_ps3.py -- --scene $s --out "$OUT/$s" --res $RES --samples $SMP ${FRAMES:+--frames $FRAMES} 2>&1 | grep -E "DONE|Error|Traceback|line [0-9]"; done
echo "ALL DONE"

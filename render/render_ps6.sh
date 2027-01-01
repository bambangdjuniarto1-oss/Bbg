#!/bin/bash
# Render "Persib 2026 dalam angka". Pemakaian: bash render/render_ps6.sh OUTDIR [RES] [SAMPLES] [ADEGAN...]   (bisa dilanjutkan; FRAMES=a-b untuk sebagian)
R=${PS6_ROOT:-/tmp/claude-0/s/657525857306/scratchpad}; export FRK_LIB=${FRK_LIB:-$R/frk/lib} FRK_TEX=${FRK_TEX:-$R/ps6/tex}
OUT=${1:-out/ps6}; RES=${2:-720x1280}; SMP=${3:-2}; shift 3 2>/dev/null
SC=${@:-$(seq -f "S%02g" 1 22)}
cd "$(dirname "$0")/.."
for s in $SC; do echo "$(date +%H:%M:%S) start $s"; python3 render/scenes_ps6.py -- --scene $s --out "$OUT/$s" --res $RES --samples $SMP ${SPARSE:+--sparse} ${FRAMES:+--frames $FRAMES} 2>&1 | grep -E "^(DONE|TODO|RAM)|Error:|Traceback|line [0-9]"; done
echo "ALL DONE"

#!/bin/bash
# Render "Bedah Bisnis: Freekitiw". Pemakaian: bash render/render_frk.sh OUTDIR [RES] [SAMPLES] [ADEGAN...]
# SPARSE=1 : frame ganjil + frame kejutan saja, sisanya diisi render/interp_frk.py (RIFE). Bisa dilanjutkan (frame yang ada dilewati).
R=${FRK_ROOT:-/tmp/claude-0/s/657525857306/scratchpad/frk}; export FRK_LIB=${FRK_LIB:-$R/lib} FRK_TEX=${FRK_TEX:-$R/tex}
OUT=${1:-out/frk}; RES=${2:-720x1280}; SMP=${3:-2}; shift 3 2>/dev/null
SC=${@:-$(seq -f "S%02g" 1 20)}
cd "$(dirname "$0")/.."
for s in $SC; do echo "$(date +%H:%M:%S) start $s"; python3 render/scenes_frk.py -- --scene $s --out "$OUT/$s" --res $RES --samples $SMP ${SPARSE:+--sparse} ${FRAMES:+--frames $FRAMES} 2>&1 | grep -E "^(DONE|TODO|RAM)|Error:|Traceback|line [0-9]"; done
echo "ALL DONE"

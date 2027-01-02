#!/bin/bash
# bash render.sh <tekstur> <out>  : semua kunci, satu proses, bisa dilanjut
cd "$(dirname "$0")"; export PYTHONPATH=.
python3 -W ignore adegan.py $1 $2 vol $(python3 jadwal.py vol) 360 48
for m in pantul hdri tekstur normal dasar air; do python3 -W ignore adegan.py $1 $2 $m $(python3 jadwal.py $m) 1080 $([ $m = dasar ] && echo 6 || echo 8); done; echo BERES

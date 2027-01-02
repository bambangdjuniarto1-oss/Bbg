#!/bin/bash
# bash enkode.sh <master.mov> <dir hasil> [kbps]: versi kecil (2 lintasan, <= 3 MB) + HD
set -e; M=$1; D=$2; K=${3:-620}; W=$(mktemp -d)
V="-c:v libx265 -pix_fmt yuv420p -tag:v hvc1"; A="-c:a aac -movflags +faststart"
ffmpeg -v error -y -i $M $V -preset medium -crf 18 -x265-params log-level=error $A -b:a 192k "$D/Reels_1080x1920_HD.mp4" &
(cd $W; ffmpeg -v error -y -i $M -vf hqdn3d=1.5:1.5:4:4 $V -preset medium -b:v ${K}k -x265-params pass=1:log-level=error -an -f null -
ffmpeg -v error -y -i $M -vf hqdn3d=1.5:1.5:4:4 $V -preset medium -b:v ${K}k -x265-params pass=2:log-level=error $A -b:a 80k "$D/Reels_1080x1920.mp4")
wait; rm -rf $W; echo SELESAI

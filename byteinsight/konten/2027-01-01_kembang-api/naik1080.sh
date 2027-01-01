# bersihkan kotak kompresi lalu naikkan ke 1080p. bash naik1080.sh <video> <folder keluaran>
mkdir -p "$2"; ffmpeg -loglevel error -y -i "$1" -vf "deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=2:1.6:5:5,scale=1080:1920:flags=lanczos+accurate_rnd,cas=0.35,gradfun=2.2:20" -q:v 1 -qmin 1 "$2/%04d.jpg"

#!/bin/bash
# monter.sh page.html voix sortie.mp4 durée bascule-musique dossier-temporaire python
set -e; cd "$(dirname "$0")"; rm -rf "$6/im"; mkdir -p "$6/im"
"$7" musique.py "$6/mus.wav" $4 $5 & node rendu.js $1 "$6/im" 30; wait
ffmpeg -v error -y -framerate 30 -i "$6/im/%05d.jpg" -i "$2" -i "$6/mus.wav" -filter_complex "[1:a]aformat=channel_layouts=stereo:sample_rates=48000,adelay=300:all=1,loudnorm=I=-15:TP=-2,aresample=48000,apad=whole_dur=$4,asplit[v][s];[2:a]volume=0.5[m];[m][s]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[d];[v][d]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=false,atrim=0:$4[a]" -map 0:v -map "[a]" -t $4 -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$3"

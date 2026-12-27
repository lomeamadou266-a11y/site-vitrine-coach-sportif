#!/bin/bash
# creer.sh <video source> <dossier des textes png + m.wav> <sortie.mp4>
f(){ echo "[$1:v]format=rgba,fade=in:st=$2:d=1:alpha=1[t$1];"; }
ffmpeg -v error -y -i "$1" $(for i in a b c d; do echo "-loop 1 -framerate 24 -t 22.54 -i $2/$i.png"; done) -i "$2/m.wav" -filter_complex "
[0:v]scale=1080:1920:flags=lanczos,setsar=1,eq=brightness=-0.05:saturation=1.08,format=yuv420p[x0];
$(f 1 0.3)$(f 2 1.8)$(f 3 6.5)$(f 4 10)
[x0][t1]overlay[x1];[x1][t2]overlay[x2];[x2][t3]overlay[x3];[x3][t4]overlay,format=yuv420p[v];
[5:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]" -map "[v]" -map "[a]" -t 22.5 -r 24 -c:v libx264 -preset fast -crf 19 -profile:v high -c:a aac -b:a 192k -movflags +faststart "$3"

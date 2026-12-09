#!/bin/bash
# ./montar.sh v1-luta luta [sfx...]  -> video/<nome>.mp4 (1080x1920, 30fps, com trilha)
set -e; N=$1; E=$2; shift 2; F=${FRAMES:-frames}; mkdir -p video
python3 trilha.py $E $F/$N.wav "$@"
ffmpeg -v error -y -framerate 30 -i $F/$N/%04d.jpg -i $F/$N.wav -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart video/$N.mp4
ls -la video/$N.mp4

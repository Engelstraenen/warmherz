#!/bin/zsh
# 4K-Master assets-roh/video/4k/<n>.mp4 -> neu/assets/video/<n>.mp4 (3840, Desktop) + <n>-m.mp4 (1920, Handy)
# Aufruf: tools/vid4k.sh f1 scroll | tools/vid4k.sh f2 loop   (scroll = dichte Keyframes zum Spulen)
cd "${0:A:h}/.."
n=$1; src=assets-roh/video/4k/$n.mp4; out=neu/assets/video/$n
if [[ "$2" == loop ]]; then g=30; else g=6; fi
ffmpeg -v error -y -i $src -an -r 30 -vf "unsharp=5:5:${SHARP:-0.5}" -c:v libx264 -preset slow -crf ${CRF:-22} -g $g -keyint_min 1 -pix_fmt yuv420p -movflags +faststart $out.mp4
ffmpeg -v error -y -i $src -an -r 30 -vf "scale=1920:-2:flags=lanczos,unsharp=5:5:${SHARP:-0.5}" -c:v libx264 -preset slow -crf 23 -g $g -keyint_min 1 -pix_fmt yuv420p -movflags +faststart $out-m.mp4
rm -f $out-720.mp4
ls -la $out.mp4 $out-m.mp4 | awk '{print $5, $9}'

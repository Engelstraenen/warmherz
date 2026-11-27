#!/bin/zsh
# 720P-Filme -> 4K (3840x2160): Real-ESRGAN x2plus auf der Apple-GPU, dann bicubic auf 3840. Kostenlos, lokal.
# Aufruf: tools/upscale4k.sh f1 f2 f3   (Quelle assets-roh/video/<n>.mp4 -> assets-roh/video/4k/<n>.mp4)
cd "${0:A:h}/.."
C=~/Library/Caches/video-upscale
PY=${UPSCALE_PY:-$C/venv/bin/python}
for n in "$@"; do
  echo "== $n $(date +%H:%M)"
  $PY tools/upscale_vid.py --gewichte $C/RealESRGAN_x2plus.pth --in assets-roh/video/$n.mp4 --out assets-roh/video/4k/$n.mp4 --breite 3840 || exit 1
done
echo "ALLE FERTIG $(date +%H:%M)"

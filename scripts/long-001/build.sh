#!/bin/bash
# python3 batch.py 2000; python3 pick.py; echo SEED > seed.txt; python3 draw.py 0 1 2 3 4 5 6 7 8; python3 audio.py; then this
set -e
for i in 0 1 2 3 4 5 6 7 8; do echo "file seg$i.mp4"; done > list.txt
I=$(ffmpeg -hide_banner -i a.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}')
G=$(python3 -c "print(-13.8-($I))")
ffmpeg -y -loglevel error -f concat -i list.txt -i a.wav -map 0:v -map 1:a -c:v copy -af "volume=${G}dB,aresample=192000,alimiter=limit=0.75:level=false:attack=2:release=60,aresample=48000" -c:a aac -b:a 192k -movflags +faststart ../../long/001-shape-games.mp4

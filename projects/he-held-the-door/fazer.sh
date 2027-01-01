#!/bin/bash
# Refaz o vídeo inteiro: vozes, imagem (4 partes), acabamento, trilha e capa.
set -e; cd "$(dirname "$0")"
S=${SKILL:-$HOME/.claude/skills/directing-stickman-videos}; B=$(ls $HOME/.local/share/directing-stickman-videos/runtime-v1/*/b14/bin/python)
W=render/b14; mkdir -p $W; rm -f $W/*.mp4 $W/cues.json $W/effects.json $W/voice/*.wav
P=../../.voz/venv/bin/python; [ -f render/vozes/26.wav ] || $P vozes.py   # apague render/vozes para gerar falas novas
$P montar.py
pids=; for i in 0 1 2 3; do FAIXA=$i/4 $B filme.py --project $W --output $W/p$i.mp4 & pids="$pids $!"; done; for p in $pids; do wait $p; done
printf "file p%d.mp4\n" 0 1 2 3 > $W/l.txt; ffmpeg -v error -y -f concat -i $W/l.txt -c copy $W/picture.mp4
$B acabamento.py --project $W; T=$(python3 -c "import json;print(json.load(open('$W/request.json'))['seconds'])")
$P sons.py $W
ffmpeg -v error -y -i $W/final.mp4 -stream_loop -1 -i $S/assets/b-audio-library/audio/music/bgm-heartbreaking.mp3 -i $W/sons.wav -filter_complex "[1:a]aresample=48000,atrim=0:$T,volume=7dB,afade=t=in:d=0.3,afade=t=out:st=$((T-1)):d=0.8[m];[2:a]volume=-4dB[s];[0:a]asplit[a][k];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=350[d];[a][d][s]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.8:level=0,aresample=48000[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 192k -movflags +faststart render/video.mp4
cp $W/final.srt render/legendas.srt
C=$(python3 -c "import json;print([c['start']+(c['end']-c['start'])*.55 for c in json.load(open('$W/cues.json')) if c['text']=='His arms gave up.'][0])")
ffmpeg -v error -y -ss $C -i $W/picture.mp4 -frames:v 1 $W/capa_a.png
$B capa.py $W $S/assets/fonts/ArchivoBlack.ttf

#!/bin/bash
# Refaz o vídeo inteiro: vozes, imagem (4 partes), acabamento, trilha e capa.
set -e; cd "$(dirname "$0")"
S=${SKILL:-$HOME/.claude/skills/directing-stickman-videos}; B=$(ls $HOME/.local/share/directing-stickman-videos/runtime-v1/*/b14/bin/python)
W=render/b14; mkdir -p $W; rm -f $W/*.mp4 $W/cues.json $W/effects.json $W/voice/*.wav
P=../../.voz/venv/bin/python; [ -f render/vozes/23.wav ] || $P vozes.py   # apague render/vozes para gerar falas novas
$P montar.py
pids=; for i in 0 1 2 3; do FAIXA=$i/4 $B filme.py --project $W --output $W/p$i.mp4 & pids="$pids $!"; done; for p in $pids; do wait $p; done
printf "file p%d.mp4\n" 0 1 2 3 > $W/l.txt; ffmpeg -v error -y -f concat -i $W/l.txt -c copy $W/picture.mp4
$B acabamento.py --project $W; T=$(python3 -c "import json;print(json.load(open('$W/request.json'))['seconds'])")
ffmpeg -v error -y -i $W/final.mp4 -stream_loop -1 -i $S/assets/b-audio-library/audio/music/bgm-decisions.mp3 -filter_complex "[1:a]aresample=48000,atrim=0:$T,volume=-9dB,afade=t=in:d=0.3,afade=t=out:st=$((T-1)):d=0.8[m];[0:a]asplit[a][k];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=350[d];[a][d]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=0,aresample=48000[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 192k -movflags +faststart render/video.mp4
cp $W/final.srt render/legendas.srt; ffmpeg -v error -y -ss 2.2 -i $W/picture.mp4 -frames:v 1 $W/capa0.png
$B - <<P
from PIL import Image,ImageDraw,ImageFont
im=Image.open('$W/capa0.png').convert('RGB');d=ImageDraw.Draw(im);F='$S/assets/fonts/ArchivoBlack.ttf'
for y,t,s,c in((135,'NÃO ABRA',160,'#ffd34d'),(282,'NEM SE FOR SUA MÃE',78,'#ffffff')):
    d.text((540,y),t,font=ImageFont.truetype(F,s),anchor='mm',fill=c,stroke_width=14,stroke_fill='#1b1116')
im.save('render/capa.png')
P

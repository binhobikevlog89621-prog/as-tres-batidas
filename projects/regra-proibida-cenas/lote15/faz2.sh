set -e
K=$1; D=$(python3 -c "import json;d=json.load(open('$K/voz.json'))['duracao']+.55;print(round(d*30)/30)"); M=$(python3 -c "print(round($D*15)/30)")
python3 som.py $K $D
P=$K node go.mjs v $K/p1.part.mp4 0 $M >/dev/null & A=$!; P=$K node go.mjs v $K/p2.part.mp4 $M $D >/dev/null; wait $A
printf "file p1.part.mp4\nfile p2.part.mp4\n" > $K/l.txt
ffmpeg -y -loglevel error -f concat -i $K/l.txt -i $K/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t $D -movflags +faststart $K/tmp.mp4 && mv $K/tmp.mp4 $K/final.mp4
ffmpeg -y -loglevel error -sseof -0.05 -i $K/final.mp4 -frames:v 1 -update 1 $K/capa.jpg
echo $K $(ffprobe -v error -show_entries stream=codec_name,duration,nb_frames -of csv=p=0 $K/final.mp4) $(stat -c %s $K/final.mp4) $(ffmpeg -hide_banner -i $K/final.mp4 -af ebur128 -f null - 2>&1 | grep -E "^ +I:")

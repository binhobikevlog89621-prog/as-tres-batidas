set -e
K=$1; D=$(python3 -c "import json;d=json.load(open('$K/voz.json'))['duracao']+.55;print(round(d*30)/30)"); M=$(python3 -c "print(round($D*15)/30)")
python3 som.py $K $D
P=$K node go.mjs v $K/p1.part.mp4 0 $M & A=$!; P=$K node go.mjs v $K/p2.part.mp4 $M $D; wait $A
printf "file p1.part.mp4\nfile p2.part.mp4\n" > $K/l.txt
ffmpeg -y -loglevel error -f concat -i $K/l.txt -i $K/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $K/final.mp4
P=$K node go.mjs c $K/capa.png; ffmpeg -y -loglevel error -i $K/capa.png -q:v 2 $K/capa.jpg
ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames -of csv=p=0 $K/final.mp4; ls -la $K/final.mp4

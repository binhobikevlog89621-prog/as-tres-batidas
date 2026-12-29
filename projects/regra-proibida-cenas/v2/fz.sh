set -e
K=mao; D=62.65; M=31.0; export FPS=60 P=mao
node go.mjs v $K/p1.part.mp4 0 $M & A=$!; node go.mjs v $K/p2.part.mp4 $M $D; wait $A
printf "file p1.part.mp4\nfile p2.part.mp4\n" > $K/l.txt
ffmpeg -y -loglevel error -f concat -i $K/l.txt -i $K/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t $D -movflags +faststart $K/tmp.mp4 && mv $K/tmp.mp4 $K/final.mp4
echo PRONTO

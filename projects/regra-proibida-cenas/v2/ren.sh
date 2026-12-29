P=$1; M=$2; D=$3; export P; node go.mjs v $P/p1.mp4 0 $M & node go.mjs v $P/p2.mp4 $M $D & wait
printf "file p1.mp4\nfile p2.mp4\n" > $P/l.txt
ffmpeg -y -loglevel error -f concat -i $P/l.txt -i $P/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t $D -movflags +faststart $P/final.mp4; touch $P/ok

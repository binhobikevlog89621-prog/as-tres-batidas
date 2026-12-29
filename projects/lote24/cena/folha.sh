python3 monta.py
f(){ rm -rf q/$1; mkdir -p q/$1; node go.mjs $1 q q/$1 && ffmpeg -y -v error -i q/$1/%02d.jpg -vf "scale=300:-1,tile=${2:-9}x2" -frames:v 1 -q:v 5 q/$1.jpg; }
export -f f; printf "%s\n" "$@" | xargs -P 3 -I{} bash -c 'f {}'

cd "$(dirname "$0")"; for r in "$@"; do python3 narrar.py $r video out/$r.mp4 && python3 narrar.py $r capa capas/$r.jpg; done

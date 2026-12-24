#!/bin/bash
# usage: render3.sh slug  - full quality (RES=100 SAMPLES=16), two parallel halves, resumable; then compose + fsheet + DONE
cd /home/claude/batch/$1 || exit 1
cat lib_part.py common_part.py shots_part.py main_part.py > scenes.py
export RESUME=1 RES=100 SAMPLES=16
mapfile -t HALVES < <(python3 - <<'P'
import json
sh=sorted(json.load(open('timeline.json'))['shots'], key=lambda s:-s['frames'])
a,b,ta,tb=[],[],0,0
for s in sh:
    if ta<=tb: a.append(s['shot']); ta+=s['frames']
    else: b.append(s['shot']); tb+=s['frames']
print(' '.join(a)); print(' '.join(b))
P
)
run() { for s in $1; do mkdir -p frames/$s; xvfb-run -a -s "-screen 0 1280x1024x24" blender -b -P scenes.py -- $s > render_$s.log 2>&1; done; }
run "${HALVES[0]}" & run "${HALVES[1]}" & wait
python3 - <<'P' || exit 1
import json,os
for s in json.load(open('timeline.json'))['shots']:
    n=len([f for f in os.listdir('frames/'+s['shot']) if os.path.getsize('frames/'+s['shot']+'/'+f)>0])
    if n < s['frames']: print('MISSING', s['shot'], n, s['frames']); raise SystemExit(1)
P
/opt/shorts-venv/bin/python compose.py --out /home/claude/batch/$1/out.mp4 > compose.log 2>&1
ffmpeg -v error -y -i out.mp4 -vf "fps=1/4,scale=216:384,tile=6x2" -frames:v 1 fsheet.png
echo done > DONE

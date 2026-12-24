#!/bin/bash
# usage: stills.sh slug shot:frame ...   -> stills/sheet.png
cd /home/claude/batch/$1; shift; mkdir -p stills
cat lib_part.py common_part.py shots_part.py main_part.py > scenes.py
for a in "$@"; do s=${a%%:*}; f=${a##*:}; xvfb-run -a -s "-screen 0 1280x1024x24" blender -b -P scenes.py -- $s --still $f --preview > stills/log_$s.txt 2>&1 & done; wait
python3 - "$@" <<'P'
import sys
from PIL import Image
ims=[]
for a in sys.argv[1:]:
    s,f=a.split(':')
    try: ims.append(Image.open(f'stills/{s}_{int(f):04d}.png'))
    except Exception as e: print('MISSING',a)
h=420; ims=[i.resize((int(i.width*h/i.height),h)) for i in ims]
cols=min(5,len(ims)); rows=(len(ims)+cols-1)//cols; w=ims[0].width
sh=Image.new('RGB',(w*cols,h*rows))
for k,i in enumerate(ims): sh.paste(i,((k%cols)*w,(k//cols)*h))
sh.save('stills/sheet.png')
P
grep -l "Error\|Traceback" stills/log_*.txt && grep -h -A5 "Traceback\|Error" stills/log_*.txt | head -30

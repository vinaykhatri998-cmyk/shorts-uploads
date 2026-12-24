Batch tools for making Shorts in /home/claude/batch (rebuilt 2026-12-24 after a workspace reset).
Restore: bash pipeline/setup.sh; mkdir -p /home/claude/batch/_base; cp pipeline/batch/*.sh /home/claude/batch/;
cp pipeline/{lib_part.py,common_part.py,main_part.py,compose.py,timeline.py,kokoro_vo.py,LilitaOne.ttf} /home/claude/batch/_base/.
New Short: new.sh <slug>; copy the latest topics/<slug>/shots_part.py as the helper base; write story.json;
/opt/shorts-venv/bin/python kokoro_vo.py; python3 timeline.py; stills.sh <slug> shot:frame ...; render3.sh <slug>; publish.sh <slug>.

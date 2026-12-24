#!/bin/bash
# usage: publish.sh slug  - queue out.mp4 in the repo (ready/ + QUEUE.md), save scripts under topics/, copy to project files
set -e
S=$1; B=/home/claude/batch/$S; R=/home/claude/shorts-uploads
cd $R && git pull -q
cp $B/out.mp4 how-it-evolved/ready/$S.mp4
python3 - "$S" "$B" <<'P'
import json,sys
s,b=sys.argv[1],sys.argv[2]
st=json.load(open(b+'/story.json'))
j={"title":st.get("upload_title",st["title"]),"description":st["description"],"tags":st["tags"],
   "video_path":f"how-it-evolved/ready/{s}.mp4","url":f"https://vinaykhatri998-cmyk.github.io/shorts-uploads/how-it-evolved/ready/{s}.mp4"}
json.dump(j,open(f'how-it-evolved/ready/{s}.json','w'),ensure_ascii=False,indent=1)
q=open('how-it-evolved/ready/QUEUE.md').read()
if f"- [ ] {s} |" not in q:
    open('how-it-evolved/ready/QUEUE.md','a').write(f"- [ ] {s} | {st['title']}\n")
P
mkdir -p topics/$S && cp $B/story.json $B/shots_part.py topics/$S/
git add how-it-evolved/ready/$S.mp4 how-it-evolved/ready/$S.json how-it-evolved/ready/QUEUE.md topics/$S
git commit -qm "Queue $S

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DNgMQgXCNQ4JBet2miaHkV"
for i in 1 2 3 4; do git push -q origin videos && break; sleep $((i*5)); done
mkdir -p /mnt/project-files/how_it_evolved/$S && cp $B/out.mp4 /mnt/project-files/how_it_evolved/$S/how_${S}_evolved.mp4
echo "published $S"

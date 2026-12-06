#!/bin/bash
# Caption-free cover (§3p, §3t formula: number + name + stakes): snapshot a copy of index.html at 2.2 s with the
# word-by-word captions hidden and a 3-line title added. Writes pm01-cover.jpg. The cover/ copy is generated.
set -e; rm -rf cover && mkdir cover && cp -r assets hyperframes.json package.json meta.json cover/
python3 - <<'PY'
s = open('index.html').read()
s = s.replace('</style>', "#root .cap{display:none!important}#cov{position:absolute;left:60px;top:150px;z-index:12;font:900 128px/1 'Inter',sans-serif;color:#fff;letter-spacing:-3px;text-shadow:0 8px 0 rgba(0,0,0,.4)}#cov b{display:inline-block;background:#e01b24;color:#fff;padding:4px 22px;border-radius:14px;border:8px solid #fff;margin-top:14px;text-shadow:none}</style>")
s = s.replace('<div id="cam">', '<div id="cov">POST + BAR<br><b>1–1</b></div><div id="cam">')
open('cover/index.html', 'w').write(s)
PY
cd cover && node /home/user/portfolio/.claude/skills/hyperframes/scripts/plugin-cli.mjs snapshot --at 2.2 2>&1 | grep -o '/[^ ]*frame-[^ ]*png' | head -1 > ../.cover_path
cd .. && ffmpeg -v error -y -i "$(cat .cover_path)" -q:v 2 pm01-cover.jpg && rm .cover_path && echo ok

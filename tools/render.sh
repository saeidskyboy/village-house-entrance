#!/usr/bin/env bash
# Regenerate the SVG drawings and render PNGs with headless Chrome.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/draw.py
for svg in plan.svg cutaway.svg front.svg; do
  read -r w h < <(python3 -c "import re;t=open('$svg').read(400);print(*re.search(r'width=\"(\d+)\" height=\"(\d+)\"',t).groups())")
  google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars --force-device-scale-factor=2 \
    --window-size="$w,$h" --screenshot="${svg%.svg}.png" "file://$PWD/$svg" >/dev/null 2>&1
done
ls -la ./*.png

# Outside porch options B/C/D — WebGL screenshots, needs internet for the Three.js CDN
for o in b c d; do for v in 3d cut plan; do
  google-chrome --headless=new --no-sandbox --use-angle=swiftshader --enable-unsafe-swiftshader \
    --hide-scrollbars --window-size=1600,1000 --virtual-time-budget=30000 \
    --screenshot="porch-$o-$v.png" "file://$PWD/porch-3d.html?opt=$o&view=$v" >/dev/null 2>&1
done; done

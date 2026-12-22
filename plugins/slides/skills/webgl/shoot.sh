#!/bin/bash
# Screenshot every scene of a deck into one contact sheet.
# usage: shoot.sh <deck.html> <scene count> <out dir> [width height]
set -euo pipefail
deck="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; n=$2; mkdir -p "$3"; out="$(cd "$3" && pwd)"; w=${4:-1320}; h=${5:-800}
chrome="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
snap(){ "$chrome" --headless=new --hide-scrollbars --enable-unsafe-swiftshader --allow-file-access-from-files --window-size="$2" \
  --virtual-time-budget=3000 --enable-logging=stderr --screenshot="$3" "$1" 2>&1 | grep 'CONSOLE' || true; }
cols=$(( w > h ? 3 : 5 )); cw=$(( 1980 / cols )); ch=$(( cw * h / w )); imgs=""
for i in $(seq 1 "$n"); do snap "file://$deck?still#$i" "$w,$h" "$out/$i.png"; imgs+="<img src='$i.png' width=$cw height=$ch>"; done
echo "<body style='margin:0;font-size:0'>$imgs" > "$out/sheet.html"
snap "file://$out/sheet.html" "1980,$(( ch * ((n + cols - 1) / cols) ))" "$out/sheet.png"
echo "$out/sheet.png"

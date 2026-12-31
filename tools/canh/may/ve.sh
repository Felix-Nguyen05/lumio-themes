#!/bin/bash
# ve.sh <gói: scene-tet> <tên theme|-> <từ> <tới> <bước> <ra.png|->
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS; T=$(cd "$(dirname "$0")/.." && pwd); A=$LUMIO_PANEL/app/LumioPanel
export CHU=$A/assets TROI=$T/may/thoi-tiet.png
exec java -Djava.awt.headless=true -Dfile.encoding=UTF-8 -Dsun.jnu.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Xmx500m -cp $T/may/cls:$A/build/mot vn.lumio.panel.core.packs.Ve $T/nguon/${1%%-*}s/$1 $T/png/$1 "$2" $3 $4 $5 $6

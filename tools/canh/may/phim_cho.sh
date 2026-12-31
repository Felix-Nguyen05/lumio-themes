#!/bin/bash
# phim_cho.sh <tên> <từ ms> <giây> <ra.mp4>: phim màn chờ không tiếng, 1280x720; bước 66 ms, phát 30 khung (nhanh gấp đôi)
export LC_ALL=C.UTF-8; T=$(cd "$(dirname "$0")/.." && pwd); cd $T
may/ve.sh scene-$1 - $2 $(($2+$3*2000-66)) 66 - | ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 30 -i - -vf "fade=in:0:10" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p $4

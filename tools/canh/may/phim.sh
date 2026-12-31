#!/bin/bash
# phim.sh <tên> <tên theme>: phim giới thiệu có tiếng rồi 6 giây màn chờ, 1280x720
T=$(cd "$(dirname "$0")/.." && pwd); cd $T; n=$1; o=hinh/phim; mkdir -p $o
V="-f rawvideo -pix_fmt bgr24 -s 1280x720"
may/ve.sh intro-$n "$2" 0 4566 33 - | ffmpeg -v error -y $V -r 30 -i - -i nguon/intros/intro-$n/intro.ogg -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -ar 44100 -ac 2 -af apad=whole_dur=4.63 -t 4.63 $o/$n-1.mp4 &
may/ve.sh scene-$n - 20000 25966 33 - | ffmpeg -v error -y $V -r 30 -i - -f lavfi -i anullsrc=r=44100:cl=stereo -vf fade=in:0:12 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -t 6 $o/$n-2.mp4 &
wait

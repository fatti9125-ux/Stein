f="$1"; P="$2"; b=$(basename "$f" .mp4); n=${b%%_*}; mkdir -p $P/fr/$n
ffmpeg -hide_banner -nostats -i "$f" -vf "mpdecimate=hi=768:lo=320:frac=0.33,showinfo,scale=320:180" -vsync vfr -q:v 4 $P/fr/$n/%03d.jpg 2>&1 | grep -o "pts_time:[0-9.]*" | cut -d: -f2 > $P/fr/$n/t.txt

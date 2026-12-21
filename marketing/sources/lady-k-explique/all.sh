SP=/tmp/claude-0/-home-user/d6eccbee-9746-5ac4-8d76-d6d80487bb0b/scratchpad
for e in 1 2 3; do
 rm -rf /tmp/claude-0/ep/f$e; mkdir -p /tmp/claude-0/ep/f$e
 node /tmp/claude-0/ep/rend.mjs $e all /tmp/claude-0/ep/f$e/ 2>&1 | grep ERR
 ffmpeg -y -loglevel error -framerate 30 -i /tmp/claude-0/ep/f$e/%04d.jpg -i /tmp/claude-0/ep/e$e/voice.wav -af "loudnorm=I=-14:TP=-1.5,aresample=44100" -c:v libx264 -pix_fmt yuv420p -crf 18 -preset medium -c:a aac -b:a 160k -shortest -movflags +faststart $SP/lady-k-explique-ep$e-tiktok-1080x1920.mp4
 ffmpeg -y -loglevel error -i $SP/lady-k-explique-ep$e-tiktok-1080x1920.mp4 -filter_complex "[0:v]split[a][b];[a]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,boxblur=30:2,eq=brightness=-0.05[bg];[b]scale=-2:1350[fg];[bg][fg]overlay=(W-w)/2:0" -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a copy -movflags +faststart $SP/lady-k-explique-ep$e-instagram-1080x1350.mp4
 echo done $e
done

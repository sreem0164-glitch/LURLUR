"""릴스 안전 영역 확인 이미지 만들기.
사용: python safe_check.py <영상.mp4> [<저장할.jpg>]
아이폰에서 인스타가 세로를 꽉 채우며 좌우 약 10%를 잘라내고, 아래 약 20%는 캡션·버튼이 덮는다.
그 부분을 어둡게 가린 장면 묶음을 만들어, 가려지지 않은 곳에서 모든 글자가 읽히는지 눈으로 확인한다.
ffmpeg, ffprobe가 PATH에 있어야 한다.
"""
import os, subprocess, sys, tempfile

src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + "_안전확인.jpg"
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout)
n = 10
times = [dur * (i + 0.5) / n for i in range(n)]          # 처음부터 끝까지 고르게 10장면
times[-1] = max(dur - 0.5, 0)                             # 마지막 장면은 꼭 본다
vf = ("scale=1080:1920,"
      "drawbox=0:0:108:ih:black@0.6:t=fill,drawbox=972:0:108:ih:black@0.6:t=fill,"   # 좌우 10%
      "drawbox=0:1536:iw:384:black@0.5:t=fill,"                                       # 아래 20%
      "drawbox=0:0:iw:150:black@0.3:t=fill,scale=324:-2")                             # 위 150px
tmp = tempfile.mkdtemp()
shots = []
for i, t in enumerate(times):
    p = os.path.join(tmp, f"s{i:02}.jpg")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1", "-vf", vf, p], check=True)
    shots.append(p)
rows = []
for r in range(2):
    row = os.path.join(tmp, f"row{r}.jpg")
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for p in shots[r * 5:(r + 1) * 5]:
        cmd += ["-i", p]
    subprocess.run(cmd + ["-filter_complex", "hstack=5", row], check=True)
    rows.append(row)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", rows[0], "-i", rows[1], "-filter_complex", "vstack=2", out], check=True)
print("저장:", out, "| 장면 시각(초):", ", ".join(f"{t:.1f}" for t in times))

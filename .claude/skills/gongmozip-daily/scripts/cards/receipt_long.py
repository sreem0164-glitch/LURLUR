# 영수증 이미지 제작: HTML로 인쇄면을 만들고 OpenCV로 감열지 질감·구김·그림자를 입힌다
import asyncio, cv2, numpy as np, random
from playwright.async_api import async_playwright
B = '/home/claude/gongmo/cards6/'
F = 'file:///home/claude/gongmo/v6/fs/ngc/package/'
random.seed(3); rng = np.random.default_rng(3)
bars = ''; x = 0
while x < 520:
    w = random.choice([2, 2, 3, 4, 6]); g = random.choice([2, 3, 3, 5])
    bars += f'<rect x="{x}" y="0" width="{w}" height="84"/>'; x += w + g
def row(k, v): return f'<div class="r"><span>{k}</span><span>{v}</span></div>'
HTML = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{F}400.css"><link rel="stylesheet" href="{F}700.css">
<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#fff}}
#r{{width:620px;padding:54px 46px 64px;font-family:'Nanum Gothic Coding',monospace;color:#000;font-size:34px;font-weight:700;line-height:1.3;letter-spacing:-.01em}}
.c{{text-align:center}}.r{{display:flex;justify-content:space-between;padding:8px 0}}
.d{{border-top:3px dashed #000;margin:16px 0}}.s{{font-size:23px}}</style></head><body><div id="r">
<div class="c" style="font-weight:700;font-size:44px;letter-spacing:.12em">공 모 집</div>
<div class="c" style="font-weight:700;font-size:35px;margin-top:10px">12월 공모전 정산</div>
<div class="c s" style="margin-top:12px;font-weight:400">발행일 2026-12-14 (월)</div>
<div class="d"></div>
<div class="r s" style="padding:0;font-weight:400"><span>항목</span><span>개수</span></div>
<div class="d" style="margin-top:12px"></div>
<div class="r s" style="font-weight:400;padding:24px 0"><span>공고 01</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 02</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 03</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 04</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 05</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 06</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 07</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 08</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 09</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 10</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 11</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 12</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 13</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 14</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 15</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 16</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 17</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 18</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 19</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 20</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 21</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 22</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 23</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 24</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 25</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 26</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 27</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 28</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 29</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 30</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 31</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 32</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 33</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 34</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 35</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 36</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 37</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 38</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 39</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 40</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 41</span><span>읽음</span></div><div class="r s" style="font-weight:400;padding:24px 0"><span>공고 42</span><span>읽음</span></div><div class="d"></div>
<div class="r" style="font-size:42px"><span>읽어본 공고</span><span id="n42">42</span></div>{row('전공자·지망생 대상', '-13')}{row('각 잡고 준비해야 하는 대회', '-9')}{row('나라면 패스', '-11')}{row('경품 이벤트', '-2')}{row('학생 팀의 모의 공모전', '-1')}
<div class="d"></div>
<div class="r" style="font-weight:700;font-size:58px;padding:4px 0 0"><span>최종 추천</span><span id="n6">6개</span></div>
<div class="d" style="border-top-style:solid"></div>
<svg width="520" height="84" viewBox="0 0 520 84" preserveAspectRatio="none" style="display:block;margin:20px auto 8px;height:62px">{bars}</svg>
<div class="c s" style="letter-spacing:.3em;font-weight:400">2026 12 42 06</div>
</div></body></html>'''
async def shot():
    open(B + 'rcl.html', 'w', encoding='utf-8').write(HTML)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 700, 'height': 6500}, device_scale_factor=2)
        await pg.goto('file://' + B + 'rcl.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
        await (await pg.query_selector('#r')).screenshot(path=B + 'rcl_raw.png')
        import json; pos = await pg.evaluate("(()=>{const o=document.querySelector('#r').getBoundingClientRect();const f=i=>{const b=document.getElementById(i).getBoundingClientRect();return [b.left-o.left,b.top-o.top,b.width,b.height]};return {n42:f('n42'),n6:f('n6'),W:o.width,H:o.height}})()")
        json.dump(pos, open(B + 'rcl_pos.json', 'w')); await b.close()
asyncio.run(shot())

g = cv2.imread(B + 'rcl_raw.png', 0); H, W = g.shape
ink = (255 - g).astype(np.float32) / 255
# 인쇄 농도: 감열 헤드 세로 줄무늬 + 넓은 얼룩 + 고운 잡음
col = cv2.GaussianBlur(rng.uniform(.86, 1, (1, W)).astype(np.float32), (0, 0), 3)
blot = cv2.resize(rng.uniform(.84, 1.05, (H // 60 + 2, W // 60 + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
ink = cv2.GaussianBlur(ink, (0, 0), .6) * col * blot * rng.uniform(.88, 1, (H, W)).astype(np.float32)
ink = np.clip(ink * 1.32, 0, 1)
# 종이: 미색 + 섬유 잡음 + 말림 음영 + 접힌 자국
paper = np.full((H, W, 3), (244, 250, 253), np.float32)   # BGR
paper += cv2.GaussianBlur(rng.normal(0, 5, (H, W, 1)).astype(np.float32), (0, 0), 1.2)[..., None] if False else cv2.GaussianBlur(rng.normal(0, 5, (H, W)).astype(np.float32), (0, 0), 1.2)[..., None]
yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]; xx = np.linspace(0, 1, W, dtype=np.float32)[None, :]
shade = 1 - .05 * (np.sin(yy * 9.0 + .6) * .5 + .5) - .06 * (xx - .5) ** 2 * 4 * .5
for cy, s in ((.36, 1), (.71, -1)):
    d = (yy - cy) * H
    shade = shade - .10 * np.exp(-(d / 5) ** 2) + s * .05 * np.exp(-((d - 14) / 16) ** 2) - s * .04 * np.exp(-((d + 14) / 16) ** 2)
img = paper * shade[..., None]
inkc = np.array((38, 30, 30), np.float32)
img = img * (1 - ink[..., None]) + inkc * ink[..., None]
# 모양: 가장자리 살짝 휘고 아래로 갈수록 말림, 위아래 절취 톱니
pad = 90
big = np.zeros((H + 2 * pad, W + 2 * pad, 4), np.float32); big[pad:pad + H, pad:pad + W, :3] = img; big[pad:pad + H, pad:pad + W, 3] = 255
a = np.ascontiguousarray(big[..., 3])
for x0 in range(0, W, 22):
    for (y0, sgn) in ((pad, 1), (pad + H, -1)):
        pts = np.array([[pad + x0, y0], [pad + x0 + 11, y0 + sgn * 11], [pad + x0 + 22, y0]], np.int32); cv2.fillPoly(a, [pts], 0)
big[..., 3] = a
Y, X = np.mgrid[0:H + 2 * pad, 0:W + 2 * pad].astype(np.float32)
t = (Y - pad) / H
mx = X + 7 * np.sin(t * 5.2 + .4) + (X - (W / 2 + pad)) * (.035 * np.clip(t - .55, 0, 1) ** 1.5 * 4)
my = Y + 5 * np.sin((X - pad) / W * 3.1) * np.clip(t - .5, 0, 1)
big = cv2.remap(big, mx, my, cv2.INTER_LINEAR, borderValue=0)
cv2.imwrite(B + 'a/receipt_long_flat.png', np.clip(big, 0, 255).astype(np.uint8))
# 그림자: 아래쪽이 더 떠 보이게
al = big[..., 3] / 255
sh = np.zeros_like(al); M = np.float32([[1, 0, 10], [0, 1, 16]]); sh = cv2.warpAffine(al, M, (al.shape[1], al.shape[0]))
sh2 = cv2.warpAffine(al, np.float32([[1, 0, 22], [0, 1, 34]]), (al.shape[1], al.shape[0])) * np.clip((Y - pad) / H - .45, 0, 1) * 1.6
sh = np.clip(cv2.GaussianBlur(sh, (0, 0), 10) * .46 + cv2.GaussianBlur(sh2, (0, 0), 24) * .38, 0, .7)
out = np.zeros_like(big); out[..., 3] = np.clip(al + sh * (1 - al), 0, 1) * 255
out[..., :3] = big[..., :3] * al[..., None] + 20 * (1 - al[..., None])
cv2.imwrite(B + 'a/receipt_long.png', np.clip(out, 0, 255).astype(np.uint8))
print(out.shape)
cv2.imwrite('/tmp/rcl.jpg', cv2.resize(np.clip(out[..., :3] * (out[..., 3:] / 255) + 235 * (1 - out[..., 3:] / 255), 0, 255).astype(np.uint8), None, fx=.45, fy=.45, interpolation=cv2.INTER_AREA))

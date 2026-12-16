# 맨 처음 초록 시안(표지_v16.png) 화면을 그대로 배경으로 쓰고, 옛 글자만 지운 뒤 확정 글자 레이어를 얹는다
import asyncio, cv2, numpy as np
from playwright.async_api import async_playwright
B = '/home/claude/gongmo/cards6/'; O = '/mnt/user-data/outputs/cover_final/'
src = open(B + 'make.py', encoding='utf-8').read(); g = {}; exec(src[:src.index("ID = '")], g); HEAD = g['HEAD']
a = cv2.imread(O + '표지_v16.png'); n = cv2.imread(B + 'a/sc_first.jpg')
def rowbox(im, x0, x1, y0, y1, thr=140):
    m = im[y0:y1, x0:x1].max(2) < thr; ys = np.where(m.any(1))[0]; xs = np.where(m.any(0))[0]
    return x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1
# 1) 영수증 항목 이름 교체 (준비 기간이 긴 대회 → 각 잡고 준비해야 하는 대회)
dx0, dy0, dx1, dy1 = rowbox(a, 456, 705, 250, 278); sx0, sy0, sx1, sy1 = rowbox(n, 440, 705, 279, 309)
print('label', (dx0, dy0, dx1, dy1), (sx0, sy0, sx1, sy1))
P = 5; d = a[dy0 - P:dy1 + P, dx0 - P:dx1 + P]; mk = cv2.dilate((d.max(2) < 200).astype(np.uint8), np.ones((3, 3), np.uint8))
a[dy0 - P:dy1 + P, dx0 - P:dx1 + P] = cv2.inpaint(d, mk, 4, cv2.INPAINT_TELEA)
s = n[sy0 - 2:sy1 + 2, sx0 - 2:sx1 + 2].astype(np.float32); paper = np.median(s.reshape(-1, 3), 0); ratio = np.clip(s / paper, 0, 1) ** .62
h = dy1 - dy0 + 4; w = int(round(ratio.shape[1] * h / ratio.shape[0])); ratio = cv2.GaussianBlur(cv2.resize(ratio, (w, h), interpolation=cv2.INTER_AREA), (0, 0), .55)
x = dx0 - 2; y = dy0 - 2; a[y:y + h, x:x + w] = np.clip(a[y:y + h, x:x + w] * ratio, 0, 255).astype(np.uint8); print('new label right end', x + w)
# 2) 옛 글자 지우기: 왼쪽 손글씨, 옛 보조 문구와 제목
# 격자선은 직선이라, 글자에 가리지 않은 부분에서 선을 찾아 지운 자리에 같은 선을 다시 이어 그린다
orig = a.copy(); gch = orig[..., 1]; base0 = cv2.medianBlur(orig, 31)
tm = np.zeros(a.shape[:2], np.uint8)
def mark(x0, x1, y0, y1, thr, dil):
    tm[y0:y1, x0:x1] = cv2.dilate((orig[y0:y1, x0:x1].min(2) > thr).astype(np.uint8), np.ones((dil, dil), np.uint8))
def erase(x0, x1, y0, y1, thr, dil, rad): mark(x0, x1, y0, y1, thr, dil)
erase(20, 345, 270, 510, 118, 13, 7)
erase(0, 1080, 905, 1240, 92, 19, 9)
paperm = cv2.dilate((orig.min(2) > 150).astype(np.uint8), np.ones((25, 25), np.uint8))
L = ((gch.astype(np.int16) - base0[..., 1]) > 7) & (paperm == 0) & (tm == 0); L = L.astype(np.uint8) * 255
hl = cv2.HoughLines(L, 1, np.pi / 720, 260); keep = []
for rho, th in (hl[:, 0] if hl is not None else []):
    if all(abs(rho - r2) > 34 or abs(th - t2) > .09 for r2, t2 in keep): keep.append((rho, th))
print('grid lines found', len(keep))
ll = np.zeros(a.shape[:2], np.float32); l2 = ll.copy()
for rho, th in keep:
    c, s_ = np.cos(th), np.sin(th); x0, y0 = c * rho, s_ * rho
    cv2.line(ll, (int(x0 - 3000 * s_), int(y0 + 3000 * c)), (int(x0 + 3000 * s_), int(y0 - 3000 * c)), 1.0, 2, cv2.LINE_AA); cv2.line(l2, (int(x0 - 3000 * s_), int(y0 + 3000 * c)), (int(x0 + 3000 * s_), int(y0 - 3000 * c)), 1.0, 5, cv2.LINE_AA)
# 아래 구역: 세로 방향 선은 소실점을 지나므로, 글자 바로 위 줄(y=892)에서 선 위치를 읽어 소실점과 이어 그린다
lb = np.zeros_like(ll); rowm = L[888:897].max(0) > 0; xs = np.where(rowm)[0]; cl = np.split(xs, np.where(np.diff(xs) > 6)[0] + 1) if len(xs) else []
VP = (648.0, -426.0)
for c_ in cl:
    xc = float(c_.mean()); t = (1400 - VP[1]) / (892 - VP[1]); cv2.line(lb, (int(round(xc)), 892), (int(round(VP[0] + (xc - VP[0]) * t)), 1400), 1.0, 5, cv2.LINE_AA)
for rho, th in keep:
    if abs(th - np.pi / 2) < .05: cv2.line(lb, (0, int(rho)), (1080, int(rho)), 1.0, 5, cv2.LINE_AA)
print('bottom lines', len(cl))
yy = np.clip((np.arange(1350, dtype=np.float32)[:, None] - 300) / 800, 0, 1); ll = ll * (1 - yy) + l2 * yy; ll[892:] = lb[892:]; ll = cv2.GaussianBlur(ll, (0, 0), .9)
print([(int(r), round(float(t) * 57.3)) for r, t in keep])
fl = (paperm == 0) & (tm == 0) & (np.arange(1350)[:, None] < 880)
gain = np.median(orig[fl & (L > 0)].astype(np.float32), 0) / np.median(orig[fl & (L == 0)].astype(np.float32), 0); print('line gain', gain)
# 지운 자리의 바탕: 선과 글자를 뺀 바닥을 메운 뒤 부드럽게
hole = cv2.dilate(((tm > 0) | ((L > 0) & (cv2.dilate(tm, np.ones((41, 41), np.uint8)) > 0))).astype(np.uint8), np.ones((5, 5), np.uint8))
flat = cv2.GaussianBlur(cv2.inpaint(orig, hole, 9, cv2.INPAINT_TELEA), (0, 0), 6).astype(np.float32)
flat += np.random.default_rng(2).normal(0, 2.6, flat.shape[:2] + (1,)).astype(np.float32)
re = flat * (1 + (gain - 1) * ll[..., None] * 1.25)
w = cv2.GaussianBlur((cv2.dilate(tm, np.ones((9, 9), np.uint8)) > 0).astype(np.float32), (0, 0), 3)[..., None]
a = np.clip(a * (1 - w) + re * w, 0, 255).astype(np.uint8)
cv2.imwrite(B + 'a/bg_first_clean.png', a)
# 3) 확정 글자 레이어 (그라데이션은 처음 시안에 이미 같은 값으로 들어 있어 다시 얹지 않음)
T = HEAD + '''<style>html,body,.s{background:transparent!important}</style><div class="s">
<div class="a pen" style="left:0;right:0;top:926px;color:#fff;font-size:46px;line-height:1;text-shadow:0 2px 8px rgba(0,0,0,.5)">공모전, 다 나갈 필요 없어요 ㅠ.ㅠ</div>
<div class="a" style="left:0;right:0;top:977.2px;color:#fff;font-weight:700;font-size:96px;line-height:117.5px;letter-spacing:0;text-shadow:0 3px 16px rgba(0,0,0,.4)">12월 공모전 42개 중<br>시간 쓸 만한 6개</div></div></body></html>'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350}); open(B + 'cov11.html', 'w', encoding='utf-8').write(T)
        await pg.goto('file://' + B + 'cov11.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(700)
        await (await pg.query_selector('.s')).screenshot(path=B + 'txt_layer.png', omit_background=True); await b.close()
asyncio.run(main())
t = cv2.imread(B + 'txt_layer.png', cv2.IMREAD_UNCHANGED).astype(np.float32); al = t[..., 3:] / 255
out = np.clip(a * (1 - al) + t[..., :3] * al, 0, 255).astype(np.uint8); cv2.imwrite(B + 'cv11.png', out); cv2.imwrite(O + '표지_합본_최종.png', out)
v16 = cv2.imread(O + '표지_v16.png'); ims = [v16, cv2.imread(B + 'cv9.png'), out]
row = np.full((1350 + 90, 1080 * 3 + 80, 3), 245, np.uint8)
for i, m in enumerate(ims):
    row[90:, i * 1120:i * 1120 + 1080] = m; cv2.putText(row, ['1 FIRST GREEN', '2 NEW', '3 FINAL'][i], (i * 1120 + 330, 62), cv2.FONT_HERSHEY_SIMPLEX, 1.8, (30, 30, 30), 4, cv2.LINE_AA)
cv2.imwrite(O + '표지_합본_비교.jpg', cv2.resize(row, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA), [1, 92])
cv2.imwrite('/tmp/c11.jpg', cv2.resize(row, (1400, 608))); cv2.imwrite('/tmp/f11.jpg', cv2.resize(out, (864, 1080), interpolation=cv2.INTER_AREA))
def bands(im):
    m = (im.min(2) > 236).astype(np.uint8); r = m[900:].sum(1) > 6; o = []; s = None
    for i, v in enumerate(r):
        if v and s is None: s = i
        if not v and s is not None: o.append((s + 900, i + 900)); s = None
    return [x for x in o if x[1] - x[0] > 10]
print(bands(ims[1]), bands(out)); d = np.abs(out[:900].astype(int) - v16[:900].astype(int)).max(2) > 12; ys, xs = np.where(d); print('changed px above 900:', d.sum(), xs.min(), xs.max(), ys.min(), ys.max())

cv2.imwrite('/tmp/z3.png', cv2.resize(out[170:420,380:800],None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC)); cv2.imwrite('/tmp/z4.jpg', np.vstack([a[250:530,0:700], a[900:1250,190:890]]))

cv2.imwrite('/tmp/L.jpg', cv2.resize(L, (540, 675)))

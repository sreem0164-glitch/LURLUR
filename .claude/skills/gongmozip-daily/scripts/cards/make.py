# 공모집 카드뉴스 제작 스크립트 v6
# 고정: 색(#141414 / 흰색 / #ffe45c), 글꼴(Pretendard + 나눔손글씨 펜), 종이 배경, 상단 알약, 계정명, 표지 구성 원칙
# 카드마다 다르게: 포스터 크기·위치, 숫자 강조, 상자 수, 손글씨 수(0~2), 정보 순서 → 카드별 HTML을 직접 쓴다 (공통 함수로 찍어내지 않는다)
import asyncio, cv2, os
from playwright.async_api import async_playwright
B = '/home/claude/gongmo/cards6/'
os.makedirs(B + 'a', exist_ok=True)
SRC = '/home/claude/gongmo/cards5/a/'
for n in ['auction', 'munye', 'jeonse', 'zen', 'amt', 'slogan', 'ddong']:
    cv2.imwrite(B + f'a/{n}.png', cv2.imread(SRC + n + '.png'))
cv2.imwrite(B + 'a/paper.jpg', cv2.imread(SRC + 'paper.jpg'))
d = cv2.imread(SRC + 'dori.png'); cv2.imwrite(B + 'a/dori.png', d[610:1180])   # 모델 얼굴 없는 아래쪽만

F = 'file:///home/claude/gongmo/v6/'
HEAD = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="{F}fs/nanum-pen-script/package/400.css">
<style>
@font-face{{font-family:P;src:url('{F}Pretendard-Regular.otf');font-weight:400}}
@font-face{{font-family:P;src:url('{F}Pretendard-Medium.otf');font-weight:500}}
@font-face{{font-family:P;src:url('{F}Pretendard-SemiBold.otf');font-weight:600}}
@font-face{{font-family:P;src:url('{F}Pretendard-Bold.otf');font-weight:700}}
@font-face{{font-family:P;src:url('{F}Pretendard-ExtraBold.otf');font-weight:800}}
@font-face{{font-family:P;src:url('{F}Pretendard-Black.otf');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#777}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:24px;font-family:P;font-weight:500;letter-spacing:-.025em;color:#141414;word-break:keep-all;text-align:center}}
.in{{background:url(a/paper.jpg) center/cover}}
.a{{position:absolute}}
.pen{{font-family:'Nanum Pen Script';letter-spacing:0;font-weight:400}}
.rh{{position:absolute;top:56px;left:64px;right:64px;display:flex;justify-content:space-between;font-size:26px;font-weight:700;color:#333;border-bottom:2px solid #222;padding-bottom:12px}}
.h{{position:absolute;top:136px;left:40px;right:40px;font-weight:900;font-size:80px;line-height:1.24;letter-spacing:-.045em}}
.h .pen{{font-size:104px;line-height:.9;padding:0 6px}}
.nm{{position:absolute;top:352px;left:40px;right:40px;font-size:33px;font-weight:800}}
.p{{font-size:36px;line-height:1.46;font-weight:500}}
.p b,.sm b{{font-weight:800}}
.sm{{font-size:31px;line-height:1.45;font-weight:500}}
.hl{{background:linear-gradient(transparent 52%,#ffe45c 52%);font-weight:800}}
.ul{{text-decoration:underline;text-decoration-color:#141414;text-decoration-thickness:3px;text-underline-offset:7px;font-weight:800}}
.po{{position:absolute;background-size:cover;background-position:top center;border-radius:8px;box-shadow:0 10px 24px rgba(0,0,0,.22)}}
.scrapw{{position:absolute;filter:drop-shadow(3px 6px 5px rgba(0,0,0,.22))}}
.scrap{{background:#fffdf4;padding:24px 34px 26px;text-align:left;clip-path:polygon(0 4%,5% 0,36% 3%,70% 0,100% 3%,99% 47%,100% 96%,64% 100%,31% 97%,2% 100%,1% 55%)}}
.tape{{position:absolute;width:128px;height:40px;background:rgba(236,208,112,.86);clip-path:polygon(0 0,4% 20%,0 40%,4% 60%,0 80%,3% 100%,100% 100%,96% 80%,100% 60%,96% 40%,100% 20%,97% 0)}}
.hand{{position:absolute;font-family:'Nanum Pen Script';font-size:50px;line-height:1.1;letter-spacing:0;white-space:nowrap}}
.box{{position:absolute;left:64px;right:64px;border-top:2.5px solid #222;padding:14px 4px 0;text-align:left}}
.bk{{font-weight:900;font-size:38px}}
.row{{display:flex;align-items:baseline;padding:9px 0;border-bottom:2px dashed #c4c4c4;font-size:33px}}
.row:last-child{{border-bottom:0}}
.row .k{{flex:0 0 190px;font-weight:800}}
.row .v b{{font-weight:800}}
.id{{position:absolute;left:0;width:100%;bottom:24px;font-size:24px;font-weight:500;color:#555}}
.info{{position:absolute;left:64px;right:64px;font-size:30px;font-weight:600;color:#333;border-top:2.5px solid #222;padding-top:14px}}
</style></head><body>"""
ID = '<div class="id">@gongmo.zip.daily</div>'
PILL = '%%RH%%'

# ---------- 캐릭터 '집이' (폴더) : 표정·소품·배경을 글마다 바꾼다 ----------
def paper(x, y, r, c):
    return f'''<g transform="translate({x},{y}) rotate({r})"><rect x="4" y="6" width="210" height="280" rx="6" fill="rgba(0,0,0,.13)"/><rect width="210" height="280" rx="6" fill="#fff" stroke="#141414" stroke-width="5"/>
<rect x="18" y="20" width="174" height="76" rx="4" fill="{c}"/><rect x="18" y="116" width="150" height="11" rx="5" fill="#c9c9c9"/><rect x="18" y="142" width="174" height="11" rx="5" fill="#c9c9c9"/><rect x="18" y="168" width="120" height="11" rx="5" fill="#c9c9c9"/><rect x="18" y="194" width="160" height="11" rx="5" fill="#c9c9c9"/><rect x="18" y="232" width="70" height="26" rx="5" fill="#141414"/></g>'''

def zipi(pose):
    """pose: 'search'(돋보기로 공고 보는 중)"""
    st = 'stroke="#141414" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"'
    return f'''<g {st}>
<path d="M352,792 v74 M352,866 h-34" fill="none"/><path d="M648,792 v74 M648,866 h34" fill="none"/>
<path d="M262,300 h150 l44,52 h262 a34,34 0 0 1 34,34 v380 a34,34 0 0 1 -34,34 h-456 a34,34 0 0 1 -34,-34 v-432 a34,34 0 0 1 34,-34 z" fill="#f0bf2a"/>
<g transform="translate(300,270) rotate(-7)"><rect width="190" height="210" rx="6" fill="#fff" stroke-width="9"/><rect x="20" y="24" width="150" height="46" fill="#ff8f6b" stroke="none"/></g>
<g transform="translate(500,286) rotate(6)"><rect width="190" height="210" rx="6" fill="#fff" stroke-width="9"/><rect x="20" y="24" width="150" height="46" fill="#7fb3ff" stroke="none"/></g>
<rect x="212" y="420" width="576" height="384" rx="40" fill="#ffe45c"/>
<path d="M788,600 q92,-18 106,-104" fill="none"/>
<path d="M214,620 q-74,20 -96,-58" fill="none"/>
</g>
<g transform="translate(60,318)"><circle cx="86" cy="150" r="78" fill="rgba(255,255,255,.55)" stroke="#141414" stroke-width="15"/><path d="M40,214 l-48,74" stroke="#141414" stroke-width="24" stroke-linecap="round"/><path d="M52,128 q18,-34 54,-30" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>
<ellipse cx="408" cy="590" rx="23" ry="31" fill="#141414"/><ellipse cx="592" cy="590" rx="23" ry="31" fill="#141414"/>
<circle cx="416" cy="578" r="8" fill="#fff"/><circle cx="600" cy="578" r="8" fill="#fff"/>
<ellipse cx="340" cy="652" rx="34" ry="20" fill="#ff9d8a" opacity=".75"/><ellipse cx="660" cy="652" rx="34" ry="20" fill="#ff9d8a" opacity=".75"/>
<path d="M468,652 q32,34 64,0" fill="none" stroke="#141414" stroke-width="11" stroke-linecap="round"/>
<path d="M704,470 q14,26 -4,44 q-22,-16 4,-44z" fill="#9fd3ff" stroke="#141414" stroke-width="6"/>'''

HERO = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1350" style="position:absolute;inset:0;width:1080px;height:1350px">
<rect width="1080" height="1350" fill="#a9d2f5"/><circle cx="540" cy="520" r="470" fill="#bfe0fb"/>
{paper(40, 60, -14, '#ffb3c7')}{paper(820, 40, 12, '#b9e6a8')}{paper(-40, 520, 9, '#ffd27a')}{paper(880, 470, -10, '#c8b8ff')}{paper(400, -120, 4, '#ff8f6b')}
<g transform="translate(40,-10)">{zipi('search')}</g></svg>'''

from hero_c import COVER, SCENE, FILT
S = [COVER]

# ============ 2 부동산경매 : 상 구성이 핵심 → 포스터 왼쪽 + 시상 목록 ============
S.append(f'''<div class="s in">{PILL}<div class="h">낙찰가 <span class="pen">맞히기,</span><br>1등 상금 150만원</div>
<div class="nm">부동산경매 낙찰가 맞추기 전국경연대회</div>
<div class="a p" style="left:40px;right:40px;top:412px">공고된 경매 물건의 낙찰가를 예상해서 제출하면 돼요.</div>
<div class="po" style="left:64px;top:560px;width:330px;height:438px;background-image:url(a/auction.png);transform:rotate(-1.5deg)"></div><div class="tape" style="left:160px;top:540px;transform:rotate(3deg)"></div>
<div class="a" style="left:434px;right:64px;top:552px;text-align:left"><div class="bk">【 총 14명 시상 】</div>
<div style="margin-top:8px"><div class="row"><div class="k" style="flex-basis:160px">대상 1명</div><div class="v"><b>150만원</b> + 1년 이용권</div></div>
<div class="row"><div class="k" style="flex-basis:160px">최우수 1명</div><div class="v">30만원 + 6개월</div></div>
<div class="row"><div class="k" style="flex-basis:160px">우수 2명</div><div class="v">10만원 + 3개월</div></div>
<div class="row"><div class="k" style="flex-basis:160px">장려 10명</div><div class="v">5만원 + 1개월</div></div></div>
<div class="sm" style="margin-top:14px;color:#333">이용권 : 태인경매 전국 이용권<br>접수 : 태인경매 홈페이지</div></div>
<div class="info" style="top:1050px;text-align:center">누구나 · <b style="font-weight:800">1월 14일</b>까지 · 발표 1월 19일</div>
{ID}</div>''')

# ============ 3 도리당 : 숫자 200이 핵심 → 숫자를 크게 ============
S.append(f'''<div class="s in">{PILL}<div class="h">1등보다 <span class="pen">참가상</span>이<br>더 끌리는 공모전</div>
<div class="nm">닭도리탕은 도리당 사진리뷰 공모전</div>
<div class="a" style="left:64px;top:430px;text-align:left"><div style="font-weight:900;font-size:230px;line-height:1;letter-spacing:-.06em"><span style="background:linear-gradient(transparent 58%,#ffe45c 58%)">200</span><span style="font-size:110px">명</span></div>
<div style="font-weight:800;font-size:40px;margin-top:6px">참가상 · 배달의민족 2만원권</div></div>
<div class="po" style="right:64px;top:452px;width:400px;height:203px;background-image:url(a/dori.png);transform:rotate(3deg)"></div>
<div class="a p" style="left:64px;right:64px;top:752px;text-align:left;font-size:38px">1등(100만원)은 1명 추첨이고,<br>참가상은 <span class="hl">선착순</span>이에요.</div>

<div class="box" style="top:1020px;padding:14px 28px 14px"><div class="row"><div class="k">참여 방법</div><div class="v">배민·쿠팡이츠로 도리당 주문 → 사진리뷰</div></div>
<div class="row"><div class="k">기간</div><div class="v"><b>12월 31일</b>까지 · 발표 1월 31일</div></div></div>
{ID}</div>''')

# ============ 4 닭똥집 : 참여 절차가 핵심 → 3단계 ============
def step(n, t, d):
    bl = '' if n == 1 else 'border-left:2px solid #222;'
    return f'<div style="flex:1;{bl}padding:6px 8px 10px"><div class="pen" style="font-size:84px;line-height:.9;color:#e5402b">{n}</div><div style="font-weight:800;font-size:36px;line-height:1.25">{t}</div><div style="font-size:30px;line-height:1.35;margin-top:6px;color:#333">{d}</div></div>'
S.append(f'''<div class="s in">{PILL}<div class="h">닭똥집 골목에서 찍는 숏폼,<br><span class="pen">수상자만</span> 40명</div>
<div class="nm">대구 평화시장 닭똥집명물거리 SNS 숏폼 공모전</div>
<div class="a" style="left:64px;right:64px;top:420px;display:flex;border-top:2.5px solid #222;border-bottom:2.5px solid #222;padding:14px 0">{step(1, '가서 먹기', '닭똥집 골목<br>현장 촬영')}{step(2, '세로 영상', '30~120초<br>1080×1920')}{step(3, '올리고 신청', '계정 태그 +<br>공동작업자 초대')}</div>
<div class="a sm" style="left:64px;right:64px;top:682px">태그 계정 : <b>@ddongzip_daegu</b></div>
<div class="po" style="left:64px;top:768px;width:250px;height:352px;background-image:url(a/ddong.png)"></div>
<div class="a" style="left:354px;right:64px;top:764px;text-align:left"><div class="bk">【 수상 40명 · 총 385만원 】</div>
<div class="p" style="font-size:33px;margin-top:10px">대상 100만원, 최우수 50만원(2명)<br>우수 15만원(3명), 평화상 10만원(8명)<br>바이럴상 10만원, 맛잘알상 2만원(25명)</div>
</div>
<div class="a p" style="left:64px;right:64px;top:1140px;font-size:36px"><b style="color:#e5402b">단점</b> : 상금이 현금이 아닌 <span class="ul">온누리상품권</span>이고, 직접 받으러 가야 해요.</div>
<div class="info" style="top:1222px;border:0;padding:0;text-align:center">개인만 참가 · <b style="font-weight:800">12월 28일</b>까지 · 발표 1월 15일</div>
{ID}</div>''')

# ============ 5 생활문예 : 수상 인원이 핵심 → 시상 표 + 장려 강조 ============
def pr(k, n, v, on=False):
    bg = 'background:#ffe45c;clip-path:polygon(0 9%,3% 0,98% 5%,100% 88%,96% 100%,1% 95%);font-weight:800;' if on else 'border-bottom:2px dashed #c4c4c4;'
    return f'<div style="display:flex;align-items:center;padding:10px 20px;font-size:35px;{bg}"><div style="flex:0 0 130px;font-weight:800">{k}</div><div style="flex:0 0 130px">{n}</div><div>{v}</div></div>'
S.append(f'''<div class="s in">{PILL}<div class="h">수필 한 편에<br><span class="pen">장려상만</span> 50명</div>
<div class="nm">제22회 생활문예대상</div>
<div class="a p" style="left:40px;right:40px;top:412px">주제는 자유,<br>분량은 A4 한 쪽(원고지 10매) 정도예요.</div>
<div class="a" style="left:64px;width:600px;top:566px;text-align:left">{pr('대상', '1명', '300만원')}{pr('금상', '2명', '200만원')}{pr('은상', '3명', '100만원')}{pr('동상', '5명', '50만원')}{pr('장려상', '50명', '10만원', True)}{pr('입선', '100명', '잡지 1년 구독권')}</div>
<div class="po" style="right:64px;top:580px;width:300px;height:424px;background-image:url(a/munye.png);transform:rotate(2deg)"></div><div class="tape" style="right:150px;top:560px;transform:rotate(-5deg)"></div>
<div class="info" style="top:1086px;text-align:center">누구나 · <b style="font-weight:800">2월 15일</b>까지 · 우편, 팩스, 홈페이지 접수 · 발표 3월 말</div>
{ID}</div>''')

# ============ 6 전세사기 : 사회문제 주제 → 손글씨·농담 없이, 주제와 규모를 제목으로 ============
chip = lambda t: f'<span style="display:inline-block;border:2.5px solid #222;border-radius:40px;background:#fff;padding:6px 24px 8px;font-weight:800;font-size:33px;margin-right:10px">{t}</span>'
S.append(f'''<div class="s in">{PILL}<div class="h">청년 전세사기 예방 수기<br>10편에 총 1,200만원</div>
<div class="nm">청년 전세사기 피해예방 수기 공모전</div>
<div class="a p" style="left:64px;width:620px;top:540px;text-align:left;font-size:37px">주제는 아래 셋 중에 고릅니다.</div>
<div class="po" style="right:64px;top:430px;width:270px;height:382px;background-image:url(a/jeonse.png)"></div>
<div class="a" style="left:64px;top:632px;text-align:left;font-size:40px;font-weight:800"><span class="ul">예방법</span> &nbsp;/&nbsp; <span class="ul">제도 개선</span> &nbsp;/&nbsp; <span class="ul">경험담</span></div>
<div class="a sm" style="left:64px;width:620px;top:716px;text-align:left;font-size:32px">피해를 직접 겪지 않았어도 예방법이나<br>제도 개선 아이디어로 참여할 수 있어요.</div>
<div class="box" style="top:860px;padding:12px 4px 12px"><div class="row"><div class="k">자격</div><div class="v">만 19~34세 · <b>개인</b>만 참가</div></div>
<div class="row"><div class="k">분량</div><div class="v">A4 5매 이내</div></div>
<div class="row"><div class="k">상금</div><div class="v">대상 300만원 (1편) 등 10편</div></div>
<div class="row"><div class="k">마감</div><div class="v"><b>12월 31일</b> 23:59 · 홈페이지 접수</div></div></div>
{ID}</div>''')

# ============ 7 ZENprep : 단점부터 → 단계 흐름 ============
def st2(k, t, d, last=False):
    line = '' if last else '<div style="position:absolute;left:23px;top:40px;bottom:-12px;width:2px;background:#222"></div>'
    return f'<div style="position:relative;padding:0 0 22px 76px">{line}<div style="position:absolute;left:14px;top:14px;width:20px;height:20px;background:#141414;border-radius:50%"></div><div style="font-weight:800;font-size:37px">{k} <span style="font-weight:500">{t}</span></div><div style="font-size:31px;color:#333;margin-top:2px">{d}</div></div>'
S.append(f'''<div class="s in">{PILL}<div class="h" style="font-size:76px">영어 기획서에 AI 숏폼까지<br><span class="pen">준비할 게</span> 많은 대회</div>
<div class="nm">ZENprep Global AI Marketing Challenge</div>
<div class="a" style="left:64px;width:610px;top:440px;text-align:left">{st2('예선', '영어 마케팅 기획서', 'PDF 제출 · 1월 2일 마감')}{st2('본선', 'AI 숏폼 2편 제작', '20팀만 올라가요')}{st2('수상', '4팀', '1위 100만원, 2위 50, 3위 30, 인기상 20', True)}</div>
<div class="po" style="right:64px;top:436px;width:290px;height:410px;background-image:url(a/zen.png)"></div>
<div class="a p" style="left:64px;right:64px;top:846px;text-align:left;font-size:35px"><b style="color:#e5402b">단점</b> : 영어 기획서에 본선 영상 2편까지<br>준비하는데, 상 받는 팀은 4팀뿐이에요.</div>
<div class="box" style="top:980px;padding:16px 4px 18px"><div class="sm">만 14세 이상 · 개인 또는 2인 · 발표 2월 1일</div></div>
{ID}</div>''')

# ============ 8 이벤트 2개 ============
S.append(f'''<div class="s in">{PILL}<div class="h">이 2개는 공모전보다<br><span class="pen">이벤트</span>에 가까워요</div>

<div class="box" style="top:450px;display:flex;gap:30px;padding:30px 4px"><div style="flex:0 0 220px;height:294px;background:url(a/amt.png) top center/cover;border-radius:6px;transform:rotate(-2deg);box-shadow:0 8px 18px rgba(0,0,0,.2)"></div><div><div class="bk" style="font-size:40px">AMT 크리스마스 AI 음악 챌린지</div><div class="sm" style="margin-top:10px;font-size:33px">AI로 캐롤을 만들어 내고<br>좋아요 수를 예상해서 맞히는 방식이에요.<br><b>100명한테 메가커피 쿠폰</b><br>접수 <span class="hl">12월 14일~20일</span></div></div></div>
<div class="box" style="top:820px;display:flex;gap:30px;padding:30px 4px"><div style="flex:0 0 220px;height:294px;background:url(a/slogan.png) top center/cover;border-radius:6px;transform:rotate(1.5deg);box-shadow:0 8px 18px rgba(0,0,0,.2)"></div><div><div class="bk" style="font-size:40px">국민추천제 홍보 문구 공모</div><div class="sm" style="margin-top:10px;font-size:33px">20자 문구를 네이버 폼으로 내면 끝.<br>최우수 2명 10만원 상당 선물<br><b>추첨 165명 커피 쿠폰 1만원</b><br><span class="hl">12월 31일</span>까지 · 누구나</div></div></div>
{ID}</div>''')

# ============ 9 마감순 정리 ============
rows = [('12/20', 'AMT AI 음악 챌린지', '이벤트 · 100명 커피 쿠폰'), ('12/28', '닭똥집명물거리 숏폼', '수상 40명 · 대상 100만원(온누리상품권)'), ('12/31', '도리당 사진리뷰', '참가상 200명 · 선착순'),
        ('12/31', '전세사기 ZERO 챌린지', '10편 · 대상 300만원'), ('12/31', '국민추천제 홍보 문구', '이벤트 · 추첨 165명'), ('1/2', 'ZENprep AI 마케팅', '4팀 · 1위 100만원'),
        ('1/14', '부동산경매 낙찰가 맞추기', '14명 · 대상 150만원'), ('2/15', '생활문예대상', '장려 50명 · 대상 300만원')]
tr = ''.join(f'<div style="display:flex;align-items:center;padding:13px 0;border-bottom:2px dashed #bbb"><div style="flex:0 0 170px;font-weight:900;font-size:44px">{d}</div><div><div style="font-weight:800;font-size:38px">{n}</div><div style="font-size:31px;color:#444">{p}</div></div></div>' for d, n, p in rows)
S.append(f'''<div class="s in">{PILL}<div class="h">마감 빠른 순서로<br><span class="pen">한 장 정리</span></div>
<div class="a" style="left:64px;right:64px;top:384px;border-top:2.5px solid #222;padding:4px 6px 0;text-align:left">{tr}</div>
{ID}</div>''')

# ============ 10 마지막 장 ============
S.append('''<div class="s in" style="text-align:left">
<div class="a" style="left:72px;top:400px;font-size:46px;line-height:1.45;font-weight:500;color:#444">공모전 찾는 시간은 줄이고<br>준비하는 데 쓰세요.</div>
<div class="a" style="left:68px;top:590px;font-weight:900;font-size:92px;letter-spacing:-.05em;white-space:nowrap">공고는 제가 <span style="background:linear-gradient(transparent 56%,#ffe45c 56%)">읽어볼게요 :)</span></div>
<div class="a" style="left:72px;top:800px;font-weight:700;font-size:44px;letter-spacing:-.01em">@gongmo.zip.daily</div>
<div class="a" style="left:72px;right:72px;top:1168px;font-size:31px;line-height:1.6;color:#222;font-weight:700">공모전이 취미인 연세대 대학원생<br><span style="font-weight:500;color:#555">지원 전 공식 공고를 꼭 확인해 주세요.</span></div>
</div>''')

async def main():
    open(B + 'p.html', 'w', encoding='utf-8').write(HEAD + ''.join(S) + '</body></html>')
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        await pg.goto('file://' + B + 'p.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(900)
        for i, e in enumerate(await pg.query_selector_all('.s')):
            await e.screenshot(path=B + f'o{i+1}.png')
        await b.close()
from inner_v3 import NEW, DOG
_k = S[9].rfind('</div>'); S[9] = S[9][:_k] + DOG + S[9][_k:]   # 마지막 장: 시안대로 강아지 추가(문구는 그대로)
S[1:8] = NEW   # 내부 2~8장 재편집본(v19)
SHIFT = {1: 70, 2: 50, 3: 36, 4: 70, 5: 120, 6: 110, 7: 60, 8: 36}   # 상단 문구를 뺀 뒤 위아래 여백 균형
S = [x.replace('%%RH%%', f'<div class="a" style="left:0;top:{SHIFT.get(i, 0) - 40}px;width:1080px;height:1350px">').replace(ID, '</div>' + ID, 1) if '%%RH%%' in x else x for i, x in enumerate(S)]
asyncio.run(main())

# 내부 카드 2~8장 (v20): 사용자가 직접 수정한 시안의 구성(기울인 제목 + 붓자국 강조, 모서리의 동물 짤, 메모지 단점)을 원본 해상도로 다시 조판
CSS = '''<style>
@font-face{font-family:'JuaK';src:url('/home/claude/gongmo/v6/fs/jua/package/files/jua-korean-400-normal.woff2')}
.w{position:absolute;inset:0;color:#161616;text-align:left}
.w .t{position:absolute;left:0;right:0;top:92px;text-align:center;font-weight:800;font-size:72px;line-height:1.3;letter-spacing:-.035em;transform:rotate(-2deg)}
.w .hy{position:relative;display:inline-block;z-index:0}
.w .hy:before{content:'';position:absolute;left:-12px;right:-14px;bottom:2px;height:46%;background:#ffd84a;z-index:-1;clip-path:polygon(0 22%,5% 4%,38% 12%,96% 0,100% 58%,96% 100%,32% 90%,3% 100%);transform:rotate(-1.2deg)}
.w .n{position:absolute;left:0;right:0;text-align:center;font-size:27px;font-weight:600;color:#555}
.w .b{position:absolute;font-size:32px;line-height:1.58;color:#222}
.w b{font-weight:800}
.w .k{font-weight:800;font-size:38px;letter-spacing:-.02em;line-height:1.4}
.w .g{font-size:26px;color:#5c5c5c;line-height:1.55}
.w .dl{position:absolute;font-weight:800;font-size:46px;letter-spacing:-.03em;white-space:nowrap}
.w .dl .hy:before{height:34%;bottom:-2px}
.w .im{position:absolute;background-size:cover;background-position:top center;border-radius:5px;box-shadow:0 12px 26px rgba(0,0,0,.2)}
.w .mm{position:absolute}
.w .note{position:absolute;background:#fff0b4;padding:22px 30px 24px;font-family:'Nanum Pen Script';font-size:44px;line-height:1.14;color:#222;transform:rotate(-2deg);clip-path:polygon(0 6%,3% 0,30% 4%,62% 0,97% 5%,100% 40%,98% 96%,70% 100%,35% 96%,2% 100%,1% 55%)}

.w .t .pen{font-family:'Nanum Pen Script';font-weight:400;font-size:1.28em;line-height:.8;letter-spacing:0;padding:0 4px}
.w .bx{position:absolute;border:2px solid #222;background:#fff}
.w .chip{display:inline-block;width:46px;height:46px;line-height:46px;text-align:center;background:#c9f5a6;font-weight:800;font-size:27px;margin-right:20px;vertical-align:middle}

.w .dash{position:absolute;border:3px dashed #93d66c;padding:18px 24px 20px}
.w .lab{position:absolute;border:2px solid #222;background:#fff;font-family:'Nanum Pen Script';font-size:40px;line-height:1.05;padding:8px 18px 9px;white-space:nowrap}
.w .hg{background:#c9f5a6;padding:0 6px}
.w .br{font-weight:800;font-size:39px;letter-spacing:-.02em;line-height:1.4}
</style>'''
def pul(l, t, w, rot=-1.5): return f'<svg class="mm" style="left:{l}px;top:{t}px;transform:rotate({rot}deg)" width="{w}" height="26" viewBox="0 0 {w} 26"><path d="M6 14 C{w*.2:.0f} 4,{w*.38:.0f} 22,{w*.55:.0f} 12 S{w*.86:.0f} 6,{w-6} 15" fill="none" stroke="#161616" stroke-width="4.5" stroke-linecap="round"/></svg>'
def card(inner): return f'<div class="s in"><div class="w">{inner}</div></div>'
def im(f, l, t, w, h, rot=0): return f'<div class="im" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;background-image:url(a/{f});transform:rotate({rot}deg)"></div>'
def mm(f, w, style): return f'<img class="mm" src="a/mo_{f}.png" style="width:{w}px;{style}">'
def spark(l, t, rot=0, c='#ffc21a'): return f'<svg class="mm" style="left:{l}px;top:{t}px;transform:rotate({rot}deg)" width="70" height="70" viewBox="0 0 70 70"><g stroke="{c}" stroke-width="7" stroke-linecap="round" fill="none"><path d="M10 50 L26 40"/><path d="M26 22 L36 8"/><path d="M44 46 L62 44"/></g></svg>'
def star(l, t, s=44): return f'<svg class="mm" style="left:{l}px;top:{t}px" width="{s}" height="{s}" viewBox="0 0 40 40"><path d="M20 3 C22 14,26 18,37 20 C26 22,22 26,20 37 C18 26,14 22,3 20 C14 18,18 14,20 3Z" fill="#ffd84a" stroke="#161616" stroke-width="2.4" stroke-linejoin="round"/></svg>'
def loop(l, t, rot=0, flip=1): return f'<svg class="mm" style="left:{l}px;top:{t}px;transform:rotate({rot}deg) scaleX({flip})" width="110" height="86" viewBox="0 0 110 86"><path d="M100 10 C84 4,62 14,60 32 C58 48,78 50,78 38 C78 24,48 26,34 44 C26 54,20 64,14 74" fill="none" stroke="#161616" stroke-width="2.8" stroke-linecap="round"/><path d="M8 54 L13 76 L34 68" fill="none" stroke="#161616" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def arr(l, t, rot=0): return f'<svg class="mm" style="left:{l}px;top:{t}px;transform:rotate({rot}deg)" width="70" height="80" viewBox="0 0 70 80"><path d="M54 74 C56 52,40 44,30 50 C22 56,34 64,40 52 C46 38,34 22,22 10" fill="none" stroke="#161616" stroke-width="2.8" stroke-linecap="round"/><path d="M14 28 L20 8 L40 14" fill="none" stroke="#161616" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def hand(txt, l, t, size=40, rot=-2): return f'<div class="mm" style="left:{l}px;top:{t}px;font-family:\'Nanum Pen Script\';font-size:{size}px;line-height:1.05;color:#222;transform:rotate({rot}deg);white-space:nowrap">{txt}</div>'
def T(html, size=86, top=78): return f'<div class="t" style="font-size:{size}px;top:{top}px">{html}</div>'

P2 = card(T('얼마에 낙찰될지 맞히면<br>대상 150만원') + f'''
<div class="n" style="top:340px">부동산경매 낙찰가 맞추기 전국경연대회</div>
<div class="b" style="left:0;right:0;top:420px;text-align:center">경매 물건의 <b>낙찰가를 예상해</b><br>제출하는 대회예요.</div>
{im('auction.png', 64, 566, 396, 527, -2.5)}
<div class="lab" style="left:150px;top:1016px;transform:rotate(3deg)">1년 이용권 = 74만원 상당</div>
<div class="b" style="left:524px;top:600px;font-size:34px;line-height:1.66"><div style="font-weight:800;font-size:42px;letter-spacing:-.02em;line-height:1.4">총 <span style="color:#e5402b">14명</span> 시상</div>
<div style="margin-top:10px;white-space:nowrap">대상 1명은 <b class="hg">150만원</b>에<br><b>전국 1년 이용권</b>까지</div></div>
<div class="dash" style="left:508px;top:840px;width:452px;font-family:'Nanum Pen Script';font-size:42px;line-height:1.22;color:#222;white-space:nowrap">최우수 30만원 · 우수 10만원(2명)<br>장려 5만원(10명) + 이용권<br>→ <span class="hg">14명 중 10명이 장려상</span></div>
<div class="dl" style="left:92px;top:1180px">1월 14일까지</div>
<div class="g" style="position:absolute;left:92px;top:1250px">누구나 · 태인경매 홈페이지 접수<br>발표 1월 19일</div>
{mm('cat', 400, 'right:-8px;bottom:-14px')}
<svg class="mm" style="left:560px;top:1100px" width="100" height="90" viewBox="0 0 100 90"><path d="M50 8 C76 8,92 22,92 40 C92 58,76 70,54 70 L34 84 L38 67 C20 62,8 52,8 38 C8 20,26 8,50 8Z" fill="#fff" stroke="#161616" stroke-width="3.2" stroke-linejoin="round"/><circle cx="34" cy="40" r="4.5"/><circle cx="50" cy="40" r="4.5"/><circle cx="66" cy="40" r="4.5"/></svg>''')

P3 = card(T('1등보다 참가상이<br>더 끌리는 공모전') + spark(900, 96, 20) + f'''
<div class="n" style="top:340px">닭도리탕은 도리당 사진리뷰 공모전</div>
<div style="position:absolute;left:120px;top:420px;transform:rotate(-3deg)"><div style="font-weight:800;font-size:56px;letter-spacing:-.03em">참가상만</div><div style="font-family:'JuaK';font-weight:400;font-size:150px;line-height:1.0;letter-spacing:-.02em">200명</div></div>
{mm('boy', 370, 'left:664px;top:392px')}{star(688, 452, 62)}{star(748, 408, 42)}
{im('dori.png', 66, 720, 760, 386, -1.5)}
{hand('1등 100만원은<br>추첨으로 1명', 872, 962, 42, 3)}{arr(800, 930, -70)}
<div class="dash" style="left:70px;top:1118px;width:600px;font-size:33px;line-height:1.5;white-space:nowrap"><b>참가상</b> 배민 2만원권 · <b class="hg">선착순</b><div style="font-family:'Nanum Pen Script';font-size:42px;line-height:1.15;margin-top:6px">배민·쿠팡이츠로 도리당 주문 → 사진리뷰</div></div>
<div class="dl" style="left:740px;top:1150px;font-size:42px;text-align:left">12월 31일까지</div>
<div class="g" style="position:absolute;left:742px;top:1212px">발표 1월 31일</div>''')

def srow(n, t, d): return f'<div style="font-size:33px;line-height:1.95;white-space:nowrap"><span class="chip">{n}</span><b>{t}</b><span style="color:#444;font-size:29px;margin-left:16px">{d}</span></div>'
P4 = card(T('닭똥집 골목에서 찍는 숏폼,<br>수상자만 40명', 78, 80) + f'''
<div class="n" style="top:328px">대구 평화시장 닭똥집명물거리 SNS 숏폼 공모전</div>
<div class="bx" style="left:76px;right:76px;top:398px;padding:20px 30px 22px">{srow(1, '가서 먹기', '닭똥집 골목에서 현장 촬영')}{srow(2, '세로 영상', '30~120초 · 1080×1920')}{srow(3, '올리고 신청', '@ddongzip_daegu 태그 + 공동작업자 초대')}</div>
{im('ddong.png', 76, 668, 286, 403, -2)}
<div class="b" style="left:420px;top:662px"><div style="font-weight:800;font-size:40px;letter-spacing:-.02em;line-height:1.4">수상 40명 · 총 385만원</div><div style="line-height:1.74;margin-top:14px;white-space:nowrap">대상 100만원, 최우수 50만원(2명)<br>우수 15만원(3명), 평화상 10만원(8명)<br>바이럴상 10만원,<br><b style="background:#c9f5a6;padding:0 6px">맛잘알상 2만원은 25명</b></div></div>
<div class="note" style="left:56px;top:1100px">단점 : 상금이 현금이 아닌 온누리상품권이고,<br>직접 받으러 가야 해요.</div>
<div class="dl" style="left:96px;top:1266px;font-size:40px">12월 28일까지<span class="g" style="margin-left:14px;font-weight:400">개인만 참가 · 발표 1월 15일</span></div>{pul(92, 1312, 250)}
{mm('chick', 380, 'right:-20px;bottom:-30px')}{star(1000, 1030, 44)}''')

def pr(k, n, v, on=False):
    st = 'font-size:46px;font-weight:800;line-height:1.7' if on else 'font-size:32px;color:#333;line-height:1.85'
    return f'<div style="{st};white-space:nowrap"><span style="display:inline-block;width:{170 if on else 130}px;font-weight:800">{k}</span><span style="display:inline-block;width:{150 if on else 110}px">{n}</span>{v}</div>'
P5 = card(T('수필 한 편에<br><span class="pen">장려상만</span> <span class="hy">50명</span>') + spark(900, 150, 15) + f'''
<div class="n" style="top:340px">제22회 생활문예대상</div>
<div class="b" style="left:100px;top:420px">주제는 자유이고,<br>분량은 A4 한 쪽(<b>원고지 10매</b>) 정도예요.</div>
<div style="position:absolute;left:100px;top:592px">{pr('대상', '1명', '300만원')}{pr('금상', '2명', '200만원')}{pr('은상', '3명', '100만원')}{pr('동상', '5명', '50만원')}{pr('장려상', '50명', '10만원', True)}{pr('입선', '100명', '잡지 1년 구독권')}</div>
{im('munye.png', 700, 590, 310, 438, 2.5)}
{hand('다 합치면 161명', 262, 1000, 44, -3)}{arr(190, 950, 6)}
{mm('seal', 520, 'left:-14px;bottom:-24px')}
<div class="dl" style="left:590px;top:1150px">2월 15일까지</div>
<div class="g" style="position:absolute;left:560px;top:1226px">누구나 · 우편, 팩스, 홈페이지 접수<br>발표 3월 말</div>''')

P6 = card(T('청년 전세사기 예방 수기<br>10편 시상, 총 1,200만원', 78, 80) + f'''
<div class="n" style="top:328px">청년 전세사기 피해예방 수기 공모전</div>
{im('jeonse.png', 100, 404, 350, 495, -1.5)}
<div class="b" style="left:520px;top:430px"><div style="font-size:32px;color:#444">주제는 셋 중 하나</div><div style="font-weight:800;font-size:60px;line-height:1.62;letter-spacing:-.03em;margin-top:10px">예방법<br>제도 개선<br>경험담</div></div>
<div class="b" style="left:0;right:0;top:940px;text-align:center;font-size:37px;line-height:1.55"><b>피해 경험이 없어도</b> 예방법이나 제도 개선<br>아이디어로 참여할 수 있어요.</div>
<div class="bx" style="left:110px;right:110px;top:1082px;padding:18px 20px 20px;text-align:center;font-size:33px;line-height:1.6">만 19~34세 · <b>개인</b>만 참가 · A4 5매 이내<br>대상 300만원(1편) 등 <b>10편 시상</b></div>
<div class="dl" style="left:0;right:0;top:1240px;text-align:center">12월 31일 23:59까지<span class="g" style="margin-left:16px;font-weight:400;font-size:28px">홈페이지 접수</span></div>''')

def st2(k, t, d, last=False):
    line = '' if last else '<div style="position:absolute;left:8px;top:34px;bottom:-22px;width:2px;background:#222"></div>'
    return f'<div style="position:relative;padding-left:46px;margin-bottom:22px">{line}<div style="position:absolute;left:0;top:16px;width:18px;height:18px;border-radius:50%;background:#161616"></div><div style="font-size:37px;line-height:1.4"><b>{k}</b> {t}</div><div class="g">{d}</div></div>'
P7 = card(T('영어 기획서에 AI 숏폼까지<br><span class="pen">준비할 게</span> 많은 대회', 78, 80) + f'''
<div class="n" style="top:328px">ZENprep Global AI Marketing Challenge</div>
<div style="position:absolute;left:96px;top:420px">{st2('예선', '영어 마케팅 기획서', 'PDF 제출 · <b style="color:#222">1월 2일 마감</b>')}{st2('본선', 'AI 숏폼 2편 제작', '20팀 본선 진출')}{st2('수상', '<span style="background:#c9f5a6;padding:0 6px;font-weight:800">4팀</span>', '1위 100만원, 2위 50, 3위 30, 인기상 20', True)}</div>
{im('zen.png', 716, 410, 292, 414, 3)}
<div class="g" style="position:absolute;left:96px;top:880px">만 14세 이상 · 개인 또는 2인 · 발표 2월 1일</div>
<div class="bx pen" style="left:64px;top:1010px;padding:16px 28px 18px;font-family:'Nanum Pen Script';font-size:46px;line-height:1.14;transform:rotate(-2deg)">단점 : 영어 기획서에<br>본선 영상 2편까지 준비하는데,<br>상 받는 팀은 4팀뿐이에요.</div>
{mm('ham', 400, 'right:6px;bottom:-12px')}
<svg class="mm" style="left:640px;top:960px" width="90" height="60" viewBox="0 0 90 60"><path d="M8 40 C4 20,24 8,34 22 C38 6,62 6,60 26 C76 16,88 34,72 44 C50 54,20 54,8 40Z M28 30 C34 24,40 36,46 28 C50 24,54 34,60 30" fill="none" stroke="#161616" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>''')

P8 = card(T('이 2개는 공모전보다<br>이벤트에 가까워요') + pul(268, 296, 250, -3) + spark(930, 214, 30) + f'''
{im('amt.png', 70, 392, 300, 400, -2)}
<div class="b" style="left:420px;top:392px;font-size:35px;line-height:1.62;white-space:nowrap"><div class="k" style="font-size:41px">AMT 크리스마스 AI 음악 챌린지</div>AI로 캐롤을 만들어 내고<br>좋아요 수를 예상해 맞히는 이벤트<br>• <b>100명 메가커피 쿠폰</b><br>• 접수 12월 14일 ~ 20일</div>
{hand('접수 기간이 일주일', 796, 672, 40, -3)}{arr(762, 626, -24)}
{im('slogan.png', 70, 860, 300, 424, 2)}
<div class="b" style="left:420px;top:866px;font-size:35px;line-height:1.62;white-space:nowrap"><div class="k" style="font-size:41px">국민추천제 홍보 문구 공모</div>20자 문구를 네이버 폼으로 제출<br>• 최우수 2명 10만원 상당 선물<br>• 추첨 165명 커피 쿠폰 1만원<br>• <b>12월 31일까지</b> · 누구나</div>''')
NEW = [CSS + P2, P3, P4, P5, P6, P7, P8]

DOG = '<img src="a/mo_dog.png" style="position:absolute;right:-6px;bottom:-10px;width:520px">' + '<svg style="position:absolute;left:560px;top:880px;transform:rotate(-20deg)" width="90" height="90" viewBox="0 0 70 70"><g stroke="#ffc21a" stroke-width="7" stroke-linecap="round" fill="none"><path d="M10 50 L26 40"/><path d="M26 22 L36 8"/><path d="M44 46 L62 44"/></g></svg>'

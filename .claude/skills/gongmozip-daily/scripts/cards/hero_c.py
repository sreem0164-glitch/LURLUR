# 표지 캐릭터: 낙서 강아지 (운영자 캐릭터). 글마다 자세·소품·상황을 바꾼다.
import random
random.seed(11)
st = 'stroke="#1a1a1a" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"'
def pile():
    o = ''
    for i in range(15):
        x = 70 + random.random() * 250; y = 560 + random.random() * 190 - (i % 5) * 26; r = random.uniform(-38, 38)
        o += f'<g transform="translate({x:.0f},{y:.0f}) rotate({r:.0f})"><rect width="130" height="165" fill="#fff" stroke-width="6"/><path d="M18,34 h94 M18,62 h70 M18,90 h86" stroke-width="4" stroke="#9a9a9a" fill="none"/>' + ('<path d="M28,36 l74,96 M102,36 l-74,96" stroke="#e5402b" stroke-width="7" fill="none"/>' if i % 3 != 1 else '') + '</g>'
    return o
fan = ''.join(f'<g transform="rotate({a} 0 150)"><rect x="-58" y="-40" width="116" height="150" fill="#ffe45c" stroke-width="6"/><path d="M-36,-8 l16,18 l34,-36" stroke-width="7" fill="none"/></g>' for a in (-44, -26, -9, 9, 26, 44))
HERO_OLD = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1350" style="position:absolute;inset:0;width:1080px;height:1350px">
<defs><filter id="wob"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9"/></filter></defs>
<image href="a/paper.jpg" width="1080" height="1350" preserveAspectRatio="xMidYMid slice"/>
<g filter="url(#wob)" {st} fill="#fff">
{pile()}
<g transform="translate(70,60)">
<path d="M392,548 q-84,-56 -44,-136" fill="none"/>
<path d="M690,672 l40,128 M630,690 l-50,128 M470,688 l44,112 M420,660 l-56,130" fill="none"/>
<g transform="translate(560,348) scale(.86)">{fan}</g>
<path d="M380,570 C380,484 520,450 646,470 C748,486 790,544 778,606 C766,676 640,698 520,692 C428,688 380,648 380,570Z"/>
<circle cx="800" cy="420" r="118"/>
<path d="M726,336 q-92,10 -78,140 q62,22 92,-62" fill="#1a1a1a"/>
<path d="M838,474 q36,40 84,2" fill="none"/>
<circle cx="800" cy="402" r="30" fill="none" stroke-width="6"/><circle cx="868" cy="394" r="30" fill="none" stroke-width="6"/><path d="M770,402 l-40,-8" stroke-width="6" fill="none"/>
</g></g>
<circle cx="872" cy="464" r="10" fill="#1a1a1a"/><circle cx="938" cy="456" r="10" fill="#1a1a1a"/><ellipse cx="986" cy="494" rx="16" ry="12" fill="#1a1a1a"/>
<text x="84" y="470" font-family="Nanum Pen Script" font-size="80" fill="#1a1a1a" transform="rotate(-5 84 470)">읽은 공고 42개</text>
<text x="470" y="300" font-family="Nanum Pen Script" font-size="88" fill="#e5402b" transform="rotate(-4 470 300)">고른 건 6개!</text></svg>'''

# ---- v11 표지 그림: 공고 다 읽고 뻗은 강아지. 머리 크게, 글자 설명 없음 ----
FILT = '<defs><filter id="pen" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="12" result="w"/><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="1" seed="2" result="n2"/><feDisplacementMap in="w" in2="n2" scale="3.2"/></filter></defs>'
DOG = f"""<g filter="url(#pen)" {st} fill="#fff">
<path d="M30,700 q260,-10 520,2 t500,-6" fill="none" stroke-width="6"/>
<path d="M92,742 l176,-14 l40,34 l-186,18z M250,756 l150,-6 l26,30 l-160,10z" stroke-width="5"/>
<path d="M206,664 q-56,-46 -112,-18" fill="none"/>
<rect x="64" y="658" width="176" height="40" rx="20" transform="rotate(-3 150 678)"/>
<rect x="96" y="628" width="140" height="38" rx="19" transform="rotate(-15 166 647)"/>
<rect x="884" y="660" width="140" height="40" rx="20"/>
<path d="M196,700 C186,604 300,548 430,548 C544,548 628,590 654,700Z"/>
<path d="M318,512 l206,-30 l26,104 q-104,40 -214,30z" stroke-width="6"/>
<path d="M350,540 l150,-22 M356,566 l110,-16 M362,592 l140,-18" fill="none" stroke="#9a9a9a" stroke-width="4"/>
<path d="M578,584 C566,440 676,388 770,388 C884,388 966,460 960,584 C956,664 902,700 770,700 C636,700 584,664 578,584Z"/>
<path d="M640,440 q-116,22 -128,206 q8,58 92,54 q72,-32 84,-152 q2,-80 -48,-108z" fill="#1a1a1a"/>
<path d="M866,650 q8,52 34,50 q22,-4 14,-52z" fill="#ff8f80" stroke-width="6"/>
<path d="M846,642 q36,14 74,0" fill="none" stroke-width="6"/>
<path d="M770,514 l40,-10 M858,500 l40,8" fill="none" stroke-width="6"/>
<path d="M800,372 q-30,-40 6,-74 q-44,-30 -22,-86 q26,-62 92,-50 q62,14 60,78 q-2,46 -40,60 q-20,8 -44,2 q-26,26 -52,70z" stroke-width="6"/>
</g>
<circle cx="800" cy="548" r="10" fill="#1a1a1a"/><circle cx="880" cy="540" r="10" fill="#1a1a1a"/><ellipse cx="938" cy="590" rx="20" ry="15" fill="#1a1a1a"/>
<circle cx="842" cy="232" r="7" fill="#1a1a1a"/><circle cx="884" cy="228" r="7" fill="#1a1a1a"/><ellipse cx="866" cy="262" rx="9" ry="12" fill="#1a1a1a"/>"""
HERO_C = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1350" style="position:absolute;inset:0;width:1080px;height:1350px">{FILT}
<image href="a/paper.jpg" width="1080" height="1350" preserveAspectRatio="xMidYMid slice"/><g transform="translate(0,60)">{DOG}</g></svg>"""
# ---- v12 표지 그림 (12월 1편): 눈사람 목도리가 된 고양이 ----
# 표지 그림은 글마다 새로 기획한다. 캐릭터는 고정하지 않고, 종이 배경·펜 선(FILT)·검정/흰색+포인트 1~2색·무심한 표정만 고정한다.
K = '#1a1a1a'
SCENE = f"""<g filter="url(#pen)" {st} fill="#fff">
<path d="M40,770 H1040" fill="none" stroke-width="6"/>
<circle cx="540" cy="596" r="184"/><circle cx="540" cy="330" r="132"/>
<path d="M372,570 l-150,-86 M250,500 l-34,-44 M246,498 l-52,6 M706,570 l150,-70 M826,514 l44,-30" fill="none" stroke-width="8"/>
<path d="M540,340 l98,24 l-96,16z" fill="#ff9a3c" stroke-width="6"/>
<circle cx="520" cy="560" r="10" fill="{K}"/><circle cx="520" cy="634" r="10" fill="{K}"/><circle cx="520" cy="704" r="10" fill="{K}"/>
<path d="M418,448 q122,64 250,14" fill="none" stroke="{K}" stroke-width="76"/>
<path d="M418,448 q-116,-16 -180,56 q-56,62 -160,24" fill="none" stroke="{K}" stroke-width="64"/>
<path d="M82,530 q-52,-14 -58,-70" fill="none" stroke="{K}" stroke-width="18"/>
<g transform="translate(722,474) rotate(10)"><path d="M-86,-40 l-16,-84 l80,34z M86,-40 l16,-84 l-80,34z" fill="{K}"/><ellipse rx="112" ry="92" fill="{K}"/>
<circle cx="-38" cy="0" r="16" fill="#fff" stroke="none"/><circle cx="38" cy="0" r="16" fill="#fff" stroke="none"/><circle cx="-38" cy="5" r="6.5" fill="{K}" stroke="none"/><circle cx="38" cy="5" r="6.5" fill="{K}" stroke="none"/>
<path d="M-12,34 q6,8 12,0 q6,8 12,0" fill="none" stroke="#fff" stroke-width="4"/></g>
</g>
<circle cx="494" cy="296" r="11" fill="{K}"/><circle cx="574" cy="296" r="11" fill="{K}"/>
<g fill="#9a9a9a"><circle cx="170" cy="250" r="8"/><circle cx="900" cy="230" r="8"/><circle cx="930" cy="640" r="7"/><circle cx="300" cy="330" r="6"/><circle cx="800" cy="350" r="6"/><circle cx="120" cy="640" r="7"/></g>"""
HERO_C = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1350" style="position:absolute;inset:0;width:1080px;height:1350px">{FILT}
<image href="a/paper.jpg" width="1080" height="1350" preserveAspectRatio="xMidYMid slice"/><g transform="translate(0,24)">{SCENE}</g></svg>"""
COVER = f'''<div class="s" style="color:#fff">{HERO_C}
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 58%,rgba(0,0,0,.74) 72%,rgba(0,0,0,.93) 100%)"></div>
<div class="scrapw" style="left:58px;top:84px;transform:rotate(-3deg)"><div class="tape" style="left:40px;top:-20px;transform:rotate(-6deg)"></div><div class="scrap" style="padding:14px 30px 12px;color:#141414;font-family:'Nanum Pen Script';font-size:56px;letter-spacing:0;white-space:nowrap">공모전, 다 나갈 필요 없어요 ㅠ.ㅠ</div></div>
<div class="a" style="left:0;right:0;top:928px;font-weight:800;font-size:42px">12월 공모전 42개 전부 읽어보고</div>
<svg class="a" style="left:246px;top:984px;width:590px;height:26px" viewBox="0 0 590 26"><path d="M6,14 q140,-12 290,-3 t288,-3" fill="none" stroke="#ffe45c" stroke-width="10" stroke-linecap="round"/></svg>
<div class="a" style="left:0;right:0;top:1026px;font-weight:900;font-size:98px;line-height:1.2;letter-spacing:-.045em">시간 쓸 만한<br><span class="pen" style="font-size:132px;line-height:.8;color:#ffe45c">6개</span>만 골랐어요</div>
</div>'''


# ---- v13 표지 (12월 1편 확정): 영수증. a/receipt.png 는 receipt.py 가 만든다 ----
COVER = """<div class="s in">
<div class="a" style="left:150px;top:-10px;width:600px;transform:rotate(-2.4deg)"><img src="a/receipt.png" style="width:600px;display:block">
<svg class="a" style="left:0;top:0;width:600px;height:915px" viewBox="0 0 600 915"><g fill="none" stroke="#e5402b" stroke-linecap="round" stroke-width="5"><path d="M458,636 q-51,12 -34,40 q17,44 73,38 q56,-8 51,-44 q-11,-40 -85,-36 q-17,0 -28,10"/><path d="M484,351 q17,-7 43,-3"/></g></svg></div>
<svg class="a" style="left:716px;top:682px;width:130px;height:110px" viewBox="0 0 130 110"><path d="M120,12 q-70,-4 -104,74 M16,86 l2,-32 M16,86 l30,-12" fill="none" stroke="#e5402b" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="hand" style="left:752px;top:502px;transform:rotate(4deg);color:#e5402b;font-size:60px;line-height:1.05;white-space:normal;width:310px;text-align:left">공모전,<br>다 나갈 필요<br>없어요 ㅠ.ㅠ</div>
<div class="a" style="left:0;right:0;top:948px;font-weight:800;font-size:43px;color:#333">12월 공모전 42개 전부 읽어보고</div>
<div class="a" style="left:0;right:0;top:1006px;font-weight:900;font-size:108px;line-height:1.16;letter-spacing:-.045em">시간 쓸 만한<br><span style="background:linear-gradient(transparent 54%,#ffe45c 54%)">6개</span>만 골랐어요</div>
</div>"""

# ---- v16 표지 (확정안 후보): cover6.py 가 만든 cv6.png 를 그대로 쓴다. 제목 규격은 레퍼런스 실측값(96px, 줄 간격 117.5px, 가운데, 흰색, 볼드)
COVER = '<div class="s" style="background:url(cv6.png) center/cover"></div>'

# ---- 표지 확정안: cover_final.py 가 만든 cv_final.png (텍스트 레이아웃 잠금)
COVER = '<div class="s" style="background:url(cv_final.png) center/cover"></div>'
COVER = '<div class="s" style="background:url(cv_cover_final.png) center/cover"></div>'

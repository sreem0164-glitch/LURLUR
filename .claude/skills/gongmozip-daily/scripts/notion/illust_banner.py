import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1200,460
S='/home/claude/fontdl/package/dist/public/static/'
fx=lambda s:ImageFont.truetype(S+'Pretendard-ExtraBold.otf',s)
fb=lambda s:ImageFont.truetype(S+'Pretendard-Black.otf',s)
fmm=lambda s:ImageFont.truetype(S+'Pretendard-Medium.otf',s)
pen=lambda s:ImageFont.truetype('v6/fs/nanum-pen-script/package/files/nanum-pen-script-korean-400-normal.woff',s)
paper=Image.open('cards5/a/paper.jpg').convert('RGB').resize((1200,1500)).crop((0,300,W,300+H))
INK=(22,22,22); GR=(201,245,166); GRAY=(95,95,95)
def shadowed(card,rot):
    pad=30; b=Image.new('RGBA',(card.width+2*pad,card.height+2*pad),(0,0,0,0))
    sh=Image.new('RGBA',b.size,(0,0,0,0)); sh.paste(Image.new('RGBA',card.size,(0,0,0,80)),(pad+6,pad+10)); sh=sh.filter(ImageFilter.GaussianBlur(10))
    b=Image.alpha_composite(b,sh); b.alpha_composite(card,(pad,pad)); return b.rotate(rot,resample=Image.BICUBIC,expand=True)
def text_side(bg,tx,l1,l2,hl,sub):
    d=ImageDraw.Draw(bg); f=fx(62)
    while max(d.textlength(l1,font=f),d.textlength(l2,font=f))>W-tx-50: f=fx(f.size-2)
    y=120; d.text((tx,y),l1,font=f,fill=INK); y2=y+f.size+22
    if hl in l2:
        x0=tx+d.textlength(l2[:l2.index(hl)],font=f); x1=x0+d.textlength(hl,font=f)
        ov=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(ov).rounded_rectangle((x0-6,y2+f.size*0.45,x1+6,y2+f.size*1.08),radius=6,fill=GR+(255,)); bg.alpha_composite(ov); d=ImageDraw.Draw(bg)
    d.text((tx,y2),l2,font=f,fill=INK); d.text((tx+2,y2+f.size+40),sub,font=fmm(34),fill=GRAY)
def save(bg,n): bg.convert('RGB').save(f'notion_img/e_{n}.jpg',quality=90)

# 상하: polaroid 2장
def sangha():
    bg=paper.copy().convert('RGBA')
    for i,(col,cap,rot,x) in enumerate([((214,226,236),'겨울',-7,40),((226,236,206),'초봄',6,210)]):
        c=Image.new('RGBA',(220,260),(255,255,255,255)); d=ImageDraw.Draw(c)
        d.rectangle((14,14,206,206),fill=col)
        if i==0:
            d.polygon([(14,206),(80,120),(130,170),(170,130),(206,180),(206,206)],fill=(245,248,250))
            for k in range(14): d.ellipse((20+k*13%180,24+(k*37)%170,26+k*13%180,30+(k*37)%170),fill=(255,255,255))
        else:
            d.rectangle((14,160,206,206),fill=(170,200,120)); d.ellipse((140,40,185,85),fill=(255,214,120))
            for k in range(5): d.line((40+k*35,160,40+k*35,130),fill=(110,150,80),width=4); d.ellipse((32+k*35,118,48+k*35,134),fill=(250,200,210))
        d.text((110,232),cap,font=pen(40),fill=(60,60,60),anchor='mm')
        p=shadowed(c,rot); bg.alpha_composite(p,(x,(H-p.height)//2+(10 if i else -10)))
    text_side(bg,520,'농원에서 찍은 사진 2장,','대상 300만원','300만원','제8회 상하사진전 · 3/31'); save(bg,'sangha')
# 미미: 인형집
def mimi():
    bg=paper.copy().convert('RGBA'); c=Image.new('RGBA',(330,330),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.polygon([(165,10),(10,120),(320,120)],fill=(244,166,190)); d.rectangle((25,120,305,320),fill=(255,240,244),outline=(244,166,190),width=6)
    d.line((165,120,165,320),fill=(244,166,190),width=6); d.line((25,220,305,220),fill=(244,166,190),width=6)
    d.rectangle((45,175,140,212),fill=(170,210,240)); d.ellipse((60,140,95,175),fill=(255,220,120))
    d.rectangle((185,250,285,300),fill=(250,200,120)); d.rectangle((195,235,215,250),fill=(250,200,120))
    d.ellipse((205,145,255,195),fill=(255,255,255),outline=(244,166,190),width=4); d.line((230,195,230,212),fill=(150,150,150),width=4)
    d.rectangle((50,250,110,318),fill=(190,150,110)); d.ellipse((98,280,106,288),fill=(90,60,30))
    d.text((230,165),'♥',font=fx(26),fill=(244,120,150),anchor='mm')
    bg.alpha_composite(c.rotate(-3,resample=Image.BICUBIC,expand=True),(70,60))
    text_side(bg,470,'인형 집 꾸민 사진으로','1등 30만원','30만원','2026 미미홈 꾸미기 · 1/31'); save(bg,'mimi')
# 샤오미: 폰 + 셔터
def xiaomi():
    bg=paper.copy().convert('RGBA'); c=Image.new('RGBA',(200,380),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,199,379),radius=30,fill=(30,30,30)); d.rounded_rectangle((10,12,189,367),radius=22,fill=(250,190,120))
    d.rectangle((10,230,189,367),fill=(70,110,160)); d.ellipse((60,110,140,190),fill=(255,236,170))
    for k in range(4): d.line((10,250+k*28,189,250+k*28),fill=(110,150,200),width=3)
    d.ellipse((75,300,125,350),fill=(255,255,255),outline=(220,220,220),width=4)
    d.text((100,50),'1/1',font=fx(30),fill=(255,255,255),anchor='mm')
    p=shadowed(c,-5); bg.alpha_composite(p,(110,(H-p.height)//2))
    d2=ImageDraw.Draw(bg); d2.text((40,400),'딱 한 장',font=pen(44),fill=(80,80,80))
    text_side(bg,470,'폰 사진 1장 내면','1등은 새 폰','새 폰','샤오미 사진 공모전 · 12/31'); save(bg,'xiaomi')
# 롯데: 과제 카드 5개
def lotte():
    bg=paper.copy().convert('RGBA'); tags=['공간','브랜딩','패키지','캐릭터','캠페인']
    for i,t in enumerate(tags):
        c=Image.new('RGBA',(170,64),(0,0,0,0)); d=ImageDraw.Draw(c)
        d.rounded_rectangle((0,0,169,63),radius=32,fill=(255,255,255),outline=(30,30,30),width=3)
        d.text((85,32),t,font=fx(30),fill=INK,anchor='mm'); p=shadowed(c,(-4,3,-2,5,-3)[i])
        bg.alpha_composite(p,(40+(i%2)*170,40+i*70))
    d=ImageDraw.Draw(bg); d.text((300,380),'중 하나 골라서',font=pen(46),fill=(80,80,80))
    text_side(bg,560,'롯데가 낸 과제 풀고','19팀 수상','19팀','롯데 디자인 챌린지 · 1/18 접수 시작'); save(bg,'lotte')
# 뉴테이크: 필름 스트립
def newtake():
    bg=paper.copy().convert('RGBA'); c=Image.new('RGBA',(400,170),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rectangle((0,0,399,169),fill=(25,25,25))
    for k in range(13): d.rectangle((8+k*31,8,24+k*31,22),fill=(240,240,240)); d.rectangle((8+k*31,147,24+k*31,161),fill=(240,240,240))
    cols=[(120,90,200),(240,140,90),(80,170,200)]
    for k in range(3):
        d.rectangle((14+k*128,34,130+k*128,135),fill=cols[k]); d.text((72+k*128,85),'AI',font=fb(40),fill=(255,255,255),anchor='mm')
    for i,(rot,y) in enumerate([(-8,60),(6,230)]):
        p=shadowed(c,rot); bg.alpha_composite(p,(20+i*40,y-30))
    text_side(bg,520,'AI로 만든 영상 한 편에','대상 1,000만원','1,000만원','뉴테이크 AI 영상 공모전 · 1/5'); save(bg,'newtake')
# 4개: 티켓 4장
def four():
    bg=paper.copy().convert('RGBA'); items=[('12/20','끄라몽'),('12/21','굿즈 창업'),('1/5','KPR'),('1/10','해커톤')]
    for i,(dt,nm) in enumerate(items):
        c=Image.new('RGBA',(210,120),(0,0,0,0)); d=ImageDraw.Draw(c)
        d.rounded_rectangle((0,0,209,119),radius=12,fill=(255,255,255),outline=(30,30,30),width=3)
        d.line((70,8,70,112),fill=(160,160,160),width=2)
        d.text((35,60),dt,font=fx(24),fill=INK,anchor='mm'); d.text((140,60),nm,font=fx(28),fill=INK,anchor='mm')
        p=shadowed(c,(-5,4,-3,6)[i]); bg.alpha_composite(p,(30+(i%2)*215,40+(i//2)*190))
    text_side(bg,540,'디자인, PR, 해커톤까지','4개만 골랐습니다','4개','마감 빠른 순서로 정리'); save(bg,'four')
for f in (sangha,mimi,xiaomi,lotte,newtake,four): f()
ims=[Image.open(f'notion_img/e_{n}.jpg').resize((600,230)) for n in ['sangha','mimi','xiaomi','lotte','newtake','four']]
s=Image.new('RGB',(1210,3*235),'white')
for i,im in enumerate(ims): s.paste(im,((i%2)*605,(i//2)*235))
s.save('notion_img/sheet5.jpg',quality=85)

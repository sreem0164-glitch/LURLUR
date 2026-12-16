"""노션 공모전 배너(1200x460): 종이 배경 + 기울인 공식 포스터 + 2줄 헤드라인(핵심 숫자만 연두 형광) + 회색 한 줄.
사용: python poster_banner.py <포스터.png> <출력.jpg> "첫 줄" "둘째 줄" "형광 부분" "공모전 이름 · 마감"
경로(종이, 폰트)는 작업 폴더에 맞게 고친다."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1200,460
PAPER='cards5/a/paper.jpg'
S='/home/claude/fontdl/package/dist/public/static/'
fx=lambda s:ImageFont.truetype(S+'Pretendard-ExtraBold.otf',s)
fm=ImageFont.truetype(S+'Pretendard-Medium.otf',34)
def poster(path,h,rot):
    im=Image.open(path).convert('RGBA'); w=round(im.width*h/im.height); im=im.resize((w,h),Image.LANCZOS)
    pad=30; base=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0))
    sh=Image.new('RGBA',base.size,(0,0,0,0)); sh.paste(Image.new('RGBA',(w,h),(0,0,0,90)),(pad+6,pad+10)); sh=sh.filter(ImageFilter.GaussianBlur(10))
    base=Image.alpha_composite(base,sh); base.paste(im,(pad,pad)); return base.rotate(rot,resample=Image.BICUBIC,expand=True)
def make(src,out,l1,l2,hl,sub):
    bg=Image.open(PAPER).convert('RGB').resize((1200,1500)).crop((0,300,W,300+H)).convert('RGBA')
    pp=poster(src,370,-4); bg.alpha_composite(pp,(70,(H-pp.height)//2)); tx=70+pp.width+30
    d=ImageDraw.Draw(bg); f=fx(62)
    while max(d.textlength(l1,font=f),d.textlength(l2,font=f))>W-tx-50: f=fx(f.size-2)
    y=120; d.text((tx,y),l1,font=f,fill=(22,22,22)); y2=y+f.size+22
    if hl and hl in l2:
        x0=tx+d.textlength(l2[:l2.index(hl)],font=f); x1=x0+d.textlength(hl,font=f)
        ov=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(ov).rounded_rectangle((x0-6,y2+f.size*0.45,x1+6,y2+f.size*1.08),radius=6,fill=(201,245,166,255)); bg.alpha_composite(ov); d=ImageDraw.Draw(bg)
    d.text((tx,y2),l2,font=f,fill=(22,22,22)); d.text((tx+2,y2+f.size+40),sub,font=fm,fill=(95,95,95))
    bg.convert('RGB').save(out,quality=90)
if __name__=='__main__': make(*sys.argv[1:7])

from PIL import Image, ImageDraw, ImageFont
import os, sys
W,H,S=1080,1350,2
CORAL=(255,122,89); WHITE=(255,255,255); GREY=(160,165,175); CARD=(44,48,56)
UB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonts','Urbanist-700.ttf')
IN='/usr/share/fonts/opentype/inter/Inter-%s.otf'
F=lambda p,s: ImageFont.truetype(p,s*S)
img=Image.new('RGB',(W*S,H*S)); d=ImageDraw.Draw(img)
for y in range(H*S):
    t=y/(H*S); d.line([(0,y),(W*S,y)],fill=tuple(int(a+(b-a)*t) for a,b in zip((24,26,30),(38,41,48))))
def T(x,y,s,f,c,a='la'): d.text((x*S,y*S),s,font=f,fill=c,anchor=a)
ft=F(IN%'SemiBold',22); x=80
for ch in "AUTOMATE WITH DK  ·  NEW YEAR":
    T(x,70,ch,ft,CORAL); x+=d.textlength(ch,font=ft)/S+3
d.rectangle([80*S,112*S,150*S,116*S],fill=CORAL)
T(80,160,"Happy New Year",F(UB,72),WHITE)
size=100
while d.textlength("2027",font=F(UB,size))/S<900: size+=2
f=F(UB,size); b=d.textbbox((0,0),"2027",font=f)
d.text((80*S-b[0],295*S-b[1]),"2027",font=f,fill=CORAL)
y=295+(b[3]-b[1])/S+75
T(80,y,"Hand over one repeat task a month.",F(IN%'SemiBold',42),WHITE)
y+=115
gap=16; cw=(920-5*gap)/6; ch_=145
for i,m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()):
    cx=80+(i%6)*(cw+gap); cy=y+(i//6)*(ch_+gap)
    on=i==0
    d.rounded_rectangle([cx*S,cy*S,(cx+cw)*S,(cy+ch_)*S],radius=20*S,fill=CORAL if on else CARD,outline=CORAL if on else (90,95,105),width=3*S)
    T(cx+cw/2,cy+ch_/2,m,F(IN%'SemiBold',28),(24,26,30) if on else GREY,'mm')
y+=2*ch_+gap+65
T(80,y,"12 months. 12 fewer things to do by hand.",F(IN%'Medium',32),GREY)
print('text end',y+40,'size',size)
T(80,1275,"Dinesh Kumar P  |  AI & Automation for Retail Operations",F(IN%'Medium',22),(110,115,125))
img.resize((W,H),Image.LANCZOS).save(sys.argv[1],optimize=True)

from PIL import Image, ImageDraw, ImageFont
import os
W,H=1080,1350
S=2
CORAL=(255,122,89); WHITE=(255,255,255); GREY=(160,165,175); CARD=(44,48,56)
def font(path,size): return ImageFont.truetype(path,size*S)
UB=os.path.join(os.path.dirname(__file__),'..','fonts','Urbanist-700.ttf')
IM='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
IS='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
img=Image.new('RGB',(W*S,H*S))
d=ImageDraw.Draw(img)
for y in range(H*S):
    t=y/(H*S); c=tuple(int(a+(b-a)*t) for a,b in zip((24,26,30),(38,41,48)))
    d.line([(0,y),(W*S,y)],fill=c)
def wrap(text,f,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw*S: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def text_block(x,y,text,f,fill,maxw,lh):
    for ln in wrap(text,f,maxw):
        d.text((x*S,y*S),ln,font=f,fill=fill); y+=lh
    return y
# tag
ft=font(IS,22)
x=80
for ch in "AUTOMATE WITH DK  ·  #1":
    d.text((x*S,70*S),ch,font=ft,fill=CORAL); x+=d.textlength(ch,font=ft)/S+3
d.rectangle([80*S,112*S,150*S,116*S],fill=CORAL)
# headline
fh=font(UB,92)
d.text((80*S,160*S),"Ask Better,",font=fh,fill=WHITE)
d.text((80*S,262*S),"Get Better.",font=fh,fill=CORAL)
# weak card
def card(y,h,label,text,outline,labelcol,tf,tcol):
    d.rounded_rectangle([80*S,y*S,(W-80)*S,(y+h)*S],radius=28*S,fill=CARD,outline=outline,width=3*S)
    d.text((120*S,(y+34)*S),label,font=font(IS,22),fill=labelcol)
    text_block(120,y+84,text,tf,tcol,W-240,int(tf.size/S*1.45))
card(430,230,"THE WEAK ASK",'"Write a report on sales."',(90,95,105),GREY,font(IM,40),GREY)
card(700,330,"THE BETTER ASK",'"You are a retail operations analyst. Find the 3 stores furthest below target and suggest one likely cause for each. Give me a table, then a 5-line summary."',CORAL,CORAL,font(IM,36),WHITE)
# chips
fc=font(IS,26); x=80
for lab in ["Role","Context","Task","Format"]:
    w=d.textlength(lab,font=fc)/S+52
    d.rounded_rectangle([x*S,1105*S,(x+w)*S,1165*S],radius=30*S,outline=CORAL,width=3*S)
    d.text(((x+26)*S,1119*S),lab,font=fc,fill=WHITE); x+=w+16
d.text((80*S,1215*S),"4 parts. 30 extra seconds. Far better answers.",font=font(IM,30),fill=GREY)
d.text((80*S,1275*S),"Dinesh Kumar P  |  AI & Automation for Retail Operations",font=font(IM,22),fill=(110,115,125))
img=img.resize((W,H),Image.LANCZOS)
img.save('post01_ask_better.png',optimize=True)
print(os.path.getsize('post01_ask_better.png'))

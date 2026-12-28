# Funny reel 2026-12-28: billi vs aaina (muqabla barabar), doggy aur party ka gubbaara, bandar ji ka phone kele ko pehchaanta hai.
from engine import *
LABEL='MASTI'
DATE=''
T=33.6
VOICE=[(f'../voice/funny-2026-12-28/{f}.mp3',t) for f,t in (('h',.05),('a1',3.57),('a2',8.6),('b1',12.1),('b2',15.95),('c1',20.0),('c2',25.35),('d',29.9))]
SRC=[]
FIGHT=[7.3+i*.22 for i in range(6)]
SFX=[(2.95,'thud',90),(3.0,'ding',72),(3.65,'slide',300,500,.9),(5.9,'ding',88)]+[(f,'thud',200+40*(i%2)) for i,f in enumerate(FIGHT)]+[
(8.62,'slide',600,180,.5),(8.95,'thud',80),(10.7,'ding',79),(11.1,'ding',79),
(13.2,'slide',300,500,.7),(14.0,'slide',300,800,.25),(14.5,'ding',84),(15.95,'slide',300,1200,1.4),(17.35,'thud',120),(18.7,'ding',91),
(21.2,'slide',800,1000,.9),(22.95,'thud',70),(23.0,'ding',57),(23.3,'slide',800,1000,.9),(24.6,'thud',70),(24.65,'ding',57),
(25.4,'slide',400,900,.3),(26.64,'win'),(28.05,'ding',96),(28.3,'thud',100)]
TICKER='AAINE NE BAYAAN DENE SE MANA KIYA   •   GUBBAARA AB BHI CHHAT SE CHIPKA   •   KELE NE PASSWORD BADAL DIYA   •   '
NUM=[(3.55,12.05,3),(12.05,19.95,2),(19.95,29.85,1)]
GRN=hx('19A65A')

def label(g,txt,col=WH,tc=BK,w=760):
  g.rr(-w/2,-72,w,144,26,col,9); g.tx(txt,0,32,84,tc,maxw=w-60)
def card(g,lab,ok):
  g.rr(-360,-70,720,140,26,WH,9); g.tx(lab,-320,26,72,BK,'l',maxw=500); g.el(270,0,52,52,GRN if ok else RED,7)
  g.tx('✓' if ok else '✗',270,30,80,WH,font='DejaVu Sans',bold=True)
def stamp(g,t):
  if t>2.94:
    k=back(t,2.94,3.15); c=g.c; c.save(); c.translate(775,555); c.rotate(-.18); c.scale(.8*k,.8*k)
    g.el(0,0,130,130,None,0); c.new_path(); c.arc(0,0,125,0,2*pi); c.set_source_rgba(*RED); c.set_line_width(16); c.stroke()
    g.tx('0',0,62,170,RED); c.restore()

# ---------- #3 billi vs aaina ----------
def catwalk(g,x,y,t,s):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  st=math.sin(t*14)
  g.ln([(-130,-60),(-210,-120),(-200,-220),(-160,-240)],OR,30)
  for i,a in enumerate((-90,-40,60,110)):
    q=(1 if i%2 else -1)*st*26; g.ln([(a,-40),(a+q,60)],OR,32); g.el(a+q,64,26,14,CRM)
  g.el(0,-70,150,72,OR)
  for k in(-60,-10,40): g.ln([(k,-136),(k+8,-108)],hx('C96F1C'),9,False)
  cathead(g,150,-150,'c',t,.7,0)
  c.restore()
def kitty(g,t):
  c=g.c
  if t<4.9:
    x=L(-220,330,E(t,3.57,4.85)); catwalk(g,x-40,1188,t,.8)
  elif t<7.29:
    cat(g,330,1240,'sit',t,0,.85,.85)
    pop(g,t,5.9,385,880,lambda:g.tx('!',0,0,170,YE,ow=24),.1,7.29)
  elif t<8.6:
    j=math.sin(t*40); sw=math.sin((t-7.29)*28)
    c.save(); c.translate(6*j,-abs(12*math.sin(t*20)))
    g.ln([(400,1060),(470+50*sw,990-70*sw)],OR,34); g.el(470+50*sw,990-70*sw,28,28,CRM)
    cat(g,330,1240,'sit',t,.04*j,.85*1.12,.85*1.08)
    for i in range(6):
      a=i*1.05+t*3; g.ln([(330+150*math.cos(a),1080+110*math.sin(a)),(330+185*math.cos(a),1080+135*math.sin(a))],OR,10,False)
    c.restore()
  else:
    q=1-.12*math.exp(-cl(t-8.95,0,9)*7)
    cat(g,300,1250,'flop',t,0,.8,.8*q)
    for i in range(2):
      p=((t-8.9)*1.2+i*.5)%1; g.el(150+i*40,1040+p*80,10,16,(.6,.85,1,1-p),4)
def s_cat(g,t):
  c=g.c; c.save()
  room(g,hx('F3DDE8'),hx('EBCFDD'),hx('9B7FA0'))
  # mirror on a stand
  for a in(640,960): g.ln([(a,1200),(a+(-30 if a<700 else 30),1262)],hx('6B4226'),16)
  g.rr(600,430,400,800,24,hx('C8E6F5'),0)
  c.save(); c.new_path(); c.rectangle(612,442,376,776); c.clip()
  g.rc(612,1150,376,80,hx('B4D6E8'))
  c.translate(1130,0); c.scale(-1,1); kitty(g,t); c.restore()
  for k in(0,60): g.ln([(650+k,700),(760+k,520)],(1,1,1,.55),14,False)
  g.rr(600,430,400,800,24,None,26,hx('8A5532')); g.rr(587,417,426,826,30,None,6)
  kitty(g,t)
  if 7.29<t<8.6 and int(t*8)%2==0:
    g.tx('★',590,880,90,YE,font='DejaVu Sans',ow=10)
  if 7.35<t<8.6:
    k=back(t,7.35,7.6); c.save(); c.translate(270,780); c.rotate(-.1); c.scale(k,k); g.tx('HISSS!',0,0,120,WH,ow=22); c.restore()
  c.restore()
  if 8.6<t<10.6: pop(g,t,8.65,540,370,lambda:label(g,'20 MINUTE BAAD...'),-.02)
  if t>10.6:
    k=back(t,10.62,10.9); c.save(); c.translate(540,370); c.scale(k,k)
    g.rr(-400,-80,800,160,26,hx('1C1C1C'),9); g.tx('BILLI  1 : 1  BILLI',0,38,100,YE,maxw=740); c.restore()

# ---------- #2 doggy aur gubbaara ----------
def dogbody(g,x,y,t,step):
  for i,a in enumerate((-80,-35,35,80)):
    lift=18*step*(1 if i%2 else -1)
    g.ln([(x+a,y),(x+a+lift*.3,y+105-max(0,lift))],DOG,30); g.el(x+a+lift*.3,y+110-max(0,lift),24,13,CRM)
  g.el(x,y-10,130,75,DOG); g.el(x+20,y+10,70,40,CRM,0)
def doghang(g,x,y,t):
  # head at (x,y); body hangs below, legs paddling
  p=math.sin(t*16)
  g.ln([(x+40,y+300),(x+90+20*p,y+360)],DOG,22)
  for i,a in enumerate((-45,-15,15,45)):
    q=(1 if i%2 else -1)*p*22
    g.ln([(x+a,y+260 if i in(1,2) else y+120),(x+a*1.8+q,y+(340 if i in(1,2) else 210))],DOG,26)
    g.el(x+a*1.8+q,y+(345 if i in(1,2) else 215),20,13,CRM)
  g.el(x,y+190,72,125,DOG); g.el(x,y+200,40,80,CRM,0)
def balloon(g,x,y,r,sq=0):
  c=g.c; g.el(x,y,r*(1+sq),r*(1-sq),hx('E83A5B'),9)
  g.el(x-r*.38,y-r*.4,r*.16,r*.26,(1,1,1,.55),0,-.5)
  g.po([(x-14,y+r*(1-sq)+16),(x+14,y+r*(1-sq)+16),(x,y+r*(1-sq)-4)],hx('E83A5B'),6)
def partyhat(g,x,y,s,col):
  g.po([(x-40*s,y),(x+40*s,y),(x,y-110*s)],col,6); g.el(x,y-110*s,14*s,14*s,YE,5)
def s_dog(g,t):
  c=g.c
  room(g,hx('FFF0C9'),hx('FBE6B5'),hx('B07A4F'))
  g.rc(0,0,W,300,hx('E8D3A6')); g.rc(0,292,W,14,OL)
  for i in range(9):
    x=i*125; g.po([(x,318),(x+110,318),(x+55,400)],(RED,YE,hx('3F7CC2'),GRN)[i%4],5)
  g.ln([(0,318),(W,318)],BK,5,False)
  # cat + monkey party at the table
  mo=t>18.55
  monkey(g,905,860,.75,t,(-130,150) if not mo else (-70,40+20*math.sin(t*14)),(150,170),'g' if mo else 'n',False,(-.8,-.6) if not mo else (-.3,.3),False)
  partyhat(g,905,770,.9,hx('3F7CC2'))
  g.rr(600,1035,470,44,10,hx('A98F6C'),9)
  for a in(630,1020): g.rr(a,1079,30,170,5,hx('8E7655'),8)
  g.rr(740,920,230,115,16,hx('F7C6D6'),8); g.rr(770,850,170,72,14,WH,8)
  for i in range(3): g.ln([(800+i*55,850),(800+i*55,815)],hx('3F7CC2'),9,False); g.el(800+i*55,800,8,13,YE,0)
  if mo: g.rr(790,925,48,110,4,hx('F2D9A2'),0)
  cy=1240; clap=abs(math.sin(t*12)) if mo else 0
  cat(g,700,cy,'sit',t,0,.7,.7); partyhat(g,736,1010,.7,GRN)
  if mo: g.tx('★',640,960-40*clap,50,YE,font='DejaVu Sans',ow=8)
  # dog and balloon
  run=E(t,13.15,14.0); jump=math.sin(pi*cl((t-14.0)/.55)) if 14.0<t<14.55 else 0
  x=L(-220,330,run)
  rise=E(t,15.95,17.35); bump=math.exp(-cl(t-17.35,0,9)*6)*(t>17.35)
  bx=330+18*math.sin(t*2); by=L(640,410,rise)+30*bump*math.sin((t-17.35)*25)
  if t<14.5:
    g.ln([(bx,by+126),(bx-10,950),(bx+6,1100),(bx,1225)],(.3,.3,.3),5,False); g.rr(bx-18,1215,36,26,6,hx('777777'),5)
  if t<15.95:
    step=math.sin(t*22) if 13.15<t<14.0 else 0
    yy=1120-160*jump; hx_=x+70; hy=960-160*jump-6*abs(step)
    wag=math.sin(t*(30 if t>14.5 else 6))
    g.ln([(x-120,yy-40),(x-190+20*wag,yy-130-30*abs(wag))],DOG,24)
    dogbody(g,x,yy,t,step)
    doghead(g,hx_,hy,.62,t,False,.4 if t<14.5 else .7,-.9 if t<14.5 else -.6,.05*step)
    if t>=14.5:
      g.ln([(bx,by+126),(L(bx,hx_,.5),L(by+126,hy+40,.5)+20),(hx_,hy+42)],(.3,.3,.3),5,False)
      g.rr(hx_+12,hy+20,24,40,6,hx('777777'),5)
  else:
    hy=by+126+150-40*bump
    g.ln([(bx,by+126),(bx,hy+40)],(.3,.3,.3),5,False)
    doghang(g,bx,hy,t); doghead(g,bx,hy,.62,t,False,0,-.9 if t<18.55 else .9,.1*math.sin(t*5))
    g.rr(bx-12,hy+25,24,40,6,hx('777777'),5)
    if 16.3<t<18.4:
      for i in range(3): g.ln([(bx-200+i*200,hy+420),(bx-200+i*200,hy+520)],(1,1,1,.85),9,False) if t<17.35 else 0
  balloon(g,bx,by,115,.12*bump)
  g.tx('HAPPY',bx,by+10,40,WH,ow=6); g.tx('B\'DAY',bx,by+52,40,WH,ow=6)
  if 17.35<t<18.3:
    k=back(t,17.35,17.55); c.save(); c.translate(560,470); c.rotate(.08); c.scale(k,k); g.tx('THUNK!',0,0,110,WH,ow=22); c.restore()
  if t>18.6:
    k=back(t,18.65,18.9); c.save(); c.translate(700,470); c.rotate(.03); c.scale(.72*k,.72*k); card(g,'PARTY: JAARI',True); c.restore()

# ---------- #1 bandar ji ka phone ----------
def phone(g,t,x,y,face,state):
  # face: 'mon' or 'kela'; state: 'scan','fail','ok'
  c=g.c; c.save(); c.translate(x,y)
  g.rr(-190,-350,380,700,48,hx('22252E'),10); g.rr(-168,-320,336,640,32,hx('0F1B3B') if state!='ok' else hx('11603A'),0)
  g.rr(-40,-305,80,16,8,hx('22252E'),0)
  g.tx('12:30' if state!='ok' else 'WELCOME!',0,-220,70 if state!='ok' else 64,WH)
  c.save(); c.new_path(); c.arc(0,-40,135,0,2*pi); c.clip(); g.rc(-140,-180,280,280,hx('D7E6F7'))
  if face=='mon': monkey(g,0,-40+95*.95,.95,t,(-150,190),(150,190),'g' if 23.3<t<24.6 else 'n',False,(0,0),False)
  else: banana(g,0,-40,1.2,-.3)
  if state=='scan':
    yy=-40+120*math.sin(t*5); g.rc(-140,yy-4,280,8,(.3,1,.6,.85))
  c.restore()
  col={'scan':(.4,.9,1),'fail':RED,'ok':GRN}[state]
  c.new_path(); c.arc(0,-40,140,0,2*pi); c.set_source_rgba(*col); c.set_line_width(12); c.stroke()
  if state=='fail': g.tx('CHEHRA NAHI MILA',0,180,50,RED,maxw=300); g.tx('✗',0,280,90,RED,font='DejaVu Sans',bold=True)
  elif state=='ok': g.tx('UNLOCKED',0,180,62,WH); g.tx('✓',0,285,100,WH,font='DejaVu Sans',bold=True)
  else: g.tx('FACE SCAN...',0,180,50,WH,maxw=300); g.tx('🔒' if 0 else '',0,280,60,WH)
  c.restore()
def s_mon(g,t):
  c=g.c
  if t<28.05:
    c.save(); room(g,hx('D6EAD3'),hx('CBE2C7'),hx('8C9E88'))
    g.rr(-40,880,500,380,60,hx('C25B4A'),9); g.rr(-40,800,520,160,60,hx('D86E5C'),9)
    fail=(22.9<t<23.3) or (24.6<t<25.35)
    ok=t>26.64
    state='ok' if ok else ('fail' if fail else 'scan')
    kela=t>25.6
    mood='o' if fail else ('g' if (23.3<t<24.6 or ok) else 'n')
    up=E(t,25.35,25.65)
    hl=(L(-150,-130,up),L(170,-160,up))
    mx,my=270,900+(-14*abs(math.sin(t*8)) if ok else 0)
    monkey(g,mx,my,1.0,t,hl,(280,10),mood,False,(1,-.2) if not kela else (.6,-.8),True)
    if up>0: banana(g,mx+hl[0]-10,my+hl[1]-60,.85,-1.3)
    sh=12*math.sin(t*60) if fail else 0
    phone(g,t,740+sh,820,'kela' if kela else 'mon',state)
    if ok:
      for i in range(18):
        a=i*2.1; r=(t-26.64)*700; px=740+r*math.cos(a); py=820+r*math.sin(a)*.8
        if 0<py<1360: g.rr(px,py,20,12,3,(YE,RED,GRN,WH)[i%4],0)
    if fail:
      k=back(t,22.92 if t<23.3 else 24.62,(22.92 if t<23.3 else 24.62)+.2); c.save(); c.translate(400,470); c.rotate(-.06); c.scale(k,k); g.tx('BEEP-BOOP!',0,0,100,WH,ow=20); c.restore()
    c.restore()
  else:
    g.rc(0,0,W,H,hx('2F3F6B'))
    for i in range(14): g.c.save(); g.c.translate(540,820); g.c.rotate(i*pi/7+t*.2); g.po([(0,0),(1400,-90),(1400,90)],(1,1,1,.05),0); g.c.restore()
    g.el(560,1180,300,70,hx('B8202A'),9); g.el(560,1150,280,60,hx('D63A44'),9)
    banana(g,560,1010,2.0,-.25); specs(g,520,940,.95,-.2)
    # phone in kela's 'hand' and the old owner
    c.save(); c.translate(790,1010); c.rotate(.2); c.scale(.42,.42); phone(g,t,0,0,'kela','ok'); c.restore()
    monkey(g,170,960,.7,t,(-150,190),(220,-10+10*math.sin(t*6)),'n',False,(1,-.2),False)
    k=back(t,28.1,28.35); c.save(); c.translate(540,470); c.rotate(-.05); c.scale(k,k); label(g,'MAALIK: KELA',YE,BK,700); c.restore()
    fl=1-E(t,28.05,28.35); g.rc(0,0,W,H,(1,1,1,fl))

SC=[(0,3.55,lambda g,t:(desk(g,t,0,['AAJ KI 3 GHATNAAYEIN','ASAR:']),stamp(g,t))),(3.55,12.05,s_cat),(12.05,19.95,s_dog),(19.95,29.85,s_mon),(29.85,99,lambda g,t:desk(g,t,29.85,['AISA EK DOST','HAI?']))]
CAP=[(0,1.75,'AAJ KI 3 GHATNAAYEIN'),(1.75,3.55,'DESH PAR ASAR: ZERO'),
(3.55,4.85,'NUMBER TEEN'),(4.85,7.2,'BILLI NE AAINA DEKHA'),(7.2,8.55,'LADAAI SHURU!'),(8.55,10.6,'20 MINUTE BAAD...'),(10.6,12.05,'MUQABLA BARABAR'),
(12.05,13.15,'NUMBER DO'),(13.15,15.9,'DOGGY NE GUBBAARA PAKDA'),(15.9,17.3,'GUBBAARA UPAR GAYA'),(17.3,18.55,'DOGGY BHI SAATH'),(18.55,19.95,'PARTY NEECHE JAARI'),
(19.95,21.1,'NUMBER EK'),(21.1,22.9,'BANDAR JI KA NAYA PHONE'),(22.9,25.3,'CHEHRA PEHCHAANA NAHI'),(25.3,26.6,'PHIR KELA DIKHAYA'),(26.6,28.05,'PHONE KHUL GAYA'),(28.05,29.85,'MAALIK AB KELA HAI'),
(29.85,31.85,'AISA EK DOST HAI?'),(31.85,99,'YE USE BHEJ DO')]

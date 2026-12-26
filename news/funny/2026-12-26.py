# Funny reel 2026-12-26: billi ne alarm ko naukri se nikaala, doggy ki poonch-helicopter, bandar ka timer-photo.
from engine import *
LABEL='MASTI'
DATE=''
T=33.3
VOICE=[(f'../voice/funny-2026-12-26/{f}.mp3',t) for f,t in (('h',.05),('a1',2.91),('a2',7.18),('b1',10.46),('b2',15.52),('c1',21.44),('c2',26.47),('d',29.95))]
SRC=[]
BARKS=[12.7,13.3,13.9,14.5,15.05]
SFX=[(5.6,'ding',88),(5.75,'ding',88),(5.9,'ding',88),(6.05,'ding',88),(6.2,'ding',88),(6.35,'ding',88),(6.5,'ding',88),(6.65,'ding',88),
(7.25,'slide',200,140,.4),(8.95,'slide',300,1300,.25),(9.45,'thud',80),(9.9,'ding',72),
(11.55,'ding',83),(11.85,'ding',79)]+[(b,'thud',220) for b in BARKS]+[
(15.6,'slide',500,250,.35),(16.35,'ding',84),(17.2,'ding',91),(18.75,'slide',200,1400,1.7),(20.5,'win'),
(24.6,'ding',84),(25.25,'ding',84),(25.95,'ding',84),(25.5,'slide',300,900,.7),(26.47,'ding',96),(26.5,'thud',120),(28.05,'ding',79),(29.2,'slide',400,1200,.3)]
TICKER='ALARM GHADI NE NAYI NAUKRI DHOONDHNI SHURU KI   •   DARWAAZA ABHI BHI SADME MEIN   •   TIMER KA KEHNA: MAINE TOH 3 SECOND DIYE THE   •   '
NUM=[(2.85,10.4,3),(10.4,21.4,2),(21.4,29.85,1)]
GRN=hx('19A65A')

def card(g,lab,ok):
  g.rr(-360,-70,720,140,26,WH,9); g.tx(lab,-320,26,72,BK,'l',maxw=500); g.el(270,0,52,52,GRN if ok else RED,7)
  g.tx('✓' if ok else '✗',270,30,80,WH,font='DejaVu Sans',bold=True)

# ---------- #3 billi vs alarm ----------
def clock(g,x,y,r,t,ring):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r)
  j=math.sin(t*60)*.12*ring; c.rotate(j)
  for q in(-1,1): g.ln([(q*40,95),(q*62,130)],BK,10,False)
  for q in(-1,1): g.el(q*72,-92,40,30,hx('E0B040'),7,q*.5)
  g.ln([(0,-118),(0,-150)],BK,8,False); g.ln([(-32,-150),(32,-150)],BK,10,False)
  g.el(0,0,118,118,RED,9); g.el(0,0,94,94,WH,6)
  for i in range(12): a=i*pi/6; g.el(70*math.sin(a),-70*math.cos(a),5,5,BK,0)
  g.ln([(0,8),(0,-70)],BK,9,False); g.ln([(0,-6),(0,62)],BK,7,False); g.el(0,0,9,9,BK,0)
  c.restore()
def sleepcat(g,x,y,t,eye1,paw):
  c=g.c; c.save(); c.translate(x,y)
  br=1+.03*math.sin(t*3)
  g.ln([(-170,-20),(-250,-30),(-250,-110),(-180,-120)],OR,32)
  g.el(0,-80,190*br,95*br,OR); g.el(20,-60,120,50,CRM,0)
  for k in(-60,-10,40): g.ln([(k,-170),(k+10,-135)],hx('C96F1C'),9,False)
  # paw (swat)
  sx,sy=130,-40; ex,ey=L(220,330,paw),L(-20,-260,paw)
  g.ln([(sx,sy),((sx+ex)/2+20,(sy+ey)/2),((sx+ex)/2+20,(sy+ey)/2),(ex,ey)],OR,34); g.el(ex,ey,28,24,CRM)
  # head
  hx_,hy=170,-130
  for s in(-1,1): g.po([(hx_+s*80,hy-20),(hx_+s*72,hy-118),(hx_+s*16,hy-74)],OR); g.po([(hx_+s*64,hy-48),(hx_+s*62,hy-90),(hx_+s*36,hy-70)],PK,0)
  g.el(hx_,hy,98,82,OR); g.el(hx_,hy+32,48,32,CRM,0)
  for s in(-1,1):
    if s==1 and eye1>0:
      g.el(hx_+40,hy-6,26,26*eye1,WH,6); g.el(hx_+40,hy-6,10,10*eye1,BK,0)
      g.ln([(hx_+14,hy-40),(hx_+66,hy-30)],BK,8,False)
    else:
      c.new_path(); c.arc(hx_+s*40,hy-10,18,.2,pi-.2); c.set_source_rgba(*BK); c.set_line_width(7); c.stroke()
    for k in(0,16): g.ln([(hx_+s*52,hy+28+k),(hx_+s*116,hy+18+k*1.6)],BK,4,False)
  g.po([(hx_-12,hy+18),(hx_+12,hy+18),(hx_,hy+30)],PK,4)
  g.ln([(hx_-14,hy+48),(hx_+14,hy+48)],BK,6,False)
  c.restore()
def zzz(g,x,y,t):
  for i in range(3):
    p=(t*.7+i/3)%1; g.tx('Z',x+40*p+i*10,y-160*p,40+40*p,(1,1,1,1-p*.6),ow=8)
def s_cat(g,t):
  c=g.c; c.save()
  th=math.exp(-cl(t-9.45,0,9)*8)*(t>9.45); c.translate(math.sin(t*90)*14*th,0)
  dawn=E(t,3.2,5.6)
  room(g,(L(.35,1,dawn),L(.38,.86,dawn),L(.6,.7,dawn)),(L(.32,.97,dawn),L(.35,.8,dawn),L(.55,.62,dawn)),hx('8C6248'))
  # window with sun rising
  g.rr(130,420,330,260,14,(L(.2,.6,dawn),L(.25,.82,dawn),L(.5,.98,dawn)),9)
  c.save(); c.rectangle(135,425,320,250); c.clip(); g.el(300,L(720,540,dawn),60,60,hx('FFD45E'),0); c.restore()
  g.ln([(295,420),(295,680)],BK,8,False)
  # mattress
  g.rr(60,1130,720,110,40,hx('5E7FD1'),9); g.rr(80,1100,220,60,28,WH,8)
  # stool
  g.rr(730,1080,280,40,10,hx('A0774F'),9);
  for a in(760,960): g.rr(a,1120,26,120,6,hx('7F5C3A'),7)
  ring=5.59<t<8.91
  eye1=E(t,7.2,7.5) if t<9.6 else 1-E(t,9.6,9.9)
  paw=E(t,8.1,8.75)*.35 if t<8.91 else (1-E(t,9.3,9.8) if t>9.05 else out(t,8.91,9.05))
  sleepcat(g,330,1180,t,eye1,paw)
  if t<8.91:
    hop=-30*abs(math.sin(t*25)) if ring else 0
    clock(g,870,950+hop,0,t,1 if ring else 0)
    if ring:
      k=math.sin(t*30)*.04; c.save(); c.translate(780,620); c.rotate(k-.06); g.tx('TRRRING!',0,0,140,YE,ow=26); c.restore()
  elif t<9.45:
    k=(t-8.91)/.54; clock(g,L(870,1250,k),L(950,800,k)-260*math.sin(k*pi),k*9,t,0)
  if t<5.59 or t>9.7: zzz(g,520,960,t)
  c.restore()
  pop(g,t,9.9,540,500,lambda:card(g,'ALARM: BARKHAAST',False),-.03)

# ---------- #2 doggy vs ghanti ----------
def dogbody(g,x,y,t,d,step):
  for i,a in enumerate((-80,-35,35,80)):
    lift=18*step*(1 if i%2 else -1)
    g.ln([(x+a,y),(x+a+lift*.3,y+105-max(0,lift))],DOG,30); g.el(x+a+lift*.3,y+110-max(0,lift),24,13,CRM)
  g.el(x,y-10,130,75,DOG); g.el(x+d*20,y+10,70,40,CRM,0)
def tail(g,x,y,ang,spin):
  c=g.c
  if spin>.3:
    c.save(); c.translate(x,y); c.scale(1,.35)
    for k in range(3): g.el(0,0,150-k*12,150-k*12,None if True else 0,0);
    c.new_path(); c.arc(0,0,140,0,2*pi); c.set_source_rgba(*DOG,.6*spin); c.set_line_width(46); c.stroke(); c.restore()
  ex,ey=x+140*math.cos(ang),y+140*math.sin(ang)*(.35 if spin>.3 else 1)
  g.ln([(x,y),(ex,ey)],DOG,26)
def door(g,t,op):
  g.rc(640,470,380,780,hx('2E2418'))
  w=380*(1-.8*op)
  g.po([(640,470),(640+w,470+40*op),(640+w,1250-40*op),(640,1250)],hx('B5733E'),9)
  if op<.5:
    g.rr(690,540,280,250,10,hx('A0632F'),7); g.rr(690,860,280,300,10,hx('A0632F'),7); g.el(960,880,14,14,YE,6)
  g.rr(1030,760,40,60,8,WH,6); g.el(1050,790,10,10,RED,4)
def parcel(g,t,x,y,open_):
  g.rr(x-150,y-150,300,150,10,hx('C8955A'),8); g.rc(x-20,y-150,40,150,hx('E7C08A'))
  g.tx('DOGGY KA',x,y-75,40,BK); g.tx('KHAANA',x,y-25,44,RED)
  if open_>0:
    c=g.c
    for q in(-1,1):
      c.save(); c.translate(x+q*150,y-150); c.rotate(-q*open_*2.2); g.rc(-150 if q>0 else 0,-8,150,16,hx('B07A47')); c.restore()
    k=back(t,16.3,16.6); c.save(); c.translate(x,y-150-110*k); c.scale(max(k,.01),max(k,.01))
    g.ln([(-60,0),(60,0)],WH,26); [g.el(q*68,s*14,20,20,WH,7) for q in(-1,1) for s in(-1,1)]; c.restore()
def s_dog(g,t):
  c=g.c; c.save()
  room(g,hx('F3E1C6'),hx('EBD3B2'),hx('9C7A5E'))
  # photo frame on wall
  g.rr(120,450,240,180,10,hx('6B4E36'),8); g.rr(140,470,200,140,6,hx('A9D8EE'),0); g.el(240,560,50,30,hx('7CC36B'),0)
  op=E(t,15.55,16.0)
  door(g,t,op)
  if t>15.55: parcel(g,t,830,1240,E(t,16.1,16.4))
  bark=any(b<t<b+.35 for b in BARKS)
  spin=E(t,18.7,19.9); lift=E(t,20.45,21.1)
  hover=lift*(-340)+(8*math.sin(t*12)*lift)
  # dog
  x=360; y=1110+hover; d=1
  st=math.sin(t*14) if 12.6<t<15.5 else 0
  lean=(10 if bark else 0)
  if lift>0:
    for i in range(4): g.ln([(x-120+i*80,1270),(x-100+i*80,1300)],(1,1,1,.7),8,False)
    g.el(x,1250,150*(1-lift*.5),20,(0,0,0,.18),0)
  else: g.el(x,1250,170,20,(0,0,0,.18),0)
  ang=(-2.2+.5*math.sin(t*14*(1+spin)) if spin<.3 else -t*40)
  tail(g,x-110,y-40-(90*spin),ang,spin) if spin>.3 else tail(g,x-110,y-40,ang,0)
  if spin>.3: g.ln([(x-110,y-40),(x-110,y-130)],DOG,22)
  dogbody(g,x+lean,y,t,d,st)
  look=(1,0) if t<16.6 else (.8,.4)
  doghead(g,x+70+lean*2,950+hover-(6*abs(st)),.62,t,False,look[0],look[1],.05*st)
  if bark: g.el(x+70+lean*2,950+hover+48,22,18,hx('8E2430'),6)
  for b in BARKS:
    if b<t<b+.45:
      k=back(t,b,b+.2); c.save(); c.translate(560,700+(b-12.7)*60); c.rotate(-.1+.05*math.sin(b)); c.scale(k,k); g.tx('BHOW!',0,0,110,WH,ow=22); c.restore()
  if 11.53<t<12.5: c.save(); c.translate(860,700); c.rotate(.05); g.tx('DING DONG',0,0,96,YE,ow=22); c.restore()
  if 16.74<t<18.7:
    k=back(t,17.2,17.45) if t>17.2 else 0
    if k>0: c.save(); c.translate(560,720); c.scale(k,k); g.tx('♥',0,40,180,RED,font='DejaVu Sans',ow=14); c.restore()
  c.restore()
  pop(g,t,20.6,540,470,lambda:card(g,'UDAAN: SAFAL',True),.03)

# ---------- #1 bandar ka timer photo ----------
def phone(g,x,y,t,num):
  for q in(-1,0,1): g.ln([(x,y+60),(x+q*70,y+260)],hx('444444'),10,False)
  g.rr(x-75,y-120,150,190,20,hx('222222'),8); g.rr(x-62,y-106,124,162,12,hx('7FD0F0'),0)
  if num: g.tx(num,x,y+20,110,WH,ow=14)
  g.el(x,y-90,8,8,hx('555555'),0)
def grass(g):
  g.rc(0,1240,W,700,hx('7CC36B')); g.rc(0,1225,W,22,OL)
  for i in range(30): g.ln([(i*38,1250),(i*38+8,1225)],hx('5AA44C'),6,False)
def group(g,t,still=False):
  tt=2 if still else t
  cat(g,610,1240,'sit',tt,0,.9,.9)
  dogbody(g,870,1130,tt,-1,0); doghead(g,810,965,.6,tt,False,0,0,0)
def s_mon(g,t):
  c=g.c; c.save()
  outdoor(g); grass(g)
  num=''
  if 24.6<t<26.47: num=str(3-int((t-24.6)/.65)) if t<26.55 else ''
  if t<26.47:
    phone(g,140,980,t,num)
    group(g,t)
    # monkey
    if t<25.5:
      mx=L(-200,330,out(t,21.44,22.6)); bob=-10*abs(math.sin(t*9)) if t<22.6 else 0
      press=23.7<t<24.6
      monkey(g,mx,1010+bob,.9,t,(-140,180),(-170,-60) if press else (150,170),'g' if t>24.6 else 'n',False,(-1,0) if press else (.6,0))
    else:
      k=(t-25.5)/.97; mx=L(330,1000,k); my=1010-260*math.sin(cl(k)*pi*.9)
      c.save(); c.translate(mx,my); c.rotate(.5*k); monkey(g,0,0,.9,t,(-60,-220),(200,-150),'o',False,(1,-.3)); c.restore()
      for i in range(4): g.ln([(mx-260-i*40,my-80+i*40),(mx-160-i*40,my-80+i*40)],(1,1,1,.8),10,False)
    c.restore()
  else:
    g.rc(0,0,W,H,hx('2B2B3A')); c.restore()
    z=1+.9*E(t,29.2,29.6)
    c.save(); c.translate(540,820); c.rotate(-.04); c.scale(z,z)
    c.translate(-L(0,370,E(t,29.2,29.6)),-L(0,215,E(t,29.2,29.6)))
    k=back(t,26.6,26.95)
    c.scale(max(k,.01),max(k,.01))
    g.rr(-400,-470,800,900,16,WH,10)
    c.save(); c.rectangle(-360,-430,720,700); c.clip()
    c.translate(-360-180*.0,-430); c.scale(.72,.72); c.translate(-80,-180)
    outdoor(g); grass(g); group(g,t,True)
    # just the tail + blur at the right edge
    g.ln([(1120,1110),(1035,1130),(1010,1050),(1050,1005)],BR,28)
    for i in range(4): g.ln([(990,870+i*55),(1120,870+i*55)],(.55,.33,.2,.6),18,False)
    c.restore()
    g.tx('GROUP PHOTO',0,370,64,BK)
    c.restore()
    if 28.0<t<29.2:
      k=back(t,28.0,28.25); c.save(); c.translate(835,1180); c.scale(k,k); g.tx('⬆',0,0,140,YE,font='DejaVu Sans',ow=14); c.restore(); pop(g,t,28.1,540,1338,lambda:g.tx('YE RAHE PHOTOGRAPHER',0,0,64,WH,ow=14))
  fl=1-E(t,26.47,26.9) if t>26.47 else 0
  if fl>0: g.rc(0,0,W,H,(1,1,1,fl))

SC=[(0,2.85,lambda g,t:desk(g,t,0,['TEEN GHATNAAYEIN','SAMAJHDAARI: 0'])),(2.85,10.4,s_cat),(10.4,21.4,s_dog),(21.4,29.85,s_mon),(29.85,99,lambda g,t:desk(g,t,29.85,['AISA EK DOST','HAI?']))]
CAP=[(0,1.3,'TEEN GHATNAAYEIN'),(1.3,2.85,'SAMAJHDAARI: SHUNYA'),
(2.85,3.6,'NUMBER TEEN'),(3.6,5.55,'SUBAH 6 BAJE...'),(5.55,7.15,'ALARM KI DUTY SHURU'),(7.15,8.9,'BILLI NE AANKH KHOLI'),(8.9,10.4,'ALARM BARKHAAST'),
(10.4,11.5,'NUMBER DO'),(11.5,12.6,'GHANTI BAJI'),(12.6,15.5,'DARWAAZE KO CHETAVANI'),(15.5,16.75,'PARCEL KHULA'),(16.75,18.7,'ANDAR USI KA KHAANA'),(18.7,20.45,'POONCH: FULL SPEED'),(20.45,21.4,'JANAAB UD GAYE'),
(21.4,22.6,'NUMBER EK'),(22.6,25.2,'GROUP PHOTO: TIMER ON'),(25.2,26.45,'BANDAR JI KI DAUD'),(26.45,28.0,'PHOTO MEIN SAB AAYE'),(28.0,29.2,'PHOTOGRAPHER BHI...'),(29.2,29.85,'THODA SA'),
(29.85,31.9,'AISA EK DOST HAI?'),(31.9,99,'YE USE BHEJ DO')]

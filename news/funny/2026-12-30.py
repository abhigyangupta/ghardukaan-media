# Funny reel 2026-12-30: billi vs steel ka glass (waapas table par), doggy ka khoya-paaya vibhaag (sofe ke neeche), bandar ji ki mehndi (pair se khujli).
from engine import *
LABEL='MASTI'
DATE=''
T=33.5
VOICE=[(f'../voice/funny-2026-12-30/{f}.mp3',t) for f,t in (('h',.05),('a1',2.92),('a2',6.5),('b1',12.17),('b2',15.8),('c1',21.79),('c2',25.59),('d',30.95))]
SRC=[]
GRN=hx('19A65A'); STL=hx('C9D1D9'); MEH=hx('8A3B12'); MARI=hx('F7931E')
SFX=[(4.2,'ding',84),(4.4,'slide',300,420,1.9),(6.45,'slide',900,300,.4),(6.88,'thud',160),(6.9,'ding',96),(7.05,'ding',100),(7.2,'ding',96),
(7.9,'slide',400,900,.5),(8.5,'slide',600,1200,.45),(9.95,'thud',140),(9.97,'ding',91),(10.45,'ding',84),(11.41,'thud',70),(11.43,'ding',57),
(13.2,'slide',500,300,.7),(14.3,'slide',300,700,.5),(14.95,'thud',90),(15.35,'thud',90),(15.82,'ding',88),(16.86,'ding',84),(17.97,'ding',86),
(18.7,'ding',93),(18.85,'ding',95),(19.0,'ding',98),(20.05,'win'),
(22.85,'ding',84),(25.6,'ding',76),(26.7,'slide',800,1000,.25),(27.0,'slide',1000,800,.25),(27.3,'slide',800,1000,.25),(27.96,'slide',300,900,.5),
(28.5,'slide',600,800,.15),(28.75,'slide',800,600,.15),(29.0,'slide',600,800,.15),(29.85,'win')]
TICKER='STEEL KE GLASS NE INTERVIEW SE MANA KIYA   •   SOFE KE NEECHE AB BHI 2 CHAMMACH LAAPATA   •   MEHNDI KA RANG GEHRA AAYA   •   '
NUM=[(2.92,12.17,3),(12.17,21.79,2),(21.79,30.95,1)]

def label(g,txt,col=WH,tc=BK,w=760):
  g.rr(-w/2,-72,w,144,26,col,9); g.tx(txt,0,32,84,tc,maxw=w-60)
def card(g,lab,ok):
  g.rr(-360,-70,720,140,26,WH,9); g.tx(lab,-320,26,72,BK,'l',maxw=500); g.el(270,0,52,52,GRN if ok else RED,7)
  g.tx('✓' if ok else '✗',270,30,80,WH,font='DejaVu Sans',bold=True)
def boom(g,t,a,x,y,txt,sz=110,r=-.08):
  k=back(t,a,a+.2); c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(max(k,.01),max(k,.01)); g.tx(txt,0,0,sz,YE,ow=22); c.restore()

# ---------- #3 billi vs steel ka glass ----------
def glass(g,x,y,r=0,sq=1):
  c=g.c; c.save(); c.translate(x,y+75); c.scale(1/sq,sq); c.translate(0,-75); c.rotate(r)
  g.po([(-46,75),(46,75),(58,-75),(-58,-75)],STL,8)
  g.ln([(-30,55),(-38,-55)],(1,1,1,.85),10,False); g.ln([(-50,-40),(50,-40)],hx('A9B3BD'),5,False)
  g.el(0,-75,58,12,hx('E6EBF0'),7); c.restore()
def catsit(g,x,y,s,t,mood,lx,ly,paw):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  q=math.sin(t*5)*30
  g.ln([(-90,-40),(-210,-20),(-200+q,-150),(-150+q,-190)],OR,34)
  g.el(-30,-95,125,105,OR); g.el(-70,-22,60,26,OR); g.el(20,-22,46,24,CRM)
  if paw: g.ln([(60,-120),paw],OR,40); g.el(*paw,30,26,CRM)
  else: g.el(70,-22,46,24,OR)
  cathead(g,52,-235,mood,t,lx,ly); c.restore()
def table(g):
  g.rr(230,990,700,40,10,hx('A0703F'),9)
  for a in(270,860): g.rr(a,1030,36,230,6,hx('8A5E33'),8)
def s_cat(g,t):
  c=g.c; room(g,hx('FFE3B8'),hx('FFD9A0'),hx('C9784A')); table(g)
  # glass position
  TY=915
  if t<6.3:
    u=E(t,4.4,6.3); u=u+.03*math.sin(u*pi*8)*(0<u<1); gx,gy,gr,sq=L(600,880,u),TY,0,1
  elif t<6.88:
    if t<6.5: k=E(t,6.3,6.5); gx,gy,gr=880+20*k,TY+10*k,.6*k
    else: k=cl((t-6.5)/.38); gx,gy,gr=L(900,960,k),L(TY+10,1225,k*k),L(.6,1.4,k)
    sq=1
  elif t<7.88:
    d=math.exp(-(t-6.88)*3); gx,gy,gr,sq=960,1225,.35*d*math.sin((t-6.88)*30),1
  elif t<9.95:
    u=cl((t-7.88)/2.07); gx=L(960,600,u); gy=L(1225,TY,u)-760*4*u*(1-u); gr=4*pi*E(t,8.0,9.75); sq=1
  else:
    d=math.exp(-(t-9.95)*9); gx,gy,gr,sq=600,TY,0,1+.25*d
  # cat
  pushing=4.4<t<6.3; reach=E(t,4.2,4.5)*(1-E(t,6.3,6.6))
  paw=None
  if reach>0:
    px=(gx-60-360)/.7; py=(925-1000)/.7; paw=(L(70,px,reach),L(-30,py,reach))
  if t<4.2: mood,lx,ly='s',.8,.3
  elif t<6.5: mood,lx,ly='c',.6,0
  elif t<7.88: mood,lx,ly='c',.9,.9
  elif t<9.95: mood,lx,ly='s',(gx-400)/600,(gy-800)/500
  elif t<11.41: mood,lx,ly='s',.9,.2
  else: mood,lx,ly='d',0,0
  catsit(g,360,1000,.7,t,mood,cl(lx,-1,1),cl(ly,-1,1),paw)
  glass(g,gx,gy,gr,sq)
  if 7.88<t<9.8:
    for i in range(3):
      a=gr-i*.5; g.ln([(gx-90*math.cos(a),gy-90*math.sin(a)),(gx-130*math.cos(a+.3),gy-130*math.sin(a+.3))],(1,1,1,.7),8,False)
  if 6.88<t<7.85: boom(g,t,6.88,720,1170,'TANNN!',120,.06)
  if 4.2<t<6.45: pop(g,t,4.22,540,450,lambda:label(g,'MISSION: GIRAO'),-.03)
  if 6.45<t<7.85: pop(g,t,6.5,540,450,lambda:label(g,'STEEL KA GLASS',STL),.03)
  if t>9.95 and t<10.45: boom(g,t,9.95,600,700,'WAAPAS!',100,-.05)
  if t>10.45: pop(g,t,10.45,540,440,lambda:card(g,'GLASS: 1',True),-.02)
  if t>11.41: pop(g,t,11.41,560,610,lambda:card(g,'BILLI: 0',False),.03)

# ---------- #2 doggy ka khoya-paaya ----------
def dogbody(g,x,y,t,step):
  for i,a in enumerate((-80,-35,35,80)):
    lift=18*step*(1 if i%2 else -1)
    g.ln([(x+a,y),(x+a+lift*.3,y+105-max(0,lift))],DOG,30); g.el(x+a+lift*.3,y+110-max(0,lift),24,13,CRM)
  g.el(x,y-10,130,75,DOG); g.el(x+20,y+10,70,40,CRM,0)
def ball(g,x,y,r=30): g.el(x,y,r,r,hx('C8202B'),6); g.ln([(x-r*.7,y-r*.3),(x+r*.7,y+r*.3)],(1,1,1,.8),4,False)
def remote(g,x,y,r):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); g.rr(-70,-22,140,44,12,hx('2B2B33'),6)
  g.el(-45,0,9,9,RED,0)
  for i in range(3): g.el(-10+i*25,0,7,7,WH,0)
  c.restore()
def sock(g,x,y,r):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r)
  g.po([(-25,-60),(25,-60),(25,20),(70,20),(70,55),(-25,55)],hx('3FA7D6'),6)
  for k in(-40,-15): g.rc(-22,k,44,10,WH)
  c.restore()
def coin(g,x,y,r): g.el(x,y,24*abs(math.cos(r))+4,24,YE,5)
def sofa(g,t):
  c=g.c; sh=.012*math.sin(t*40)*(14.95<t<19.9)*(1 if int(t*3)%2 else .4)
  c.save(); c.translate(540,1240); c.rotate(sh); c.translate(-540,-1240)
  g.rr(250,760,580,260,40,hx('7C4FA8'),9)
  g.rr(250,960,580,220,30,hx('8E62BA'),9)
  for a in(270,550): g.rr(a,975,260,70,24,hx('9F76C9'),7)
  for a in(200,780): g.rr(a,880,100,300,40,hx('6A3F95'),9)
  g.rc(260,1180,560,58,hx('2A1D33'))
  for a in(270,790): g.rr(a,1180,24,60,6,hx('4A2F22'),6)
  c.restore()
def FLY(t,a,x1,y1,h=420,d=.55):
  u=cl((t-a)/d); x=L(540,x1,u); y=L(1215,y1,u)-h*4*u*(1-u); return x,y,u
def s_dog(g,t):
  c=g.c; room(g,hx('CFE3D6'),hx('C3DACB'),hx('9C7A5A'))
  g.rr(40,600,150,190,14,hx('EAF3EE'),9); g.ln([(115,600),(115,790)],BK,7,False)
  sofa(g,t)
  # ball rolling under
  if 13.2<t<14.05:
    u=cl((t-13.2)/.85); ball(g,L(-40,500,u),L(1275,1225,u*u))
  # items out
  items=[(15.8,200,1290,'ball'),(16.84,370,1295,'remote'),(17.95,730,1290,'sock'),(18.68,870,1300,'coin'),(18.83,940,1300,'coin'),(18.98,1010,1300,'coin')]
  for a,x1,y1,k in items:
    if t<a or (k=='ball' and t>20.0): continue
    x,y,u=FLY(t,a,x1,y1); r=u*6
    if k=='ball': ball(g,x,y)
    elif k=='remote': remote(g,x,y,r if u<1 else .1)
    elif k=='sock': sock(g,x,y,r if u<1 else -.2)
    else: coin(g,x,y,r*3 if u<1 else 0)
  # dog
  if 14.3<t<14.95:
    u=E(t,14.3,14.95); x=L(1200,700,u); step=math.sin(t*24)
    c.save(); c.translate(x,0); c.scale(-1,1); c.translate(-x,0)
    wag=math.sin(t*24); g.ln([(x-120,1080),(x-190+20*wag,990-30*abs(wag))],DOG,24)
    dogbody(g,x,1130,t,step); doghead(g,x+70,965,.6,t,False,.9,.3,.05*step); c.restore()
  elif 14.95<=t<20.0:
    # rear end sticking out from under the sofa, tail going mad
    x=540; y=1215; wag=math.sin(t*(30 if t>15.8 else 14))
    g.ln([(x+110,y-20),(x+200+30*wag,y-110-20*abs(wag))],DOG,24)
    for a in(60,110): g.ln([(x+a,y+10),(x+a+30,y+60)],DOG,28); g.el(x+a+34,y+64,26,13,CRM)
    c.save(); c.translate(x+60,y); c.rotate(.04*math.sin(t*20)); g.el(0,0,110,52,DOG); c.restore()
    if t>15.7:
      for i,(sx,sy) in enumerate(((x+260,1060),(x+330,1150))):
        if int(t*5+i)%2: g.tx('!',sx,sy,70,YE,ow=8)
  elif t>=20.0:
    k=back(t,20.0,20.35); x=540; y=L(1300,1130,cl(k))
    wag=math.sin(t*22); g.ln([(x-120,y-50),(x-190+20*wag,y-140-30*abs(wag))],DOG,24)
    dogbody(g,x,y,t,0); doghead(g,x+70,y-165,.6,t,False,0,-.2,-.06)
    ball(g,x+70,y-115,28)
  if 13.2<t<14.6: pop(g,t,13.4,540,450,lambda:label(g,'BALL GAYAB!'),-.03)
  if 15.8<t<20.0:
    n=sum(1 for a,*_ in items if t>=a+.3)
    k=back(t,15.85,16.1); c.save(); c.translate(540,450); c.rotate(.02); c.scale(max(k,.01),max(k,.01))
    g.rr(-340,-72,680,144,26,WH,9); g.tx(f'MILA: {n} CHEEZ'+('EIN' if n!=1 else ''),0,32,84,BK,maxw=620); c.restore()
  if t>20.0:
    k=back(t,20.05,20.35); c.save(); c.translate(540,470); c.rotate(-.03); c.scale(max(k,.01),max(k,.01))
    g.ln([(-250,-160),(-250,-72)],BK,6,False); g.ln([(250,-160),(250,-72)],BK,6,False)
    g.rr(-400,-80,800,160,20,YE,9); g.tx('KHOYA-PAAYA VIBHAAG',0,30,80,BK,maxw=740); c.restore()

# ---------- #1 bandar ji ki mehndi ----------
def monkey2(g,x,y,s,t,hl,hr,mood,look,foot,fx):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  g.ln([(90,120),(260,160),(290+20*math.sin(t*3),0),(210+20*math.sin(t*3),-30)],BR,28)
  g.el(0,110,112,130,BR); g.el(0,130,70,88,TAN,0)
  g.el(-92,225,62,34,TAN)
  if foot<=0: g.el(92,225,62,34,TAN)
  for q in(-1,1): g.el(q*135,-85,42,46,BR); g.el(q*135,-85,22,26,TAN,0)
  g.el(0,-90,132,122,BR); g.el(-42,-105,58,60,TAN,0); g.el(42,-105,58,60,TAN,0); g.el(0,-42,96,62,TAN,0)
  for q in(-1,1): eye(g,q*42,-108,29,*look,.55)
  g.el(-10,-58,6,5,BK,0); g.el(10,-58,6,5,BK,0)
  if mood=='g':
    c.new_path(); c.arc(0,-40,58,.1,pi-.1); c.close_path(); g.fs(WH,7); g.ln([(-46,-14),(46,-14)],BK,4,False)
    for k in(-24,0,24): g.ln([(k,-32),(k,8)],BK,4,False)
  elif mood=='o': g.el(0,-22,20,18,hx('8E2430'),6)
  elif mood=='w': g.ln([(-30,-22),(-15,-30),(0,-22),(15,-30),(30,-22)],BK,7,False)
  else: c.new_path(); c.arc(8,-46,34,.4,pi-.6); c.set_source_rgba(*BK); c.set_line_width(7); c.stroke()
  for q,h in((-1,hl),(1,hr)):
    sh=(q*95,50); m=((sh[0]+h[0])/2+q*34,(sh[1]+h[1])/2+40)
    g.ln([sh,m,m,h],BR,36)
  if foot>0:
    ft=(L(92,30+fx,foot),L(225,-45,foot)); kn=(L(120,230,foot),L(200,120,foot))
    g.ln([(60,190),kn,kn,ft],BR,36); g.el(ft[0],ft[1],44,30,TAN,7,-.6*foot)
    for k in(-1,0,1): g.el(ft[0]-30+k*4,ft[1]-26+k*18,10,10,TAN,5)
  c.restore()
def palm(g,x,y,p,t):
  c=g.c; g.el(x,y,62,66,TAN,7)
  for k in range(4): a=-pi/2+(k-1.5)*.42; g.el(x+80*math.cos(a),y+80*math.sin(a),17,28,TAN,6,a+pi/2)
  g.el(x+66,y+10,16,26,TAN,6,.9)
  if p<=0: return
  g.el(x,y,22*min(1,p*3),22*min(1,p*3),MEH,0)
  for i in range(int(12*cl((p-.25)/.5))): a=i*pi/6; g.el(x+40*math.cos(a),y+40*math.sin(a),6,6,MEH,0)
  if p>.75:
    for k in range(4): a=-pi/2+(k-1.5)*.42; g.el(x+88*math.cos(a),y+88*math.sin(a),7,7,MEH,0)
def shaadi(g):
  g.rc(0,0,W,H,hx('F6C66B'))
  for i in range(7): g.rc(i*170-20,0,80,1240,(1,1,1,.12))
  for j,yy in enumerate((330,420)):
    for i in range(24): x=i*48; g.el(x,yy+30*math.sin(i*.55+j),20,20,MARI if i%2 else YE,4)
  for x in(60,1020):
    for i in range(14): g.el(x,330+i*58,20,20,MARI if i%2 else YE,4)
  g.rc(0,1240,W,700,hx('B3122E')); g.rc(0,1225,W,22,OL)
  for i in range(10): g.el(i*120+40,1290,14,8,YE,0)
def cone(g,x,y,r):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); g.po([(0,0),(-22,-110),(22,-110)],hx('2E7D32'),6); g.rc(-22,-118,44,12,hx('C8A15A')); c.restore()
def s_mon(g,t):
  c=g.c; shaadi(g)
  S=1.45; MX,MY=540,880
  itch=26.67<t<27.94
  jit=8*math.sin(t*40) if itch else 0
  hl=(-245+jit,-45); hr=(245-jit,-45)
  fu=E(t,27.94,28.4)*(1-E(t,30.0,30.5)); fx=18*math.sin(t*22) if 28.4<t<29.85 else 0
  if t<25.5: mood,look='n',(-.8,.4)
  elif t<26.67: mood,look='n',(0,0)
  elif t<27.94: mood,look='w',(0,.9)
  elif t<29.85: mood,look='o' if t<28.4 else 'g',(0,.6)
  else: mood,look='g',(0,0)
  monkey2(g,MX,MY,S,t,hl,hr,mood,look,fu,fx)
  lp=(MX+hl[0]*S,MY+hl[1]*S); rp=(MX+hr[0]*S,MY+hr[1]*S)
  pl=E(t,22.9,25.3)
  palm(g,*lp,pl,t); palm(g,*rp,1,t)
  # cat the mehndi artist with the cone
  if t<26.0:
    cin=E(t,21.9,22.6)*(1-E(t,25.4,26.0)); cxh=L(-150,150,cin)
    if pl<1 and t>22.9:
      a=t*5; tip=(lp[0]+38*math.cos(a)*(1-pl*.3),lp[1]+38*math.sin(a))
    else: tip=(lp[0]-60,lp[1]+150)
    tip=(L(cxh+60,tip[0],cin),L(1150,tip[1],cin))
    g.ln([(cxh+40,1180),tip],OR,34); cone(g,tip[0],tip[1]+5,.5)
    c.save(); c.translate(cxh,1150); c.scale(.7,.7); cathead(g,0,0,'c',t,.5,-.6); c.restore()
  # itch marks around the nose
  nx,ny=MX,MY-50*S
  if itch or 27.94<=t<28.5:
    for i in range(6):
      a=i*pi/3+t*6; r=70+10*math.sin(t*30+i)
      g.ln([(nx+r*math.cos(a),ny+r*math.sin(a)),(nx+(r+28)*math.cos(a+.2),ny+(r+28)*math.sin(a+.2))],RED,7,False)
  if 22.85<t<25.55:
    k=back(t,22.85,23.1); c.save(); c.translate(540,450); c.rotate(-.02); c.scale(max(k,.01),max(k,.01))
    g.rr(-380,-72,760,144,26,WH,9); g.tx('MEHNDI: 2 GHANTE',0,32,84,BK,maxw=700); c.restore()
  if 25.59<t<26.67: pop(g,t,25.6,540,450,lambda:label(g,'2 SECOND BAAD...',YE),.03)
  if 26.67<t<27.94: pop(g,t,26.7,540,440,lambda:card(g,'HAATH: BAND',False),-.02)
  if 27.94<t<29.85: pop(g,t,27.96,540,450,lambda:label(g,'JUGAAD: PAIR!',YE),.03)
  if t>29.85: pop(g,t,29.85,540,440,lambda:card(g,'MEHNDI: SAFE',True),-.02)

SC=[(0,2.92,lambda g,t:desk(g,t,0,['AAJ KI 3 GHATNAAYEIN','LOGIC: CHHUTTI PAR'])),(2.92,12.17,s_cat),(12.17,21.79,s_dog),(21.79,30.95,s_mon),(30.95,99,lambda g,t:desk(g,t,30.95,['AISA EK DOST','HAI?']))]
CAP=[(0,1.15,'AAJ KI 3 GHATNAAYEIN'),(1.15,2.92,'LOGIC: CHHUTTI PAR'),
(2.92,4.15,'NUMBER TEEN'),(4.15,6.45,'BILLI KA MISSION: GIRAO'),(6.45,7.85,'GLASS NIKLA STEEL KA'),(7.85,10.4,'UCHHLA, GHOOMA, WAAPAS!'),(10.4,12.17,'GLASS 1, BILLI 0'),
(12.17,13.15,'NUMBER DO'),(13.15,15.75,'BALL SOFE KE NEECHE'),(15.75,16.8,'BALL MILI...'),(16.8,19.95,'REMOTE, MOZA, 3 SIKKE BHI'),(19.95,21.79,'DOGGY: KHOYA-PAAYA VIBHAAG'),
(21.79,22.8,'NUMBER EK'),(22.8,25.55,'BANDAR JI KI MEHNDI'),(25.55,27.9,'2 SECOND BAAD: KHUJLI'),(27.9,29.8,'JUGAAD: PAIR SE!'),(29.8,30.95,'MEHNDI SURAKSHIT'),
(30.95,32.0,'AISA EK DOST HAI?'),(32.0,99,'YE USE BHEJ DO')]

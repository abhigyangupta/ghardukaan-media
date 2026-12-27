# Funny reel 2026-12-27: doggy ki sair vs kohra, bandar ka dosa aur pankha, billi keyboard se team lead.
from engine import *
LABEL='MASTI'
DATE=''
T=32.9
VOICE=[(f'../voice/funny-2026-12-27/{f}.mp3',t) for f,t in (('h',.05),('a1',2.91),('a2',8.18),('b1',12.2),('b2',16.22),('c1',20.45),('c2',25.52),('d',29.5))]
SRC=[]
STEPS=[6.35+i*.22 for i in range(8)]
KEYS=[21.75+i*.2 for i in range(9)]
SFX=[(4.0,'ding',84),(4.4,'ding',91)]+[(s,'thud',230) for s in STEPS]+[
(8.2,'slide',260,180,.45),(9.45,'slide',900,300,.8),(10.1,'ding',96),(10.7,'slide',600,250,.55),(11.35,'thud',90),(11.6,'ding',72),
(15.9,'slide',300,1300,.45),(16.95,'thud',150),(17.05,'ding',88),(17.75,'ding',79),(18.95,'ding',84),(19.35,'win'),
]+[(k,'ding',98) for k in KEYS]+[(23.95,'slide',400,1500,.3),(24.25,'thud',100),(26.0,'ding',76),(26.85,'ding',91),(28.0,'win')]
TICKER='PANKHA AB DOSA SPECIALIST   •   KOHRE NE MAAFI MAANGNE SE INKAAR KIYA   •   KEYBOARD NE CHHUTTI KI ARZI DI   •   '
NUM=[(2.85,12.15,3),(12.15,20.4,2),(20.4,29.42,1)]
GRN=hx('19A65A'); FOG=(.93,.95,.98)

def card(g,lab,ok):
  g.rr(-360,-70,720,140,26,WH,9); g.tx(lab,-320,26,72,BK,'l',maxw=500); g.el(270,0,52,52,GRN if ok else RED,7)
  g.tx('✓' if ok else '✗',270,30,80,WH,font='DejaVu Sans',bold=True)
def dogbody(g,x,y,t,step):
  for i,a in enumerate((-80,-35,35,80)):
    lift=18*step*(1 if i%2 else -1)
    g.ln([(x+a,y),(x+a+lift*.3,y+105-max(0,lift))],DOG,30); g.el(x+a+lift*.3,y+110-max(0,lift),24,13,CRM)
  g.el(x,y-10,130,75,DOG); g.el(x+20,y+10,70,40,CRM,0)
def lids(g,x,y,s,k):
  if k<=0: return
  c=g.c
  for q in(-1,1):
    ex,ey,r=x+q*55*s,y-28*s,36*s
    c.save(); c.rectangle(ex-r-6,ey-r-6,2*r+12,(2*r+12)*k); c.clip(); g.el(ex,ey,r,r,DOG,6); c.restore()
def zzz(g,x,y,t):
  for i in range(3):
    p=(t*.7+i/3)%1; g.tx('Z',x+40*p+i*10,y-160*p,40+40*p,(1,1,1,1-p*.6),ow=8)

# ---------- #3 doggy ki sair vs kohra ----------
def s_dog(g,t):
  c=g.c; c.save()
  room(g,hx('F6E3C4'),hx('EED6B2'),hx('9C7A5E'))
  op=E(t,8.18,8.7)
  # door with fog outside
  g.rc(640,470,380,780,FOG); g.el(830,700,120,60,(1,1,1,.9),0); g.el(760,980,140,70,(1,1,1,.9),0)
  w=380*(1-.85*op); g.po([(640,470),(640+w,470+40*op),(640+w,1250-40*op),(640,1250)],hx('B5733E'),9)
  if op<.5: g.rr(690,540,280,250,10,hx('A0632F'),7); g.rr(690,860,280,300,10,hx('A0632F'),7); g.el(960,880,14,14,YE,6)
  # mat
  g.el(260,1262,230,34,hx('3F7CC2'),8)
  # leash on hook
  if t>4.0:
    k=back(t,4.0,4.3); sw=.12*math.sin(t*4); c.save(); c.translate(560,450); c.rotate(sw); c.scale(max(k,.01),max(k,.01))
    g.el(0,0,14,14,hx('777777'),6); g.ln([(0,0),(-10,140),(10,260)],RED,16); g.el(14,300,40,44,None,0); c.new_path(); c.arc(14,300,40,0,2*pi); c.set_source_rgba(*RED); c.set_line_width(16); c.stroke(); c.restore()
  # fog creeping in
  fg=E(t,9.4,10.4); back_=E(t,10.65,11.3)
  if fg>0:
    for i in range(14):
      a=i*1.7; d=fg*(120+i*45); bx=820-d+40*math.sin(t*1.3+a); by=560+(i*53)%700
      g.el(bx,by,130+30*math.sin(a),75,(1,1,1,.85*fg),0)
    g.rc(0,0,W,1370,(1,1,1,.32*fg*(1-.5*back_)))
  # dog position
  run=E(t,6.3,7.95); back_=E(t,10.65,11.3)
  x=L(L(260,470,run),250,back_); step=math.sin(t*22) if 6.3<t<7.95 else 0
  fg=E(t,9.4,10.4); shv=8*math.sin(t*70)*(9.7<t<10.65)
  x+=shv
  wag=math.sin(t*(30 if t>4.4 else 4))
  g.ln([(x-120,1080),(x-190+20*wag,990-30*abs(wag))],DOG,24)
  dogbody(g,x,1120,t,step)
  hy=960-6*abs(step)-(12 if 4.4<t<6.3 else 0)
  doghead(g,x+70,hy,.62,t,False,.9 if t>4.3 and t<9.4 else 0,-.4 if t>4.3 and t<6.3 else 0,.05*step)
  lid=.6 if t<4.4 else (0 if t<9.7 else .35)
  lids(g,x+70,hy,.62,lid)
  if t<4.3: zzz(g,x+150,hy-60,t)
  if 9.9<t<11.3:
    g.po([(x+60,hy+30),(x+80,hy+30),(x+70,hy+80)],(.75,.9,1),5)
    k=back(t,9.9,10.15); c.save(); c.translate(x+80,hy-170); c.rotate(-.08); c.scale(k,k); g.tx('BRRR!',0,0,110,WH,ow=22); c.restore()
  # blanket drop
  if t>11.15:
    k=out(t,11.15,11.35); by=L(500,880,k)
    g.rr(x-210,by,420,390,60,hx('D94C7A'),9)
    for j in range(3): g.ln([(x-180,by+80+j*100),(x-90,by+60+j*100),(x,by+80+j*100),(x+90,by+60+j*100),(x+180,by+80+j*100)],hx('F7C6D6'),10,False)
    if k>.95: eye(g,x+35,by+40,26,.3,0,.6); eye(g,x+105,by+40,26,.3,0,.6)
  c.restore()
  pop(g,t,11.55,540,470,lambda:card(g,'SAIR: KAL PAR',False),-.03)

# ---------- #2 bandar ka dosa ----------
def fan(g,a):
  c=g.c; g.ln([(540,150),(540,320)],hx('555555'),12,False)
  for i in range(3):
    b=a+i*2*pi/3; ex,ey=540+300*math.cos(b),340+90*math.sin(b)
    g.ln([(540,340),(ex,ey)],(.85,.85,.88,.9),46)
  g.el(540,340,52,26,hx('C9C9CF'),8)
def chefhat(g,x,y):
  g.rr(x-75,y-40,150,50,12,WH,7)
  for d in(-50,0,50): g.el(x+d,y-80,52,52,WH,7)
  g.rc(x-68,y-42,136,30,WH)
def s_mon(g,t):
  c=g.c; c.save()
  room(g,hx('CFE8E0'),hx('C2DED5'),hx('8C9E98'))
  a=t*9
  fan(g,a)
  stuck=t>16.95
  # monkey + tawa
  mx,my=250,880
  flip=math.sin(pi*E(t,15.85,16.15))
  ty=1000-90*flip
  up=17.4<t<18.7
  hr=(185,(ty-my)+5)
  hl=(-150,170) if not up else (-230,-170)
  look=(.6,.2) if t<16.0 else ((0,-1) if t<18.7 else (math.cos(a)*.9,-.8))
  monkey(g,mx,my,1.0,t,hl,hr,'g' if t<16.95 else ('o' if t<18.7 else 'n'),False,look,True)
  chefhat(g,mx,my-190)
  g.ln([(mx+185,ty+5),(470,ty)],hx('333333'),20)
  g.el(620,ty,160,30,hx('2E2E2E'),8)
  dosa=lambda x,y,r,s=1: g.el(x,y,130*s,26*s,hx('E5A84B'),7,r)
  if t<16.1:
    dosa(620,ty-22,0)
    if t<15.8:
      for i in range(2):
        c.new_path(); X=570+i*100
        for k in range(18): c.line_to(X+12*math.sin(k*.5+t*5),ty-40-k*8)
        c.set_source_rgba(1,1,1,.6); c.set_line_width(9); c.stroke()
  elif not stuck:
    k=(t-16.1)/.85; dx,dy=L(620,540+300*math.cos(a)*.7,k),L(ty-22,340+90*math.sin(a)*.7,k)-120*math.sin(k*pi)
    dosa(dx,dy,k*9,1-.2*k)
    for i in range(3): g.ln([(dx-60+i*60,dy+60),(dx-60+i*60,dy+140)],(1,1,1,.8),8,False)
  else:
    b=a; dosa(540+210*math.cos(b),340+63*math.sin(b),b+pi/2*0,.85)
  # counter in front
  g.rr(-20,1060,1120,200,20,hx('B98C5F'),9); g.rc(0,1100,W,10,hx('9C7348'))
  g.rr(440,1030,360,40,10,hx('444444'),7)
  if up and t>17.6:
    k=back(t,17.6,17.85); c.save(); c.translate(470,640); c.scale(k,k); g.tx('?',0,40,180,YE,ow=24); c.restore()
  if stuck and t<17.6:
    k=back(t,16.95,17.15); c.save(); c.translate(820,560); c.rotate(.08); c.scale(k,k); g.tx('THAPP!',0,0,120,WH,ow=22); c.restore()
  c.restore()
  pop(g,t,18.95,540,600,lambda:card(g,'NAASHTA: PANKHA',True),.03)

# ---------- #1 billi team lead ----------
def catwalk(g,x,y,t,s):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  st=math.sin(t*14)
  g.ln([(-130,-60),(-210,-120),(-200,-220),(-160,-240)],OR,30)
  for i,a in enumerate((-90,-40,60,110)):
    q=(1 if i%2 else -1)*st*26; g.ln([(a,-40),(a+q,60)],OR,32); g.el(a+q,64,26,14,CRM)
  g.el(0,-70,150,72,OR)
  for k in(-60,-10,40): g.ln([(k,-136),(k+8,-108)],hx('C96F1C'),9,False)
  cathead(g,150,-150,'c',t,.5,0)
  c.restore()
GIB='jjjjkkkkk;;;;;llllll999mmmm'
def laptop(g,t,typed,sent,reply):
  g.c.save(); g.c.translate(540,1075); g.c.scale(1.15,1.15); g.c.translate(-540,-1075)
  g.rr(250,540,580,460,24,hx('2A2D36'),9); g.rr(275,565,530,410,10,hx('E8EEF7'),0)
  g.rc(275,565,530,56,hx('3B5BDB')); g.tx('MEETING  •  REC',300,605,34,WH,'l','Poppins',True)
  g.rr(295,640,190,150,12,hx('9AA3B5'),0); g.el(390,695,32,32,hx('5F6778'),0); g.el(390,775,60,34,hx('5F6778'),0); g.tx('BOSS',390,830,34,BK,font='Poppins',bold=True)
  if sent:
    g.rr(500,640,290,96,14,hx('C9E7FF'),0); g.tx('jjjkk;;;lll9m',515,690,40,BK,'l','Poppins',True,maxw=260); g.tx('SENT',715,724,24,GRN,'l','Poppins',True)
  if reply:
    g.rr(500,752,290,118,14,hx('FFE38A'),0); g.tx('BOSS:',515,792,28,BK,'l','Poppins',True); g.tx(reply,515,848,40,RED,'l','Anton',maxw=260)
  g.rr(295,890,490,66,12,WH,4); g.tx(typed+('|' if int(t*3)%2 else ''),310,935,34,BK,'l','Poppins',True,maxw=460)
  g.po([(250,1000),(830,1000),(900,1075),(180,1075)],hx('9097A3'),9)
  for j in range(3):
    for i in range(10): g.rr(250+i*58-j*14+j*0,1010+j*20,44,14,4,hx('5A606B'),0)
  g.c.restore()
def s_cat(g,t):
  c=g.c
  if t<27.95:
    c.save(); room(g,hx('DCE3F2'),hx('D1DAEC'),hx('7C8698'))
    shock=t>24.2
    hl=(-150,170) if not shock else (-120,-170); hr=(150,170) if not shock else (120,-170)
    monkey(g,990,880,.72,t,hl,hr,'o' if shock else 'n',False,(-1,0) if not shock else (-.6,-.2),False)
    g.rr(-20,1075,1120,190,14,hx('A98F6C'),9)
    cx=L(-260,1300,cl((t-21.55)/2.2))
    n=int(cl((cx-260)/560)*len(GIB)) if t<23.92 else 0
    typed=GIB[:n] if t<23.92 else ''
    rep='' if t<26.0 else ('...' if t<26.82 else 'SHAANDAAR IDEA!')
    laptop(g,t,typed,t>23.92,rep)
    if 21.5<t<23.9: catwalk(g,cx,1010,t,.85)
    if 23.92<t<24.6:
      k=back(t,23.92,24.15); c.save(); c.translate(540,470); c.scale(k,k); g.tx('SENT!',0,0,150,YE,ow=26); c.restore()
    if t>26.82:
      k=back(t,26.82,27.05); c.save(); c.translate(540,450); c.rotate(-.04); c.scale(k,k); g.tx('"SHAANDAAR!"',0,0,120,YE,ow=24,maxw=900); c.restore()
    c.restore()
  else:
    room(g,hx('2F3F6B'),hx('34467A'),hx('5A4632'))
    for i in range(26):
      x=(i*97+40)%W; y=((t-27.95)*500+i*131)%1100+300; g.rr(x,y,22,12,3,(YE,RED,GRN,WH)[i%4],0)
    g.rr(430,620,420,520,60,hx('B8202A'),10)
    cat(g,560,1170,'sit',t,0,1.0,1.0)
    g.po([(600,950),(640,950),(625,975)],RED,6); g.po([(612,975),(628,975),(650,1080),(620,1110),(590,1080)],RED,6)
    monkey(g,210,880,.8,t,(160,60),(200,90),'n',False,(1,-.2),False)
    g.rr(345,925,70,62,14,WH,7); g.c.new_path(); g.c.arc(420,955,20,-pi/2,pi/2); g.c.set_source_rgba(*BK); g.c.set_line_width(8); g.c.stroke()
    g.rr(-20,1180,1120,120,14,hx('A98F6C'),9)
    g.rr(500,1110,380,80,10,hx('1C1C1C'),7); g.tx('TEAM LEAD',690,1170,62,YE)
    fl=1-E(t,27.95,28.3); g.rc(0,0,W,H,(1,1,1,fl))

SC=[(0,2.85,lambda g,t:desk(g,t,0,['TEEN KHABREIN','ZAROORI: 0'])),(2.85,12.15,s_dog),(12.15,20.4,s_mon),(20.4,29.42,s_cat),(29.42,99,lambda g,t:desk(g,t,29.42,['AISA EK DOST','HAI?']))]
CAP=[(0,1.15,'AAJ KI 3 KHABREIN'),(1.15,2.85,'ZAROORI: EK BHI NAHI'),
(2.85,3.95,'NUMBER TEEN'),(3.95,6.2,'DOGGY KO PATTA DIKHAYA'),(6.2,8.15,'DOGGY DARWAAZE TAK DAUDE'),(8.15,9.4,'DARWAAZA KHULA'),(9.4,10.6,'KOHRA ANDAR AAYA'),(10.6,12.15,'SAIR KAL PAR TALI'),
(12.15,13.25,'NUMBER DO'),(13.25,16.15,'BANDAR JI KA PEHLA DOSA'),(16.15,17.4,'DOSA UPAR GAYA'),(17.4,18.7,'NEECHE NAHI AAYA'),(18.7,20.4,'NAASHTA: PANKHE NE KIYA'),
(20.4,21.6,'NUMBER EK'),(21.6,23.85,'BILLI KEYBOARD PAR CHALI'),(23.85,25.45,'MESSAGE BOSS KO GAYA'),(25.45,26.8,'BOSS KA JAWAAB...'),(26.8,27.95,'"SHAANDAAR IDEA!"'),(27.95,29.42,'BILLI AB TEAM LEAD'),
(29.42,31.3,'AISA EK DOST HAI?'),(31.3,99,'YE USE BHEJ DO')]

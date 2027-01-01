# Funny reel 2027-01-01: billi ki heater seat (doggy aur bandar ji aaye, dhakka; heater garam, rishte thande), doggy ka gym ka pehla din (treadmill poori speed, deewar se takraaye; membership saal bhar, istemaal 12 second), bandar ji ki patang (tez hawa, patang udti rahi, bandar ji bhi).
from engine import *
LABEL='MASTI'
DATE=''
T=33.5
VOICE=[(f'../voice/funny-2027-01-01/{f}.mp3',t) for f,t in (('h',.05),('a1',3.95),('a2',7.95),('b1',13.2),('b2',19.35),('c1',23.0),('c2',28.3),('d',31.0))]
SRC=[]
GRN=hx('19A65A'); WOOD=hx('A0703F'); SKY=hx('8FD6F2')
SFX=[(5.45,'thud',130),(6.6,'ding',86),(8.0,'slide',250,450,.5),(9.0,'slide',1100,300,.3),(9.3,'thud',110),
(9.92,'thud',150),(9.95,'slide',400,1300,.45),(10.55,'thud',80),(10.83,'ding',84),(11.77,'ding',70),
(15.9,'slide',400,800,.3),(16.2,'thud',140),(16.95,'ding',88),(17.59,'slide',250,1500,.8),(18.4,'slide',1000,300,.4),(18.85,'thud',70),(18.9,'thud',110),(19.35,'ding',84),(21.63,'ding',70),
(26.18,'slide',200,500,1.0),(27.26,'slide',400,1400,.9),(28.3,'win'),(29.63,'ding',90)]
TICKER='HEATER KE AAGE AB TOKEN SYSTEM   •   TREADMILL NE DOGGY SE MAAFI MAANGI   •   PATANG KI DOR KA BAYAAN: MERI GALTI NAHI   •   '
NUM=[(3.95,13.2,3),(13.2,23.0,2),(23.0,31.0,1)]

def label(g,txt,col=WH,tc=BK,w=760):
  g.rr(-w/2,-72,w,144,26,col,9); g.tx(txt,0,32,84,tc,maxw=w-60)
def card(g,lab,ok):
  g.rr(-420,-70,840,140,26,WH,9); g.tx(lab,-380,26,72,BK,'l',maxw=620); g.el(330,0,52,52,GRN if ok else RED,7)
  g.tx('✓' if ok else '✗',330,30,80,WH,font='DejaVu Sans',bold=True)
def boom(g,t,a,x,y,txt,sz=110,r=-.08):
  k=back(t,a,a+.2); c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(max(k,.01),max(k,.01)); g.tx(txt,0,0,sz,YE,ow=22); c.restore()
def catsit(g,x,y,s,t,mood,lx,ly):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  q=math.sin(t*5)*30
  g.ln([(-90,-40),(-210,-20),(-200+q,-150),(-150+q,-190)],OR,34)
  g.el(-30,-95,125,105,OR); g.el(-70,-22,60,26,OR); g.el(20,-22,46,24,CRM); g.el(70,-22,46,24,OR)
  cathead(g,52,-235,mood,t,lx,ly); c.restore()
def stars(g,t,x,y,rx=110,ry=28):
  for i in range(4): a=t*5+i*pi/2; g.tx('★',x+rx*math.cos(a),y+ry*math.sin(a),50,YE,font='DejaVu Sans',ow=9)
def dogsit(g,x,y,t,lx=0,ly=0,tilt=0,s=.78):
  g.el(x,y+265*s/.78,110*s/.78,80*s/.78,DOG); g.el(x,y+280*s/.78,60*s/.78,50*s/.78,CRM,0)
  wag=math.sin(t*20); g.ln([(x+100,y+300),(x+150+20*wag,y+220-20*abs(wag))],DOG,24)
  doghead(g,x-30,y,s,t,False,lx,ly,tilt)

# ---------- #3 billi ki heater seat ----------
def heater(g,t,x=540):
  g.el(x,1150,170,18,(0,0,0,.2),0)
  g.rr(x-140,700,280,450,30,hx('5A5F6B'),9); g.rr(x-110,735,220,230,14,hx('2B2E35'),6)
  for i in range(4):
    gl=.75+.25*math.sin(t*6+i)
    g.rr(x-95,752+i*54,190,26,13,(1,.45*gl+.15,.1,1),5)
  for k in(-60,0,60):
    c=g.c; c.new_path()
    for j in range(16): c.line_to(x+k+10*math.sin(j*.7-t*7),690-j*12)
    c.set_source_rgba(1,.6,.3,.55); c.set_line_width(7); c.stroke()
  g.el(x,1060,26,26,RED,6); g.tx('HEAT',x,1110,34,WH)
def snowwin(g,t,x,y,w,h):
  g.rr(x,y,w,h,12,hx('BFD9EE'),9)
  rnd=random.Random(5); c=g.c; c.save(); c.rectangle(x,y,w,h); c.clip()
  for i in range(14):
    fx=x+(rnd.uniform(0,w)+t*40)%w; fy=y+(rnd.uniform(0,h)+t*90)%h; g.el(fx,fy,7,7,WH,0)
  c.restore(); g.ln([(x+w/2,y),(x+w/2,y+h)],BK,8,False); g.ln([(x,y+h/2),(x+w,y+h/2)],BK,8,False)
def s_cat(g,t):
  c=g.c; room(g,hx('F3D9C4'),hx('EBCDB4'),hx('A86B47'))
  snowwin(g,t,50,640,250,260)
  heater(g,t)
  push=E(t,9.92,10.25)
  # dog from the left
  if t>7.95:
    dx=L(-250,310,out(t,7.95,8.7))+push*90
    dogsit(g,dx,930,t,.9 if t<10.3 else 0,0,0 if t<10.3 else .05*math.sin(t*2))
  # monkey drops from above on the right
  if t>8.98:
    k=cl((t-8.98)/.32); my=L(-300,1060,k*k); mx=L(800,690,push)
    mood='o' if 9.9<t<10.4 else ('g' if t>10.4 else 'n')
    monkey(g,mx,my,.7,t,(-150,170),(150,170),mood,False,(-.9,0) if t<10.4 else (0,0))
  # cat
  if t<5.0:
    pass
  elif t<5.45:
    k=E(t,5.0,5.45); cat(g,L(-150,560,k),L(1150,1130,k)-300*math.sin(k*pi),'fly',t,L(-.6,0,k),.8,.8)
  elif t<9.92:
    sq=E(t,8.4,8.7)*.08+E(t,9.3,9.6)*.1
    c.save(); c.translate(540,1240); c.scale(1-sq,1+sq*.6); c.translate(-540,-1240)
    catsit(g,540,1240,.8,t,'c' if t<8.0 else 's',.6,0); c.restore()
  elif t<10.55:
    k=(t-9.92)/.63; cat(g,L(560,180,k),L(1060,1180,k)-620*math.sin(k*pi),'fly',t,-k*5,.8,.8)
  else:
    j=6*math.sin(t*45)
    catsit(g,160+j,1240,.8,t,'n',.5,.3)
    g.po([(200,1090),(215,1090),(207,1140)],(.85,.95,1,1),4)
    if int(t*6)%2: g.tx('BRRR',200,930,64,WH,ow=12)
    rnd=random.Random(9)
    for i in range(12):
      fx=60+(rnd.uniform(0,300)+(t-10.5)*60)%320; fy=900+(rnd.uniform(0,340)+(t-10.5)*150)%340; g.el(fx,fy,8,8,WH,3)
  # reserved board
  if 6.6<t<9.92: pop(g,t,6.6,790,1170,lambda:(g.rr(-90,-40,180,80,10,YE,6),g.tx('RESERVED',0,14,40,BK)),.08)
  elif t>=9.92:
    k=cl((t-9.92)/.8); x,y=L(790,1010,k),L(1170,1215,k)-300*math.sin(k*pi)
    if t<12.5: c.save(); c.translate(x,y); c.rotate(k*7); g.rr(-90,-40,180,80,10,YE,6); g.tx('RESERVED',0,14,40,BK); c.restore()
    else: c.save(); c.translate(1010,1215); c.rotate(.3); g.rr(-90,-40,180,80,10,YE,6); g.tx('RESERVED',0,14,40,BK); c.restore()
  if 5.5<t<7.95: pop(g,t,5.5,540,400,lambda:label(g,'SABSE ACCHI SEAT',YE,BK,680),-.03)
  if 9.92<t<10.5: boom(g,t,9.92,560,520,'DHAKKA!',150,-.06)
  if t>10.83: pop(g,t,10.83,540,380,lambda:card(g,'HEATER: GARAM',True),-.02)
  if t>11.77: pop(g,t,11.77,540,545,lambda:card(g,'RISHTE: THANDE',False),.02)

# ---------- #2 doggy ka gym ----------
def dogrun(g,x,y,t,spd,look=(.9,0),band=True):
  wheel=spd>40
  for hx_ in(-70,70):
    if wheel:
      for r in(60,44): g.el(x+hx_,y+60,r,r*.9,(0,0,0,0),6)
      for j in range(3):
        a=t*30+j*2.1; g.ln([(x+hx_,y+60),(x+hx_+55*math.cos(a),y+60+50*math.sin(a))],DOG,22,False)
    else:
      for ph in(0,pi):
        a=.55*math.sin(t*(6+spd*.3)+ph+(hx_>0)*1.5); fx,fy=x+hx_+90*math.sin(a),y+30+88*math.cos(a)
        g.ln([(x+hx_,y+30),(fx,fy)],DOG,28); g.el(fx,fy,22,12,CRM)
  wag=math.sin(t*18); g.ln([(x-120,y-10),(x-180,y-60+25*wag)],DOG,24)
  g.el(x,y,130,70,DOG); g.el(x+15,y+20,70,36,CRM,0)
  hy=y-95+(8*math.sin(t*25) if wheel else 4*math.sin(t*8))
  doghead(g,x+125,hy,.55,t,False,look[0],look[1],.1 if wheel else 0)
  if band:
    c=g.c; c.save(); c.translate(x+125,hy); c.scale(.55,.55); g.ln([(-135,-105),(135,-105)],RED,26); g.ln([(-135,-105),(-190,-60+15*wag)],RED,18); c.restore()
  if wheel:
    for i in range(3): g.ln([(x-210-i*20,y-40+i*40),(x-330-i*20,y-40+i*40)],WH,10,False)
def gymroom(g):
  g.rc(0,0,W,H,hx('C9D3DD'))
  for i in range(0,W,180): g.rc(i,0,8,1240,hx('B8C3CE'))
  g.rc(0,1240,W,700,hx('5C6670')); g.rc(0,1225,W,22,OL)
  g.rr(330,650,220,110,14,WH,8); g.tx('NO PAIN',440,700,44,RED); g.tx('NO GAIN',440,745,44,BK)
def speed(t):
  if t<16.95: return 0
  if t<17.59: return 3
  return int(L(3,99,E(t,17.59,18.2)))
def treadmill(g,t):
  sp=speed(t)
  g.ln([(870,1150),(900,820)],hx('3A3F47'),24); g.ln([(900,840),(640,870)],hx('3A3F47'),18)
  g.rr(790,740,230,120,16,hx('2B2E35'),8); g.rr(810,758,190,84,10,hx('113322'),0)
  col=RED if sp>60 and int(t*8)%2 else hx('7CFF9E')
  g.tx(f'SPEED {sp}',905,815,44,col,maxw=170)
  g.rr(290,1150,620,80,30,hx('3A3F47'),9)
  c=g.c; c.save(); g.rr(310,1138,580,30,14,hx('1D2026'),5); c.rectangle(310,1138,580,30); c.clip()
  off=(t*sp*12)%60
  for i in range(12): g.rc(890-i*60+off-60,1142,14,22,hx('555A63'))
  c.restore()
  for a in(330,870): g.el(a,1153,22,22,hx('9AA0A8'),6)
def s_dog(g,t):
  c=g.c; gymroom(g); treadmill(g,t)
  sp=speed(t)
  if t<15.9:
    x=L(-250,170,out(t,13.95,15.2)) if t>13.95 else -250
    dogrun(g,x,1030+(0 if t<15.2 else 0),t,0 if t<15.2 else -5,(.9,0))
  elif t<16.2:
    k=E(t,15.9,16.2); dogrun(g,L(170,590,k),1030-200*math.sin(k*pi),t,0,(.9,0))
  elif t<18.4:
    x=590 if t<17.59 else L(590,330,E(t,17.6,18.4)); dogrun(g,x,1030,t,sp,(.9,0) if sp<40 else (-.2,-.6))
  elif t<18.85:
    k=(t-18.4)/.45; x=L(330,110,k); y=L(1030,780,k)-160*math.sin(k*pi)
    c.save(); c.translate(x,y); c.rotate(-k*3); c.translate(-x,-y); dogrun(g,x,y,t,99,(0,0)); c.restore()
  elif t<19.5:
    k=E(t,19.0,19.5); y=L(760,1050,k)
    c.save(); c.translate(115,y); c.scale(.55,1.15); doghead(g,0,0,.75,t,False,0,0,0); c.restore()
    if t<19.0: boom(g,t,18.85,360,620,'DHADAAM!',120,-.05)
  else:
    dogsit(g,180,930,t,0,-.3,.22*math.sin(t*2),.7); stars(g,t,160,780)
    c.save(); c.translate(150,930); c.scale(.7,.7); g.ln([(-135,-105),(135,-105)],RED,26); c.restore()
  if 14.2<t<16.2: pop(g,t,14.2,540,400,lambda:label(g,'NAYA SAAL, NAYA MAIN',YE,BK,760),-.03)
  if t>19.35: pop(g,t,19.35,540,380,lambda:card(g,'MEMBERSHIP: 365 DIN',True),-.02)
  if t>21.63: pop(g,t,21.63,540,545,lambda:card(g,'ISTEMAAL: 12 SECOND',False),.02)

# ---------- #1 bandar ji ki patang ----------
def kite(g,x,y,r,t):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r)
  g.po([(0,-110),(80,0),(0,130),(-80,0)],hx('F0453A'),8)
  g.po([(0,-110),(80,0),(0,0)],YE,0); g.po([(0,130),(-80,0),(0,0)],YE,0)
  g.po([(0,-110),(80,0),(0,130),(-80,0)],None,8); g.ln([(0,-110),(0,130)],BK,5,False); g.ln([(-80,0),(80,0)],BK,5,False)
  c.new_path(); c.move_to(0,130)
  for j in range(12): c.line_to(18*math.sin(j*.8+t*6),130+j*16)
  c.set_source_rgba(*BK); c.set_line_width(4); c.stroke()
  for j in(3,7,11): g.po([(18*math.sin(j*.8+t*6)-14,130+j*16),(18*math.sin(j*.8+t*6)+14,130+j*16-8),(18*math.sin(j*.8+t*6)+14,130+j*16+8)],hx('3FA7D6'),3)
  c.restore()
def string(g,a,b,sag=60):
  c=g.c; c.new_path(); c.move_to(*a); c.curve_to(a[0]+(b[0]-a[0])*.3,a[1]+(b[1]-a[1])*.3+sag,a[0]+(b[0]-a[0])*.7,a[1]+(b[1]-a[1])*.7+sag*.5,*b)
  c.set_source_rgba(1,1,1,1); c.set_line_width(4); c.stroke()
def cloud(g,x,y,s):
  for d,r in((-70,45),(0,70),(75,50)): g.el(x+d*s,y,r*1.4*s,r*s,(1,1,1,.92),0)
def wind(g,t,a,b):
  if not a<t<b: return
  rnd=random.Random(2)
  for i in range(9):
    y=rnd.uniform(350,1300); x=(rnd.uniform(0,W)+(t-a)*1800)%(W+400)-200
    g.ln([(x,y),(x+220,y)],(1,1,1,.85),9,False); g.ln([(x+60,y+22),(x+200,y+22)],(1,1,1,.6),6,False)
def s_mon(g,t):
  c=g.c
  drop=E(t,28.3,29.0)*1100
  if t<28.3:
    outdoor(g); wall(g)
    lift=E(t,27.26,28.2); lean=.12*E(t,26.2,26.6)*(1-lift)
    mx=540+lift*250; my=830-lift*650+(6*math.sin(t*40) if 26.2<t<27.26 else 0)
    kx=800+30*math.sin(t*1.7)+E(t,26.2,26.8)*120+lift*300; ky=470-E(t,26.2,26.8)*80-lift*700
    c.save(); c.translate(mx,my+180); c.rotate(lean); c.translate(-mx,-my-180)
    hr=(170,-60) if t<26.2 else (200,-160)
    monkey(g,mx,my,.8,t,(-150,170) if t<26.2 else (120,-140),hr,'o' if t>26.2 else 'g',False,(.6,-.6))
    c.restore()
    hand=(mx+hr[0]*.8,my+hr[1]*.8); string(g,hand,(kx-0,ky+110),40)
    kite(g,kx,ky,.25+.1*math.sin(t*2),t)
    wind(g,t,26.18,28.3)
    catsit(g,190,1040,.6,t,'c' if t<27.3 else 's',.6,-.9 if t>27.3 else 0)
    doghead(g,900,920,.55,t,False,-.6 if t<27.3 else .2,-.9 if t>27.3 else 0)
    if 26.3<t<27.3 and int(t*6)%2: g.tx('WHOOSH',540,400,110,WH,ow=16)
  else:
    g.rc(0,0,W,H,SKY)
    rise=(t-28.3)*260
    for i,(x0,y0,s) in enumerate(((180,300,.9),(820,700,1.1),(300,1100,.8),(900,1400,1),(150,1700,.9))):
      y=(y0+rise)%1700-150; cloud(g,x0,y,s)
    # roof sinking away
    if drop<1100:
      c.save(); c.translate(0,drop); wall(g); catsit(g,190,1040,.6,t,'s',.6,-.9); doghead(g,900,920,.55,t,False,.2,-.9); c.restore()
    for i in range(3):
      bx=(t-29.0)*300-100+i*90; by=560+i*40+10*math.sin(t*8+i)
      if 29.0<t: g.ln([(bx-24,by-12),(bx,by),(bx+24,by-12)],BK,6,False)
    sw=.12*math.sin(t*2.4); kx,ky=540+40*math.sin(t*1.3),700
    c.save(); c.translate(kx,ky); c.rotate(sw); c.translate(-kx,-ky)
    kite(g,kx,ky,.05*math.sin(t*3),t)
    string(g,(kx,ky+110),(kx,ky+190),0)
    monkey(g,kx,ky+400,.8,t,(-30,-260),(30,-260),'g',False,(0,-.3))
    c.restore()
    if t>28.35: pop(g,t,28.35,540,380,lambda:card(g,'PATANG: UD RAHI',True),-.02)
    if t>29.63: pop(g,t,29.63,540,545,lambda:card(g,'BANDAR JI: BHI',True),.02)
  if 23.9<t<26.1: pop(g,t,23.9,540,380,lambda:label(g,'CHHAT PAR PATANGBAAZI',WH,BK,760),-.03)

SC=[(0,3.95,lambda g,t:desk(g,t,0,['AAJ KI 3 GHATNAAYEIN','PEHLA DIN, PEHLI GADBAD'])),(3.95,13.2,s_cat),(13.2,23.0,s_dog),(23.0,31.0,s_mon),(31.0,99,lambda g,t:desk(g,t,31.0,['AISA EK DOST','HAI?']))]
CAP=[(0,1.39,'AAJ KI 3 GHATNAAYEIN'),(1.39,3.95,'NAYA SAAL, PEHLI GADBAD'),
(3.95,4.81,'NUMBER TEEN'),(4.81,7.95,'BILLI NE HEATER SEAT PAKDI'),(7.95,9.92,'PHIR AAYE DOGGY, BANDAR JI'),(9.92,10.83,'AUR... DHAKKA!'),(10.83,11.77,'HEATER GARAM'),(11.77,13.2,'RISHTE THANDE'),
(13.2,13.95,'NUMBER DO'),(13.95,16.2,'DOGGY NE GYM JOIN KIYA'),(16.2,17.59,'PEHLA DIN, TREADMILL'),(17.59,19.35,'POORI SPEED!'),(19.35,21.63,'MEMBERSHIP: POORA SAAL'),(21.63,23.0,'ISTEMAAL: 12 SECOND'),
(23.0,23.9,'NUMBER EK'),(23.9,26.18,'BANDAR JI KI PATANG'),(26.18,28.3,'TABHI AAYI TEZ HAWA'),(28.3,29.63,'PATANG UDTI RAHI...'),(29.63,31.0,'...BANDAR JI BHI'),
(31.0,31.8,'AISA EK DOST HAI?'),(31.8,99,'YE USE BHEJ DO')]

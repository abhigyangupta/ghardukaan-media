# Funny reel 2027-01-02: billi aur khisakti dhoop (dhoop deewar par chadhi, billi bhi, soti hui), doggy aur geela pochha (ghanti bajii, fisal kar baalti sir par; parcel surakshit, pochha dobara), bandar ji ki phoonk (chai thandi karne ko phoonk maari, toofan aaya; chai thandi hai, kahan hai pata nahi).
from engine import *
LABEL='MASTI'
DATE=''
T=33.7
VOICE=[(f'../voice/funny-2027-01-02/{f}.mp3',t) for f,t in (('h',.05),('a1',4.14),('a2',9.75),('b1',12.8),('b2',19.42),('c1',22.31),('c2',26.92),('d',29.65))]
SRC=[]
GRN=hx('19A65A'); SUN=(1,.86,.35,.5); CH=hx('9A5B2A')
SFX=[(7.46,'slide',300,450,.8),(8.66,'slide',300,650,.5),(9.3,'ding',84),(10.3,'slide',200,900,1.2),(11.6,'thud',150),(12.18,'ding',88),
(13.95,'ding',88),(14.2,'ding',84),(15.07,'slide',300,500,.4),(17.16,'slide',600,1300,.9),(18.2,'slide',1200,300,.6),(18.9,'thud',90),(19.25,'thud',170),(19.42,'ding',86),(21.02,'ding',70),
(23.4,'ding',76),(25.72,'slide',300,700,.55),(26.3,'thud',70),(26.3,'slide',1400,200,.6),(26.5,'slide',500,1500,.4),(26.92,'ding',86),(28.39,'ding',70),(28.85,'ding',96)]
TICKER='DHOOP KA PEECHHA JAARI   •   POCHHA TEAM NE KAAM DOBARA SHURU KIYA   •   CHAI KI TALAASH MEIN KHOJI DAL ROWANA   •   BAALTI NE BAYAAN DENE SE MANA KIYA   •   '
NUM=[(4.14,12.8,3),(12.8,22.31,2),(22.31,29.65,1)]

def label(g,txt,col=WH,tc=BK,w=760):
  g.rr(-w/2,-72,w,144,26,col,9); g.tx(txt,0,32,84,tc,maxw=w-60)
def card(g,lab,ok):
  g.rr(-420,-70,840,140,26,WH,9); g.tx(lab,-380,26,72,BK,'l',maxw=620); g.el(330,0,52,52,GRN if ok else RED,7)
  g.tx('✓' if ok else '✗',330,30,80,WH,font='DejaVu Sans',bold=True)
def boom(g,t,a,x,y,txt,sz=110,r=-.08):
  k=back(t,a,a+.2); c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(max(k,.01),max(k,.01)); g.tx(txt,0,0,sz,YE,ow=22); c.restore()
def stars(g,t,x,y,rx=110,ry=28):
  for i in range(4): a=t*5+i*pi/2; g.tx('★',x+rx*math.cos(a),y+ry*math.sin(a),50,YE,font='DejaVu Sans',ow=9)
def catsit(g,x,y,s,t,mood,lx,ly):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  q=math.sin(t*5)*30
  g.ln([(-90,-40),(-210,-20),(-200+q,-150),(-150+q,-190)],OR,34)
  g.el(-30,-95,125,105,OR); g.el(-70,-22,60,26,OR); g.el(20,-22,46,24,CRM); g.el(70,-22,46,24,OR)
  cathead(g,52,-235,mood,t,lx,ly); c.restore()
def dogsit(g,x,y,t,lx=0,ly=0,tilt=0,s=.78):
  g.el(x,y+265*s/.78,110*s/.78,80*s/.78,DOG); g.el(x,y+280*s/.78,60*s/.78,50*s/.78,CRM,0)
  wag=math.sin(t*20); g.ln([(x+100,y+300),(x+150+20*wag,y+220-20*abs(wag))],DOG,24)
  doghead(g,x-30,y,s,t,False,lx,ly,tilt)
def zzz(g,t,x,y,s=1):
  for i in range(3):
    p=((t*.8+i/3)%1); g.tx('Z',x+p*60*s+i*10,y-p*160*s,(40+30*p)*s,WH,ow=10)

# ---------- #3 billi aur khisakti dhoop ----------
def sleepcat(g,x,y,s,t,rot=0):
  c=g.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); b=1+.04*math.sin(t*3)
  g.ln([(110,-30),(200,-20),(210,-90),(150,-80)],OR,30)
  g.el(10,-62,150,70*b,OR); g.el(20,-45,90,30,CRM,0)
  g.el(-100,-12,46,20,CRM); g.el(-30,-10,46,20,CRM)
  c.save(); c.translate(-140,-105); c.scale(.72,.72); cathead(g,0,0,'c',t); c.restore(); c.restore()
def wclock(g,t,x,y,fast):
  g.el(x,y,80,80,WH,9); a=t*.2+fast*40; b=t*.02+fast*3.3
  g.ln([(x,y),(x+55*math.sin(a),y-55*math.cos(a))],BK,7,False); g.ln([(x,y),(x+36*math.sin(b),y-36*math.cos(b))],BK,10,False); g.el(x,y,8,8,BK,0)
def s_cat(g,t):
  c=g.c; room(g,hx('F3E3C4'),hx('EBD7B2'),hx('A86B47'))
  ev=E(t,9.75,11.6)
  # window with sky going from day to evening
  sky=tuple(L(a,b,ev) for a,b in zip(hx('8FD6F2'),hx('F59A5C')))
  g.rr(80,430,300,330,14,sky,10); g.el(230+60*ev,520+150*ev,40,40,hx('FFE36B') if ev<.5 else hx('FF7A3C'),0)
  g.ln([(230,430),(230,760)],BK,8,False); g.ln([(80,595),(380,595)],BK,8,False)
  wclock(g,t,560,520,E(t,9.75,11.6))
  # sun patch
  px=L(320,730,E(t,7.46,8.3)); fa=1-E(t,9.75,10.2)
  if fa>0:
    c.save(); g.c.push_group()
    g.po([(px-140,1255),(px+90,1255),(px+160,1360),(px-70,1360)],SUN,0)
    g.po([(230,760),(380,760),(px+90,1255),(px-140,1255)],(1,.9,.5,.16),0)
    g.c.pop_group_to_source(); g.c.paint_with_alpha(fa); c.restore()
  wy=L(1120,600,E(t,9.9,11.6))
  if t>9.9:
    g.po([(620,wy-170),(820,wy-200),(840,wy+150),(640,wy+180)],SUN,0)
  # cat
  if t<8.66: cx,cy,rot=320,1300,0
  elif t<10.3:
    k=E(t,8.66,9.3); cx,cy,rot=L(320,730,k),1300,0
    if t<9.3:
      for i in range(3): g.ln([(cx-180-i*30,1230+i*25),(cx-320-i*30,1230+i*25)],WH,9,False)
  else:
    k=E(t,10.3,10.9); cx=L(730,760,k); cy=L(1300,wy+170,k); rot=L(0,pi/2,k)
  sleepcat(g,cx,cy,.75+.15*E(t,10.3,10.9),t,rot)
  zx,zy=(cx-100,cy-170) if rot<.8 else (cx+60,cy-260)
  zzz(g,t,zx,zy,1.4 if t>12.18 else 1)
  if 5.4<t<7.4: pop(g,t,5.4,540,330,lambda:label(g,'DHOOP SEKNA: JAARI',YE,BK,700),-.03)
  if t>12.18: boom(g,t,12.18,540,330,'ABHI BHI SO RAHI',96,-.04)

# ---------- #2 doggy aur geela pochha ----------
def dogrun(g,x,y,t,spd,look=(.9,0)):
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
  if wheel:
    for i in range(3): g.ln([(x-210-i*20,y-40+i*40),(x-330-i*20,y-40+i*40)],WH,10,False)
  return (x+125,hy)
def bucket(g,x,y,r=0,inv=False):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r+(pi if inv else 0))
  g.po([(-70,-60),(70,-60),(56,60),(-56,60)],hx('3FA7D6'),8); g.ln([(-70,-60),(70,-60)],BK,10,False)
  g.rc(-60,-48,120,10,(1,1,1,.4)); c.restore()
def parcel(g):
  g.rr(-80,-60,160,120,8,hx('C8935A'),8); g.rc(-14,-60,28,120,hx('E8C98F')); g.tx('PARCEL',0,10,34,BK)
def s_dog(g,t):
  c=g.c; room(g,hx('CFE3D8'),hx('C2D9CC'),hx('8C7A68'))
  # wet floor shine
  for i,(a,b) in enumerate(((150,1275),(420,1320),(700,1270),(950,1330),(300,1345))):
    g.el(a+6*math.sin(t*3+i),b,90,10,(1,1,1,.35+.15*math.sin(t*4+i)),0)
  # door
  g.rr(520,560,240,680,10,hx('A0703F'),9); g.rr(550,600,180,260,8,hx('B88352'),5); g.rr(550,900,180,300,8,hx('B88352'),5); g.el(730,920,14,14,YE,5)
  g.rr(790,690,44,60,8,WH,6); g.el(812,720,10,10,RED,0)
  g.rr(90,620,330,130,14,YE,8); g.tx('SAAVDHAAN!',255,675,50,BK); g.tx('GEELA FARSH',255,730,50,RED)
  g.ln([(1000,1240),(1050,900)],hx('7A5A1E'),14)
  if 13.95<t<15.0 and int(t*8)%2==0: boom(g,t,13.95,640,500,'TRING TRING!',100,-.05)
  if t>19.42: pop(g,t,19.42,640,1190,lambda:parcel(g))
  sh=math.exp(-cl(t-18.9,0,9)*9)*(t>18.9); c.save(); c.translate(math.sin(t*90)*16*sh,0)
  # bucket + dog
  if t<18.9: bucket(g,940,1180)
  if t<15.07:
    dogsit(g,160,930,t,.9 if t>13.95 else 0,0 if t>13.95 else .6)
    if t<13.95: zzz(g,t,220,830)
  elif t<17.0:
    dogrun(g,L(170,480,E(t,15.07,17.0)),1120,t,25)
  elif t<18.2:
    x=L(480,560,(t-17)/1.2); c.save(); c.translate(x,1120); c.rotate(.07*math.sin(t*22)); c.translate(-x,-1120); dogrun(g,x,1120,t,99,(-.3,-.7)); c.restore()
  elif t<18.9:
    k=cl((t-18.2)/.7); x=L(560,800,k**1.3); c.save(); c.translate(x,1120); c.rotate(-.35*k); c.translate(-x,-1120); dogrun(g,x,1120,t,99,(0,-.8)); c.restore()
  else:
    hp=dogrun(g,800,1120,t,-5,(0,0))
    k=cl((t-18.9)/.35)
    if k<1: bucket(g,L(940,hp[0],k),L(1180,hp[1]-40,k)-220*math.sin(k*pi),k*pi*1.5,False)
    else:
      bucket(g,hp[0],hp[1]-40,.08*math.sin(t*3),True)
      for i in range(3):
        p=((t*1.3+i/3)%1); g.el(hp[0]-60+i*60,hp[1]+30+p*120,8,12,hx('9FD8F5'),3)
      stars(g,t,hp[0],hp[1]-160)
  c.restore()
  if t>18.9 and t<19.3: boom(g,t,18.9,620,520,'DHAPP!',150,-.06)
  if t>19.42: pop(g,t,19.42,540,380,lambda:card(g,'PARCEL: SURAKSHIT',True),-.02)
  if t>21.02: pop(g,t,21.02,540,545,lambda:card(g,'POCHHA: DOBARA',False),.02)

# ---------- #1 bandar ji ki phoonk ----------
def cup(g,x,y,r,full):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r)
  g.ln([(38,-20),(62,-10),(62,20),(36,26)],WH,12)
  g.po([(-42,-45),(42,-45),(32,45),(-32,45)],WH,8)
  if full: g.el(0,-45,40,10,CH,4)
  else: g.el(0,-45,40,10,hx('F2F2F2'),4)
  c.restore()
def wind(g,t,a,b):
  if not a<t<b: return
  rnd=random.Random(2)
  for i in range(10):
    y=rnd.uniform(650,1300); x=(rnd.uniform(0,W)+(t-a)*2000)%(W+400)-200
    g.ln([(x,y),(x+240,y)],(1,1,1,.9),10,False); g.ln([(x+60,y+24),(x+210,y+24)],(1,1,1,.6),6,False)
def s_mon(g,t):
  c=g.c
  sh=math.exp(-cl(t-26.3,0,9)*4)*(t>26.3)*(t<27.4)
  c.save(); c.translate(math.sin(t*70)*18*sh,math.cos(t*60)*10*sh)
  room(g,hx('E6DDF3'),hx('DCD1EE'),hx('8A6F5A'))
  # picture frame that tilts in the gust
  fr=.0 if t<26.3 else .35*E(t,26.3,26.7)
  c.save(); c.translate(540,500); c.rotate(fr); g.rr(-110,-80,220,160,8,hx('A0703F'),8); g.rr(-85,-58,170,116,4,hx('8FD6F2'),4); g.el(-20,20,60,28,hx('5FB04A'),0); c.restore()
  # sofa
  g.rr(190,830,700,260,50,hx('C94B4B'),9); g.rr(150,1000,780,240,40,hx('D95C5C'),9)
  # dog on the left, cat by the table on the right
  blow=E(t,26.3,26.5)*(t<27.3)
  g.rr(740,1040,200,26,6,hx('A0703F'),7); g.rr(755,1066,22,174,4,hx('8E6A3A'),6); g.rr(903,1066,22,174,4,hx('8E6A3A'),6)
  dogsit(g,175,890,t,.9 if t>26.3 else .5,0 if t>26.3 else .3,0,.62)
  if t>26.3 and t<27.3:
    for q in range(2): g.ln([(175+q*60-60,960),(175+q*60+60,970)],WH,8,False)
  if t<26.3: catsit(g,870,1240,.5,t,'c',0,0)
  elif t>27.4:
    catsit(g,870,1240,.5,t,'d',0,0); stars(g,t,895,1020,70,18)
  else:
    # cat holds the table leg and flaps like a flag
    fl=E(t,26.3,26.45); fall=E(t,27.4,27.9)
    c.save(); c.translate(766,1170+fall*40); c.rotate(L(0,.05*math.sin(t*30),fl)+fall*1.2); cat(g,110,0,'fly',t,0,-.62,.55+.05*math.sin(t*40)*(1-fall)); c.restore()
  # monkey
  inh=E(t,25.72,26.3)*(1-E(t,26.3,26.45)); mood='o' if 26.3<t<27.2 else ('g' if t<25.72 else 'n')
  tip=E(t,28.39,28.8)
  hr=(150,60)
  c.save(); c.translate(540,960); c.scale(1+.08*inh,1+.08*inh); c.translate(-540,-960)
  monkey(g,540,860,.9,t,(-150,170),hr,mood,False,(.6,-.2) if t<28.39 else (.7,.5),False)
  if inh>.1:
    for q in(-1,1): g.el(540+q*55,833,32*inh+4,30*inh+4,TAN,5)
  c.restore()
  cx,cy=540+hr[0]*.9,860+hr[1]*.9
  cup(g,cx,cy,L(0,2.6,tip),t<26.35)
  if t<26.3:
    for k in(-16,16):
      c.new_path()
      for j in range(14): c.line_to(cx+k+9*math.sin(j*.7-t*7),cy-60-j*11)
      c.set_source_rgba(1,1,1,.7); c.set_line_width(7); c.stroke()
  if 26.35<t<27.0:
    k=cl((t-26.35)/.6); bx,by=L(cx,1200,k),L(cy-60,250,k)-200*math.sin(k*pi)
    g.el(bx,by,50,32,CH,6)
    for i in range(4): g.el(bx-40-i*26,by+18+i*12,10-i*2,10-i*2,CH,3)
  if t>28.85:
    k=cl((t-28.85)/.4); g.el(cx+20,cy+70+k*150,9,13,CH,3)
  wind(g,t,26.3,27.3)
  c.restore()
  if 26.3<t<27.0: boom(g,t,26.3,560,420,'PHOOOOO!',150,-.05)
  if 23.4<t<25.7: pop(g,t,23.4,540,380,lambda:label(g,'GARAM CHAI',YE,BK,560),-.03)
  if t>26.92: pop(g,t,26.92,540,380,lambda:card(g,'CHAI: THANDI',True),-.02)
  if t>28.39: pop(g,t,28.39,540,545,lambda:card(g,'CHAI: LAAPATA',False),.02)

SC=[(0,4.14,lambda g,t:desk(g,t,0,['AAJ KI 3 GHATNAAYEIN','JHOOTHI, PAR GHAR JAISI'])),(4.14,12.8,s_cat),(12.8,22.31,s_dog),(22.31,29.65,s_mon),(29.65,99,lambda g,t:desk(g,t,29.65,['AISA EK DOST','HAI?']))]
CAP=[(0,1.15,'AAJ KI 3 GHATNAAYEIN'),(1.15,4.14,'JHOOTHI, PAR GHAR JAISI'),
(4.14,5.34,'NUMBER TEEN'),(5.34,7.46,'BILLI DHOOP MEIN SO RAHI'),(7.46,8.66,'DHOOP KHISKI...'),(8.66,9.75,'...BILLI BHI KHISKI'),(9.75,12.18,'SHAAM: DHOOP DEEWAR PAR'),(12.18,12.8,'BILLI BHI!'),
(12.8,13.95,'NUMBER DO'),(13.95,15.07,'GHANTI BAJI!'),(15.07,17.16,'DOGGY DARWAAZE KI TARAF'),(17.16,19.42,'PAR FARSH GEELA THA'),(19.42,21.02,'PARCEL: SURAKSHIT'),(21.02,22.31,'POCHHA: DOBARA'),
(22.31,23.4,'NUMBER EK'),(23.4,25.72,'BANDAR JI KI GARAM CHAI'),(25.72,26.92,'PHOONK MAARI...'),(26.92,28.39,'CHAI AB THANDI HAI'),(28.39,29.65,'KAHAN HAI, PATA NAHI'),
(29.65,31.5,'AISA EK DOST HAI?'),(31.5,99,'YE USE BHEJ DO')]

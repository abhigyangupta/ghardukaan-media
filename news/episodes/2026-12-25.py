# Episode 2026-12-25. Copy this file for a new day and redraw the three scenes.
from engine import *
DATE='25 DEC 2026'
T=31.6
VOICE=[(f'../voice/2026-12-25/{f}.mp3',t) for f,t in (('h',.05),('a1',2.75),('a2',5.0),('b1',12.1),('b2',15.95),('c1',20.65),('c2',25.25),('d',29.0))]
SOURCES=['https://himtimes.com/white-christmas-in-manali-as-snowfall-shuts-172-roads-across-himachalfresh-snowfall-in-atal-tunnel-solang-nala-and-kothi-shimla-remains-snowless-despite-rainlahaul-spiti-worst-hit-with-152-roads-clo/','https://www.newshubonline.com/tourists-throng-himachal-on-christmas-20000-vehicles-enter-shimla-15km-long-traffic-jam-in-manali/','https://kashmirobserver.net/2026/12/25/christmas-snow-blankets-kashmir-halts-road-air-traffic/','https://www.nationpress.com/national/kashmir-snowfall-cancels-srinagar-morning-flights','https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/25/kashmir-sees-white-christmas-as-snowfall-disrupts-flights-and-triggers-avalanche-warning','https://www.tribuneindia.com/news/sports/kishans-82-arshdeeps-early-strikes-power-india-to-series-clinching-win-over-sri-lanka-in-their-2000th-international-match','https://www.thedailyscrumnews.com/india-mark-2000th-international-match-with-series-win-over-sri-lanka-in-cuttack/']
SFX=[(3.2,'slide',300,200,.6),(6.2,'thud',90),(7.4,'ding',84),(7.8,'ding',84),(9.6,'thud',80),(11.0,'ding',72),(13.2,'ding',79),(17.1,'thud',85),(17.9,'slide',600,200,.8),(19.25,'thud',110),(22.0,'thud',120),(24.0,'win'),(25.3,'thud',95),(26.2,'thud',95),(27.45,'win')]
SNOW=hx('F4F8FC')
def santa(g,x,y,s=1):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s); g.po([(-80,0),(80,0),(40,-110),(110,-70)],RED,7); g.el(110,-70,22,22,WH,6); g.rr(-90,-18,180,40,18,WH,6); c.restore()
def car(g,x,y,col,t,k=0):
  c=g.c; c.save(); c.translate(x,y+3*math.sin(t*9+k))
  g.rr(-120,-70,240,80,22,col,7); g.rr(-75,-120,150,60,18,col,7); g.rr(-60,-110,55,42,8,hx('BFE6F5'),5); g.rr(5,-110,55,42,8,hx('BFE6F5'),5)
  for q in(-1,1): g.el(q*70,12,30,30,hx('2A2A2A'),6); g.el(q*70,12,12,12,hx('AAAAAA'),0)
  c.restore()
def snail(g,x,y,t):
  c=g.c; c.save(); c.translate(x,y)
  g.el(10,0,70,22,hx('BFD86A'),6); g.ln([(60,-10),(78,-50)],BK,5,False); g.ln([(50,-10),(58,-52)],BK,5,False); g.el(78,-52,8,8,BK,0); g.el(58,-54,8,8,BK,0)
  g.el(-5,-40,46,46,hx('C98A4B'),7); c.new_path()
  for i in range(40): a=i*.4; r=38-i*.9; c.line_to(-5+r*math.cos(a),-40+r*math.sin(a))
  c.set_source_rgba(*BK); c.set_line_width(5); c.stroke(); c.restore()
def s_jam(g,t):
  c=g.c; g.rc(0,0,W,H,hx('9ED3EE'))
  for xs,h,col in(((-150,250,650),520,hx('5E8F5A')),((300,700,1250),600,hx('4F7E4C'))):
    a,m,b=xs; g.po([(a,1000),(m,1000-h),(b,1000)],col,8)
  for i in range(9): x=60+i*120; g.po([(x,960),(x-40,1040),(x+40,1040)],hx('2F6B3A'),5)
  g.rr(-20,1010,1120,330,0,hx('5A5A64'),8)
  for i in range(8): g.rc(i*160-((t*0)%160),1170,90,14,WH)
  cols=[RED,hx('3E7CC9'),YE,hx('19A65A'),hx('FF8A2B'),WH,hx('8B5CF6')]
  crawl=t*6
  # back lane and front lane, bumper to bumper, barely moving
  for i in range(7): car(g,-120+i*215+crawl,1110,cols[(i+3)%7],t,i)
  for i in range(6): car(g,-40+i*255+crawl*.6,1290,cols[i%7],t,i+4)
  # cat in a car window with santa cap, honking
  cx=-40+2*255+crawl*.6
  cathead(g,cx-20,1150,'s' if int(t*2)%2 else 'c',t,0,-.2); santa(g,cx-20,1080,.7)
  if 3.4<t<5.0 and int(t*4)%2: g.tx('PEE PEE!',cx-20,1000,58,YE,ow=12)
  # monkey on a car roof eating banana, bored
  mx=-120+4*215+crawl
  monkey(g,mx,900,.5,t,(-70,60),(90,-40+12*math.sin(t*4)),'n',False,(.3,.2),True); banana(g,mx+45,880,.35,-.6)
  # the visual joke: a snail overtakes everyone
  sx=-120+E(t,7.0,11.9)*700
  if t>7.0: snail(g,sx,1350,t)
  if t>9.2: g.tx('OVERTAKE!',sx+200,1350,44,YE,ow=12) if sx>0 else 0
  def place(): g.rr(-290,-70,580,140,22,hx('12161C'),10); g.tx('SHIMLA • 24 GHANTE',0,30,66,WH)
  pop(g,t,4.95,540,400,place,0,9.5)
  def num(): g.rr(-330,-130,660,260,26,YE,10); g.tx('20,000+',0,40,160,BK,maxw=600); g.tx('GAADIYAN',0,104,48,BK)
  pop(g,t,6.15,540,640,num,-.03,9.5)
  def jam(): g.rr(-340,-130,680,260,26,YE,10); g.tx('15 KM',0,40,170,BK); g.tx('MANALI MEIN JAAM',0,104,48,BK)
  pop(g,t,9.5,540,520,jam,.03)
def flakes(g,t,n,a,sp=1):
  rnd=random.Random(3)
  for i in range(n):
    x=rnd.random()*W; y=(rnd.random()*1400+t*(90+rnd.random()*110)*sp)%1400-60; r=6+rnd.random()*9
    g.el(x+25*math.sin(t*1.3+i),y,r,r,(1,1,1,a),0)
def s_kash(g,t):
  c=g.c; g.rc(0,0,W,H,hx('8FA9C6'))
  for xs,h in(((-100,280,680),620),((380,760,1180),560)):
    a,m,b=xs; g.po([(a,1060),(m,1060-h),(b,1060)],hx('6F86A3'),8); g.po([(m-130,1060-h+160),(m,1060-h),(m+130,1060-h+160)],SNOW,6)
  g.rc(0,1040,W,360,SNOW); g.ln([(-10,1040),(1100,1040)],BK,6,False)
  # christmas tree with snow and blinking lights
  tx_=830
  for k,(w,y) in enumerate(((230,1020),(185,900),(140,790))): g.po([(tx_-w,y),(tx_+w,y),(tx_,y-170)],hx('1F7A3A'),8); g.po([(tx_-w*.6,y-50),(tx_+w*.6,y-50),(tx_,y-110)],(1,1,1,.85),0)
  g.rc(tx_-25,1020,50,50,BR)
  for i in range(9):
    a=tx_-160+i*40; b=990-(i%3)*120
    if int(t*4+i)%2: g.el(a+(i%3)*25,b,12,12,[RED,YE,hx('6EC6FF')][i%3],4)
  g.po([(tx_,600),(tx_+22,640),(tx_+60,645),(tx_+30,670),(tx_+40,710),(tx_,688),(tx_-40,710),(tx_-30,670),(tx_-60,645),(tx_-22,640)],YE,6)
  # monkey building a snowman, snowman head plops on
  g.el(470,1160,110,95,SNOW,7); g.el(470,1040,80,70,SNOW,7)
  hk=E(t,13.0,13.5); g.el(470,L(700,950,hk),58,52,SNOW,7)
  if t>13.5: g.el(450,940,8,8,BK,0); g.el(490,940,8,8,BK,0); g.po([(470,955),(520,965),(470,970)],OR,4); santa(g,470,905,.5)
  monkey(g,240,1110,.65,t,(-80,80),(150,-60+30*math.sin(t*5)),'g' if t>13.6 else 'n',False,(.5,-.2),False)
  # cat freezes into an ice cube at minus 9
  fz=E(t,17.0,17.8)
  c.save(); c.translate(700,1230+math.sin(t*50)*4*(1-fz))
  g.el(0,-20,90,90,OR); cathead(g,0,-170,'s',t,0,-.4)
  if fz>0: g.rr(-150,-310,300,380,26,(.75,.9,1,.55*fz),8)
  c.restore()
  # thermometer
  g.rr(960,520,60,420,30,WH,7); lvl=L(.6,.1,E(t,16.9,18.2)); g.rr(972,520+400*(1-lvl),36,400*lvl,18,hx('6EC6FF'),0); g.el(990,960,48,48,hx('6EC6FF'),7)
  flakes(g,t,70,.95,1.2)
  def first(): g.rr(-330,-120,660,240,26,WH,10); g.tx('SRINAGAR',0,-20,64,BK); g.tx('SEASON KI PEHLI BARF',0,70,56,RED,maxw=600)
  pop(g,t,13.15,500,420,first,-.02,16.9)
  def num(): g.rr(-300,-130,600,260,26,YE,10); g.tx('-9°C',0,40,180,BK); g.tx('GULMARG',0,104,48,BK)
  pop(g,t,16.95,470,440,num,.03)
  if t>19.2:
    k=back(t,19.2,19.5); c.save(); c.translate(500,760); c.scale(k,k)
    c.save(); c.rotate(-.2); g.el(0,0,170,40,WH,7); g.po([(-30,-10),(40,-10),(-40,-120)],WH,7); g.po([(-30,10),(40,10),(-40,120)],WH,7); c.restore()
    c.rotate(.15); g.rr(-210,-50,420,100,14,(0,0,0,0),0); g.tx('CANCEL',0,30,96,RED,ow=14); c.restore()
def s_cri(g,t):
  c=g.c; g.rc(0,0,W,H,hx('101B45'))
  for x in(110,970):
    g.rc(x-8,330,16,500,hx('56628F')); g.po([(x,360),(x-260,1100),(x+260,1100)],(1,1,.8,.10),0); g.rr(x-85,300,170,90,12,hx('FFF6C8'),8)
  rnd=random.Random(9); cs=[RED,YE,WH,hx('FF8A2B'),hx('3E7CC9'),hx('19A65A')]
  g.rc(0,760,W,260,hx('22306B'))
  for i in range(170):
    x=rnd.random()*W;r=int(rnd.random()*5); g.el(x,790+r*46-9*abs(math.sin(t*8+i))*(1+2*(t>23.9)),17,17,cs[i%6],0)
  g.rc(0,1010,W,900,hx('3FA34D')); g.rr(420,1040,240,330,10,hx('C9B27A'),0)
  def place(): g.rr(-290,-70,580,140,22,hx('12161C'),10); g.tx('CUTTACK • KAL RAAT',0,30,66,WH)
  pop(g,t,21.0,540,440,place,0,23.9)
  # monkey batting: two big swings send the ball into the sky (82 off 54, two sixes)
  sw=0
  for s0 in(25.3,26.2):
    if s0<t<s0+.35: sw=math.sin((t-s0)/.35*pi)
  mx,my=360,1180
  monkey(g,mx,my,.8,t,(-80,140),(140+60*sw,40-80*sw),'g' if t>23.9 else 'n',False,(.6,0),False)
  c.new_path(); c.arc(mx,my-128,92,pi,0); c.close_path(); g.fs(hx('1F6FD6'),8); g.rr(mx-10,my-140,120,22,10,hx('1F6FD6'),6)
  c.save(); c.translate(mx+150+40*sw,my+40-60*sw); c.rotate(.35+1.4*sw); g.rr(-16,-200,32,210,10,hx('F4DDA8'),6); c.restore()
  for s0 in(25.3,26.2):
    if s0+.2<t<s0+1.4: u=(t-s0-.2)/1.2; g.el(mx+150+u*600,my-100-u*900+u*u*200,20,20,RED,5); g.tx('SIX!',mx+150+u*600,my-160-u*900,52,YE,ow=12)
  # dog with the trophy at the end
  if t>27.4:
    k=back(t,27.4,27.75); c.save(); c.translate(800,1200+(1-k)*400)
    g.po([(-70,-210),(70,-210),(40,-90),(-40,-90)],YE,8); g.rr(-20,-90,40,60,6,YE,6); g.rr(-60,-35,120,40,8,BR,6)
    doghead(g,0,90,.6,t,False,-.5,-.3,.1*math.sin(t*6)); c.restore()
  else: doghead(g,860,1220,.6,t,False,-.6,-.2,.1*math.sin(t*7))
  if t>24.0:
    for i in range(50): r=random.Random(i); x=r.random()*W; y=((t-24.0)*(500+r.random()*500)+r.random()*-700); g.rc(x+30*math.sin(t*5+i),y,20,30,cs[i%6]) if 0<y<1360 else 0
  def num(): g.rr(-340,-140,680,280,28,YE,10); g.tx('30 RUN',0,40,170,BK); g.tx('SE JEET • IND vs SL',0,112,44,BK)
  pop(g,t,23.95,540,560,num,.02,25.2)
  def kis(): g.rr(-320,-140,640,280,28,YE,10); g.tx('82',0,50,190,BK); g.tx('ISHAN KISHAN (54 GEND)',0,118,40,BK)
  pop(g,t,25.2,600,560,kis,-.02,27.4)
  def ser(): g.rr(-300,-120,600,240,26,WH,10); g.tx('SERIES 2-0',0,30,120,RED,maxw=560); g.tx('EK MATCH BAAKI',0,94,44,BK)
  pop(g,t,27.4,540,560,ser,.02)
SC=[(0,2.7,lambda g,t:desk(g,t,0,['AAJ KI','3 BADI KHABREIN'])),(2.7,12.05,s_jam),(12.05,20.6,s_kash),(20.6,28.95,s_cri),(28.95,99,lambda g,t:desk(g,t,28.95,['KAL PHIR','MILTE HAIN']))]
CAP=[(0,1.45,'AAJ KI 3 BADI KHABREIN'),(1.45,2.75,'30 SECOND MEIN'),(2.75,5.0,'CHRISTMAS PAR HIMACHAL'),(5.0,6.15,'24 GHANTE MEIN'),(6.15,9.5,'20,000+ GAADIYAN SHIMLA'),(9.5,12.05,'MANALI MEIN 15 KM JAAM'),
(12.05,13.15,'NUMBER DO'),(13.15,15.9,'SRINAGAR MEIN PEHLI BARF'),(15.9,19.15,'GULMARG: MINUS 9°C'),(19.15,20.6,'SUBAH KI FLIGHTS RADD'),
(20.6,21.85,'NUMBER EK'),(21.85,23.95,'CUTTACK MEIN BHARAT JEETA'),(23.95,25.2,'30 RUN SE'),(25.2,27.4,'ISHAN KISHAN: 82 RUN'),(27.4,28.95,'SERIES BHARAT KE NAAM'),(28.95,30.0,'KAL KI KHABRON KE LIYE'),(30.0,99,'FOLLOW KAR LO')]
SRC=[(2.7,12.05,'Source: HimTimes, NewsHub Online'),(12.05,20.6,'Source: MeT Srinagar via Kashmir Observer'),(20.6,28.95,'Source: ANI via The Tribune')]
NUM=[(2.7,12.05,3),(12.05,20.6,2),(20.6,28.95,1)]
TICKER='GULMARG-SONAMARG MEIN 3-4 FEET BARF   •   SHIMLA MEIN 400 EXTRA POLICE TAINAAT   •   SRI LANKA PAR BHARAT KI LAGATAAR 8VIN T20 JEET   •   KASHMIR MEIN 28 DEC TAK BARF-BAARISH KA ANUMAAN   •   '

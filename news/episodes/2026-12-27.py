# Episode 2026-12-27 (two stories). Copy this file for a new day and redraw the scenes.
from engine import *
DATE='27 DEC 2026'
T=33.6
VOICE=[(f'../voice/2026-12-27/{f}.mp3',t) for f,t in (('h',.05),('a1',2.7),('a2',6.3),('a3',10.85),('c1',16.4),('c2',19.75),('c3',24.5),('d',30.45))]
SOURCES=['https://www.etvbharat.com/en/bharat/historic-first-vande-bharat-trains-serve-as-kashmirs-sole-lifeline-amid-heavy-snowfall-enn26122604569','https://www.greaterkashmir.com/jammu-kashmir/special-train-ferries-1100-passengers-from-srinagar-to-katra-amid-bad-weather-12951106','https://indianopinion.org/today-in-india-27-december-2026','https://www.newsbytesapp.com/news/india/northern-railways-launches-special-trains-from-srinagar-to-katra/tldr','https://crictoday.com/news/shafali-verma-first-to-1000-womens-t20i-runs-in-2026-12952893','https://www.aljazeera.com/sports/2026/12/21/india-sri-lanka-cricket-t20-series-schedule-time-teams-livestreaming']
SFX=[(2.75,'thud',80),(3.2,'ding',72),(5.2,'thud',70),(6.35,'slide',150,450,.9),(7.25,'thud',110),(8.7,'ding',84),(10.9,'ding',79),(13.25,'win'),(13.4,'slide',500,150,1.2),
(17.5,'ding',84),(19.8,'ding',79),(20.7,'thud',140),(20.75,'slide',300,1200,.7),(21.4,'ding',88),(22.55,'win'),(24.55,'slide',400,800,1.0),(26.9,'thud',100),(27.0,'ding',91),(28.9,'win')]
SNOW=hx('F4F8FC')
def snowfall(g,t,n=60):
  for i in range(n):
    r=random.Random(i); x=(r.random()*W+30*math.sin(t*1.3+i))%W; y=(r.random()*1200+t*(110+r.random()*90))%1050+300
    g.el(x,y,5+r.random()*6,5+r.random()*6,(1,1,1,.9),0)
def plane(g,x,y,s,snow):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  g.po([(-40,-10),(60,-10),(-10,-130),(-50,-130)],hx('D8DEE6'),7)
  g.po([(-190,-30),(-150,-30),(-170,-120),(-205,-120)],hx('3E7CC9'),7)
  g.rr(-210,-40,420,80,40,WH,8); g.el(195,0,35,38,WH,0)
  for k in range(6): g.el(-130+k*50,-8,13,13,hx('BFE6F5'),4)
  g.el(-60,52,18,18,hx('2A2A2A'),5); g.el(120,52,18,18,hx('2A2A2A'),5)
  if snow>0: c.new_path(); c.move_to(-230,10); c.curve_to(-180,10-140*snow,180,10-160*snow,240,10); c.close_path(); g.fs(SNOW,7)
  c.restore()
def board(g,x,y,t):
  g.rr(x-260,y-170,520,340,22,hx('1C2430'),8); g.tx('SRINAGAR AIRPORT',x,y-110,48,YE,maxw=480)
  for i in range(3):
    yy=y-40+i*75; g.rr(x-230,yy-34,460,62,10,hx('2C3646'),0); g.tx(f'FLIGHT {i+1}',x-205,yy+12,40,WH,'l','Poppins',True)
    if int(t*3+i)%3: g.tx('RADD',x+205-g.c.text_extents('RADD')[4]*0-120,yy+14,44,RED,'l')
def coach(g,X,Y,faces,t,w=380):
  g.rr(X,Y-170,w,190,16,hx('E9EEF7'),8); g.rc(X+4,Y-20,w-8,22,RED)
  for k in range(3):
    wx=X+28+k*118; g.rr(wx,Y-140,96,80,10,hx('BFE6F5'),5)
    f=faces[k%len(faces)]; c=g.c; c.save(); c.rectangle(wx+4,Y-136,88,72); c.clip()
    if f=='c': c.translate(wx+48,Y-92); c.scale(.33,.33); cathead(g,0,0,'s',t,0,0)
    elif f=='d': doghead(g,wx+48,Y-92,.26,t,False,0,0,0)
    elif f=='m': monkey(g,wx+48,Y-66,.22,t,(-60,60),(60,60),'g',False,(0,0),False)
    else: c.translate(wx+48,Y-92); c.scale(.33,.33); cathead(g,0,0,'c',t,0,0)
    c.restore()
    g.ln([(wx+8,Y-64),(wx+88,Y-64)],(1,1,1,.6),4,False)
  for q in(55,w-55): g.el(X+q,Y+30,28,28,hx('2A2A2A'),6)
def train(g,x,y,t):
  g.po([(0,-170),(-150,-170),(-230,-50),(-230,20),(0,20)],WH,8); g.po([(-55,-160),(-130,-160),(-188,-80),(-55,-80)],hx('1C2A44'),6)
  g.rc(-226,-20,226,22,RED)
  g.c.save(); g.c.translate(x,y); g.c.restore()
def s_kash(g,t):
  c=g.c; g.rc(0,0,W,H,hx('BFD3EA'))
  for a,b,h in((-100,500,520),(300,560,600),(760,460,560)):
    g.po([(a,1050),(b,1050-h),(b+520,1050)],hx('8EA3BF'),8); g.po([(b-110,1050-h+130),(b,1050-h),(b+110,1050-h+130),(b+40,1050-h+100),(b-30,1050-h+140)],SNOW,6)
  g.rc(0,1040,W,360,SNOW); g.rc(0,1035,W,10,hx('DDE6F0'))
  if t<6.3:
    # airport: plane buried under growing snow, board says RADD, cat shivers on suitcase
    plane(g,330,960,1.0,E(t,2.7,6.0))
    board(g,770,660,t)
    sh=6*math.sin(t*45)
    g.rr(620+sh,1110,200,130,18,hx('B5562F'),8); g.rr(690+sh,1085,60,30,10,(0,0,0,0),8)
    c.save(); c.translate(720+sh,1050); c.scale(.6,.6); cathead(g,0,0,'s',t,0,-.2); c.restore()
    g.tx('BRRR',880,1010,50,WH,ow=10)
    if t>5.15:
      k=back(t,5.15,5.45); c.save(); c.translate(540,380); c.rotate(-.03); c.scale(k,k)
      g.rr(-330,-70,660,140,22,hx('12161C'),10); g.tx('JAMMU-SRINAGAR HIGHWAY BAND',0,28,58,YE,maxw=610); c.restore()
  else:
    # track
    g.rc(0,1250,W,30,hx('7A6A5A')); g.ln([(-10,1240),(1100,1240)],hx('8A8F99'),8,False)
    arr=out(t,6.3,7.3); go=E(t,13.4,15.6)
    X0=1150-arr*1050-go*1900
    # train: engine + 2 coaches packed with the cast; joke: luggage pouring out of the roof hatch
    c.save(); c.translate(X0,1225)
    g.po([(0,-170),(-150,-170),(-230,-50),(-230,20),(0,20)],WH,8); g.po([(-55,-160),(-130,-160),(-188,-80),(-55,-80)],hx('1C2A44'),6); g.rc(-226,-20,226,22,RED)
    c.restore()
    coach(g,X0+10,1225,['c','d','m'],t); coach(g,X0+400,1225,['d','m','x'],t); coach(g,X0+790,1225,['m','c','d'],t)
    # suitcases stacked on the roof wobble (overfull train)
    for i in range(5):
      bx=X0+60+i*150; by=1040-12*abs(math.sin(t*6+i))
      g.rr(bx,by-60,110,70,12,[hx('B5562F'),hx('3E7CC9'),hx('19A65A'),hx('8E2430'),hx('F59A3C')][i],7)
    if t>6.4:
      k=back(t,6.4,6.7); c.save(); c.translate(540,430); c.scale(k,k); g.rr(-260,-65,520,130,22,hx('12161C'),10); g.tx('SPECIAL TRAIN',0,28,72,WH); c.restore()
    def ek():
      g.rr(-310,-130,620,260,26,YE,10); g.tx('~1,100',0,45,180,BK); g.tx('YATRI, EK TRAIN MEIN',0,106,44,BK)
    pop(g,t,8.7,540,680,ek,-.03,10.8)
    def rt():
      g.rr(-330,-70,660,140,22,WH,10); g.tx('JAMMU - SRINAGAR',0,30,80,RED,maxw=600)
    pop(g,t,10.9,540,560,rt,.02,13.2)
    def big():
      g.rr(-340,-140,680,280,26,YE,10); g.tx('11,000+',0,50,200,BK); g.tx('YATRI, SHANIVAR KO',0,114,46,BK)
    pop(g,t,13.25,540,620,big,.02)
    if t>13.4:
      for i in range(8):
        u=((t-13.4)*1.6+i/8)%1; g.el(X0+1200+u*300,1180-u*120+i*6,30+40*u,24+30*u,(1,1,1,1-u),0)
  snowfall(g,t)
def batter(g,x,y,t,sw):
  c=g.c; c.save(); c.translate(x,y)
  g.el(0,40,90,120,OR); g.el(0,60,55,80,CRM,0)
  for q in(-1,1): g.el(q*45,165,40,26,hx('F2F2F2'))
  a=-1.9+3.2*sw
  c.save(); c.translate(40,0); c.rotate(a); g.rr(-14,-20,28,70,8,hx('7A5A1E'),6); g.rr(-24,40,48,190,14,hx('F0D59A'),7); c.restore()
  g.el(40,0,26,26,CRM,6)
  c.save(); c.translate(0,-110); c.scale(.85,.85); cathead(g,0,0,'c',t,.3,-.2)
  c.new_path(); c.arc(0,-30,112,pi*1.05,pi*1.95); c.close_path(); g.fs(hx('3E7CC9'),7); g.rr(-118,-38,236,20,8,hx('2A5A9A'),5)
  c.restore(); c.restore()
def s_crick(g,t):
  c=g.c; g.rc(0,0,W,H,hx('0E1A3A'))
  for x in(120,960):
    g.rc(x-8,330,16,300,hx('5E6B7A'))
    g.rr(x-80,300,160,70,10,hx('FFF6C8'),6)
    g.po([(x-60,370),(x+60,370),(540+(x-540)*.2,1100)],(1,1,.8,.06),0)
  for i in range(30):
    r=random.Random(i); g.el(40+i*35,700+12*math.sin(t*7+i)*(t>22.55),16,16,[RED,YE,WH,hx('3E7CC9'),hx('19A65A')][i%5],0)
  g.rc(0,720,W,40,hx('22305A'))
  g.el(540,1180,760,420,hx('3FA34D'),8); g.rr(430,880,220,460,10,hx('D9C38A'),0)
  sw=0
  if 19.8<t<24.4:
    sw=E(t,20.55,20.8)
    # dog bowls, ball travels to the batter, then flies off the screen
    run=E(t,19.8,20.4); doghead(g,L(1180,820,run),900,.55,t,False,-.8,0,.1*math.sin(t*12))
    if t<20.7: u=E(t,20.4,20.7); g.el(L(780,600,u),L(900,1010,u),16,16,RED,5)
    elif t<21.6:
      u=(t-20.7)/.9; bx,by=L(600,1100,u),1010-900*math.sin(u*pi*.6)
      for k in range(6): g.el(bx-k*30,by+k*25,16-k*2,16-k*2,(1,.4,.3,.7-k*.1),0)
      g.el(bx,by,16,16,RED,5)
    if 20.7<t<21.3: g.tx('DHAAN!',760,860,90,YE,ow=14)
  batter(g,470,1100,t,sw if t<24.4 else .2*abs(math.sin(t*3)))
  if t>24.4:
    # joke: the dog scorer's register unrolls so long it falls off the screen
    u=E(t,24.5,26.6)
    g.rr(700,920,260,140,12,hx('6B4A2B'),8); doghead(g,830,860,.45,t,False,-.6,.5,0)
    g.rc(720,980,220,L(20,900,u),hx('FFF8E6')); g.ln([(720,980),(940,980)],BK,5,False)
    for k in range(int(L(1,18,u))): g.tx('|||| ||||',830,1030+k*48,34,hx('555555'),font='Poppins')
  def place(): g.rr(-330,-70,660,140,22,hx('12161C'),10); g.tx('BENONI, SOUTH AFRICA',0,30,62,WH,maxw=620)
  pop(g,t,16.45,540,410,place,0,17.45)
  def nm(): g.rr(-330,-90,660,180,24,WH,10); g.tx('SHAFALI VERMA',0,20,90,RED,maxw=610); g.tx('NAYA WORLD RECORD',0,74,44,BK)
  pop(g,t,17.5,540,450,nm,.02,19.7)
  def sc(): g.rr(-300,-125,600,250,26,YE,10); g.tx('61*',0,50,190,BK); g.tx('45 GEND, NAABAD',0,108,46,BK)
  pop(g,t,21.4,540,500,sc,-.02,22.5)
  def wn(): g.rr(-330,-90,660,180,24,hx('19A65A'),10); g.tx('5 WICKET SE JEET',0,32,92,WH,maxw=610)
  pop(g,t,22.55,540,500,wn,.02,24.45)
  def yr(): g.rr(-330,-70,660,140,22,hx('12161C'),10); g.tx('MAHILA T20I: EK SAAL MEIN',0,26,58,WH,maxw=620)
  pop(g,t,24.55,540,410,yr,0,26.85)
  def th(): g.rr(-320,-140,640,280,26,YE,10); g.tx('1,000',0,60,220,BK); g.tx('RUN',0,118,50,BK)
  pop(g,t,26.9,400,560,th,-.03,28.85)
  def fs(): g.rr(-330,-120,660,240,26,YE,10); g.tx('PEHLI',0,30,150,BK); g.tx('1,000 RUN WALI BALLEBAAZ',0,98,42,BK,maxw=600)
  pop(g,t,28.9,540,560,fs,.02)
SC=[(0,2.65,lambda g,t:desk(g,t,0,['AAJ KI','2 BADI KHABREIN'])),(2.65,16.35,s_kash),(16.35,30.35,s_crick),(30.35,99,lambda g,t:desk(g,t,30.35,['KAL PHIR','MILTE HAIN']))]
CAP=[(0,1.3,'AAJ KI 2 BADI KHABREIN'),(1.3,2.7,'30 SECOND MEIN'),(2.7,5.1,'KASHMIR: FLIGHTS RADD'),(5.1,6.3,'HIGHWAY BHI BAND'),(6.3,8.6,'RAILWAY KI SPECIAL TRAINEIN'),(8.6,10.8,'EK TRAIN: ~1,100 YATRI'),(10.8,13.2,'JAMMU-SRINAGAR ROUTE'),(13.2,16.35,'11,000+ NE KIYA SAFAR'),
(16.35,17.45,'NUMBER EK'),(17.45,19.7,'SHAFALI VERMA KA RECORD'),(19.7,21.35,'SOUTH AFRICA MEIN'),(21.35,22.5,'NAABAD 61 RUN'),(22.5,24.45,'BHARAT 5 WICKET SE JEETA'),(24.45,26.85,'MAHILA T20I, EK SAAL MEIN'),(26.85,28.85,'1,000 RUN'),(28.85,30.35,'AISA KARNE WALI PEHLI'),(30.35,31.5,'AISI HI KHABRON KE LIYE'),(31.5,99,'FOLLOW KAR LO')]
SRC=[(2.65,16.35,'Source: Northern Railway via ETV Bharat, PTI'),(16.35,30.35,'Source: Crictoday, Indian Opinion')]
NUM=[(2.65,16.35,2),(16.35,30.35,1)]
TICKER='SRINAGAR SE KATRA: AAJ DO AUR SPECIAL TRAINEIN   •   HIGHWAY LANDSLIDE AUR BARF SE BAND   •   BHARTIYA MAHILA TEAM NE 158 RUN KA LAKSHYA HAASIL KIYA   •   AAJ PUNE MEIN BHARAT-SRI LANKA TEESRA T20   •   '

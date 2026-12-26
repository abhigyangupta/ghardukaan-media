# Episode 2026-12-26. Copy this file for a new day and redraw the three scenes.
from engine import *
DATE='26 DEC 2026'
T=33.8
VOICE=[(f'../voice/2026-12-26/{f}.mp3',t) for f,t in (('h',.05),('a1',2.75),('a2',5.6),('b1',12.4),('b2',17.1),('c1',20.9),('c2',25.25),('d',31.1))]
SOURCES=['https://www.aajtak.in/business/utility/story/bhel-vande-bharat-sleeper-80-trains-propulsion-system-testing-complete-successfully-boost-for-project-dpmx-smsr-2731480-2026-12-26','https://raillynews.com/2026/12/bhel-integrated-propulsion-test-80-vande-bharat-sleeper-trainsets','https://www.mykhel.com/more-sports/fide-world-rapid-blitz-championships-2026-live-streaming-schedule-indian-players-format-463091.html','https://newstodaynet.com/2026/12/26/34-indians-begin-world-rapid-chess-bid/','https://news24online.com/sports/after-d-gukesh-world-championship-setback-indian-stars-target-glory-at-world-rapid-and-blitz/966112','https://ddnews.gov.in/en/president-murmu-confers-pradhan-mantri-rashtriya-bal-puraskar-2026-on-22-children-praising-their-bravery-talent/','https://www.nationpress.com/national/president-murmu-honours-22-young-achievers']
SFX=[(5.65,'thud',90),(7.6,'slide',200,600,.9),(8.6,'thud',120),(9.0,'ding',84),(10.5,'slide',700,250,.8),(11.4,'ding',88),
(13.6,'ding',79),(15.2,'thud',100),(16.2,'thud',100),(17.1,'ding',84),(18.3,'thud',130),(18.8,'thud',130),(19.3,'thud',130),(19.9,'ding',88),
(22.1,'win'),(23.4,'ding',84),(25.3,'ding',79),(27.6,'thud',100),(28.6,'thud',100),(29.3,'thud',100),(30.2,'thud',100)]
SKY=hx('8FD6F2')
def train(g,x,y,t,sleepy=True):
  c=g.c; c.save(); c.translate(x,y)
  # nose + 3 coaches, generic sleek sleeper (no logo)
  g.po([(0,-150),(-170,-150),(-260,-40),(-260,40),(0,40)],WH,8); g.po([(-60,-140),(-150,-140),(-215,-60),(-60,-60)],hx('1C2A44'),6)
  g.rc(-258,-10,258,22,hx('FF8A2B'))
  for k in range(3):
    X=10+k*400; g.rr(X,-150,390,190,16,WH,8); g.rc(X+4,-10,382,22,hx('FF8A2B')); g.rc(X+4,14,382,10,hx('3E7CC9'))
    for w in range(3): g.rr(X+30+w*120,-120,95,70,10,hx('BFE6F5'),5)
    for q in(60,330): g.el(X+q,52,30,30,hx('2A2A2A'),6)
  # sleeping cat in first window: the "sleeper" joke
  if sleepy: c.save(); c.translate(87,-82); c.scale(.36,.36); cathead(g,0,0,'c',t,0,0); c.restore()
  c.restore()
def zzz(g,x,y,t):
  for i in range(3):
    u=(t*.8+i/3)%1; g.tx('Z',x+40*u+i*10,y-120*u,40+30*u,(1,1,1,1-u),ow=8)
def gauge(g,x,y,v):
  c=g.c; g.el(x,y,110,110,WH,8)
  for i in range(7): a=pi+i*pi/6; g.ln([(x+80*math.cos(a),y+80*math.sin(a)),(x+98*math.cos(a),y+98*math.sin(a))],BK,5,False)
  c.new_path(); c.arc(x,y,90,pi*1.66,pi*2); c.set_source_rgba(*hx('19A65A')); c.set_line_width(16); c.stroke()
  a=pi+v*pi; g.ln([(x,y),(x+80*math.cos(a),y+80*math.sin(a))],RED,9,False); g.el(x,y,14,14,BK,0)
def s_train(g,t):
  c=g.c; g.rc(0,0,W,H,SKY); g.el(880,420,80,80,hx('FFE36B'),0)
  for a,b in((200,520),(640,430)):
    for d,r in((-70,40),(0,62),(75,45)): g.el(a+d-t*20,b,r*1.4,r,(1,1,1,.9),0)
  g.po([(-50,1000),(260,700),(560,1000)],hx('7FB069'),8); g.po([(420,1000),(800,640),(1180,1000)],hx('6A9C58'),8)
  g.rc(0,990,W,400,hx('A7C77A'))
  g.rc(0,1225,W,30,hx('7A6A5A'))
  for i in range(14): g.rc(i*85-(t*0 if t<10.5 else (t-10.5)*0),1255,50,20,hx('6B4A2B'))
  g.ln([(-10,1230),(1100,1230)],hx('8A8F99'),8,False); g.ln([(-10,1260),(1100,1260)],hx('8A8F99'),8,False)
  run=out(t,10.5,12.2)
  tx_=420-run*1900+ (0 if t<10.5 else 0)
  if t<10.5 or run<1:
    if t>10.5:
      for i in range(6): g.ln([(tx_+1300+i*60,1000+i*30),(tx_+1500+i*90,1000+i*30)],WH,10,False)
    train(g,tx_+260,1210,t)
    zzz(g,tx_+260+110,1110,t)
  # monkey engineer rides on the train roof with a clipboard
  if t<10.5:
    monkey(g,tx_+260+230,945-6*abs(math.sin(t*4)),.5,t,(-80,80),(140,-20+14*math.sin(t*5)),'g' if t>8.6 else 'n',True,(-.6,-.4),True)
    g.rr(tx_+260+290,880,80,95,10,hx('F4DDA8'),6)
  # test rig panel with gauge
  if t<10.4:
    k=1-E(t,10.0,10.4); c.save(); c.translate((1-k)*700,0)
    g.rr(600,500,420,330,24,hx('5E6B7A'),8); g.tx('PROPULSION TEST',810,565,46,WH,maxw=380)
    v=.1+.75*E(t,7.6,8.5)+.03*math.sin(t*20)
    gauge(g,810,740,v)
    c.restore()
  def place(): g.rr(-280,-70,560,140,22,hx('12161C'),10); g.tx('BHOPAL • BHEL',0,30,70,WH)
  pop(g,t,5.65,540,400,place,0,8.55)
  if 8.6<t<10.3:
    k=back(t,8.6,8.85); c.save(); c.translate(810,690); c.rotate(-.12); c.scale(k,k); g.rr(-230,-90,460,180,24,(0,0,0,0),14,hx('19A65A')); g.tx('PASS',0,55,150,hx('19A65A'),ow=14); c.restore()
  def num(): g.rr(-300,-130,600,260,26,YE,10); g.tx('80',0,50,190,BK); g.tx('SLEEPER TRAINON KE LIYE',0,108,40,BK,maxw=560)
  pop(g,t,9.0,320,640,num,-.03,10.45)
  def spd(): g.rr(-340,-130,680,260,26,YE,10); g.tx('160 KM/H',0,40,160,BK,maxw=620); g.tx('CHALNE KI RAFTAAR',0,104,46,BK)
  pop(g,t,11.4,540,560,spd,.02)
def piece(g,x,y,col,kind,s=1):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  g.rr(-30,-10,60,22,8,col,5); g.po([(-20,-10),(20,-10),(12,-60),(-12,-60)],col,5)
  if kind=='k': g.rc(-4,-100,8,30,col); g.rc(-14,-90,28,8,col); g.el(0,-66,16,12,col,5)
  else: g.el(0,-72,18,18,col,5)
  c.restore()
def clockface(g,x,y,r,a):
  g.el(x,y,r,r,WH,7); g.ln([(x,y),(x+r*.75*math.sin(a),y-r*.75*math.cos(a))],RED,6,False); g.el(x,y,7,7,BK,0)
def s_chess(g,t):
  c=g.c; g.rc(0,0,W,H,hx('2B2140'))
  for i in range(8): g.rc(i*150-40,300,70,1000,(1,1,1,.03))
  # spotlight
  g.po([(540,300),(140,1300),(940,1300)],(1,1,.85,.07),0)
  g.rr(80,1080,920,90,16,hx('6B4A2B'),8); g.rc(150,1170,40,220,hx('5A3D22')); g.rc(890,1170,40,220,hx('5A3D22'))
  # board in perspective
  for i in range(8):
    for j in range(4):
      y0=1000+j*20; x0=300+j*-15
      g.po([(x0+i*60-j*0,y0),(x0+i*60+60,y0),(x0+i*60+60-4,y0+20),(x0+i*60-4,y0+20)],(WH if (i+j)%2 else BK),0)
  # pieces hop (rapid!)
  for i in range(5):
    hp=abs(math.sin(t*6+i))*20*(t>17.1)
    piece(g,340+i*90,995-hp,WH if i%2 else hx('333333'),'k' if i==2 else 'p',.7)
  # dog (left) vs cat (right), cat thinking, dog sweating
  dz=t>19.9
  doghead(g,180,880,.75,t,False,.6,.2,.08*math.sin(t*9))
  if t>18.2:
    for i in range(3): u=(t*1.5+i/3)%1; g.el(100-10*i,800+u*120,8,12,hx('6EC6FF'),3)
  c.save(); c.translate(900,880); cathead(g,0,0,'d' if dz else 'c',t,-.6,-.4); c.restore()
  # chess clock in middle, hands spin fast, hammering paws
  g.rr(420,1110-170,240,130,16,hx('C0392B'),8)
  clockface(g,480,1010-35,42,t*(4 if t<18.2 else 14)); clockface(g,600,1010-35,42,-t*(4 if t<18.2 else 14))
  for s0 in(18.3,18.8,19.3):
    if s0<t<s0+.25: g.tx('TAK!',540,860,60,YE,ow=12)
  # monkey arbiter with specs and banana on the side
  if t<15.2: monkey(g,540,600+6*math.sin(t*3),.55,t,(-90,60),(120,-30),'n',True,(0,0),False); banana(g,620,620,.35,-.4)
  def place(): g.rr(-330,-70,660,140,22,hx('12161C'),10); g.tx('ISTANBUL • AAJ SE',0,30,70,WH)
  pop(g,t,13.55,540,400,place,0,17.05)
  def ttl(): g.rr(-330,-80,660,160,22,WH,10); g.tx('WORLD RAPID CHESS',0,32,74,RED,maxw=620)
  pop(g,t,15.2,540,560,ttl,.02,17.05)
  def rnd(): g.rr(-290,-120,580,240,26,YE,10); g.tx('13',0,40,170,BK); g.tx('ROUND (OPEN)',0,100,44,BK)
  pop(g,t,17.1,540,470,rnd,-.02,19.85)
  def mn(): g.rr(-340,-130,680,260,26,YE,10); g.tx('15 MIN',0,40,170,BK); g.tx('+10 SEC HAR CHAAL PAR',0,106,42,BK,maxw=620)
  pop(g,t,19.9,540,470,mn,.02)
def medal(g,x,y,s,col=YE):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  g.po([(-30,-110),(-6,-110),(10,-20),(-14,-20)],hx('3E7CC9'),5); g.po([(30,-110),(6,-110),(-10,-20),(14,-20)],RED,5)
  g.el(0,10,40,40,col,7); g.tx('★',0,26,44,hx('B8860B'),font='DejaVu Sans'); c.restore()
def icon(g,kind,x,y,k):
  c=g.c; c.save(); c.translate(x,y); c.scale(k,k); g.el(0,0,80,80,WH,8)
  if kind=='b': g.po([(-40,-45),(40,-45),(40,0),(0,50),(-40,0)],hx('3E7CC9'),6); g.tx('★',0,12,48,YE,font='DejaVu Sans')
  elif kind=='a': g.el(0,0,50,38,hx('F4DDA8'),6); [g.el(-25+i*18,-12+(i%2)*12,8,8,cl_,0) for i,cl_ in enumerate((RED,YE,hx('3E7CC9'),hx('19A65A')))]
  elif kind=='s': g.po([(-12,-45),(12,-45),(12,-10),(38,40),(-38,40),(-12,-10)],hx('BFE6F5'),6); g.rc(-30,15,60,22,hx('19A65A'))
  else: g.el(0,0,44,44,WH,6); g.ln([(-44,0),(44,0)],BK,4,False); g.ln([(0,-44),(0,44)],BK,4,False)
  c.restore()
def s_award(g,t):
  c=g.c; g.rc(0,0,W,H,hx('5B1A2B'))
  for i in range(12): g.rc(i*95,300,60,1100,hx('6E2236'))
  g.po([(0,300),(300,300),(0,900)],hx('8E2430'),0); g.po([(W,300),(W-300,300),(W,900)],hx('8E2430'),0)
  g.rc(0,1130,W,300,hx('C9784A')); g.rc(0,1120,W,22,OL)
  # three podium steps with the cast, everyone gets a medal
  for x,h in((260,140),(540,220),(820,110)): g.rr(x-130,1130-h,260,h+10,10,hx('E9EEF7'),8)
  bounce=lambda k:-10*abs(math.sin(t*5+k))
  cathead(g,260,860+bounce(0),'c',t,0,-.3)
  monkey(g,540,740+bounce(1),.55,t,(-70,40+40*abs(math.sin(t*8))),(70,40+40*abs(math.cos(t*8))),'g',False,(0,-.3),False)
  doghead(g,820,880+bounce(2),.6,t,False,0,-.3,.06*math.sin(t*4))
  # joke: the dog's medal is bigger than the dog
  if t>22.1:
    k=back(t,22.1,22.4); medal(g,260,1000,k*.7); medal(g,540,930,k*.7); medal(g,820,1050,k*(.7+.9*E(t,23.4,24.4)))
  if t>24.6 and t<25.2: g.tx('ITNA BADA?',860,800,54,YE,ow=12)
  # 22 small medals drop into two rows = 22 children
  if 23.4<t<27.5:
    for i in range(22):
      a=23.4+i*.05
      if t>a: u=out(t,a,a+.4); medal(g,70+(i%11)*94,L(250,380+(i//11)*115,u),.4)
  # confetti
  if t>22.1:
    for i in range(40): r=random.Random(i); x=r.random()*W; y=((t-22.1)*(400+r.random()*400)+r.random()*-700); g.rc(x+30*math.sin(t*5+i),y,18,26,[RED,YE,WH,hx('3E7CC9'),hx('19A65A')][i%5]) if 300<y<1360 else 0
  def place(): g.rr(-330,-70,660,140,22,hx('12161C'),10); g.tx('VIGYAN BHAWAN, DILLI',0,30,62,WH,maxw=620)
  pop(g,t,22.05,540,400,place,0,23.35)
  if t<25.25 and t>23.4: pass
  def num(): g.rr(-310,-120,620,240,26,YE,10); g.tx('22 BACHCHE',0,40,130,BK,maxw=580); g.tx('PM RASHTRIYA BAL PURASKAR',0,98,38,BK,maxw=580)
  pop(g,t,23.4,540,640,num,-.02,25.2)
  def st(): g.rr(-310,-100,620,200,26,WH,10); g.tx('16 RAJYA / UT',0,40,110,RED,maxw=580)
  pop(g,t,25.25,540,640,st,.02,27.5)
  for kind,a,x,lab in(('b',27.57,165,'BAHADURI'),('a',28.56,415,'KALA'),('s',29.24,665,'VIGYAN'),('k',30.05,915,'KHEL')):
    if t>a: k=back(t,a,a+.28); icon(g,kind,x,520,k); g.tx(lab,x,660,46,WH,ow=10) if k>.8 else 0
SC=[(0,2.7,lambda g,t:desk(g,t,0,['AAJ KI','3 BADI KHABREIN'])),(2.7,12.3,s_train),(12.3,20.8,s_chess),(20.8,30.95,s_award),(30.95,99,lambda g,t:desk(g,t,30.95,['KAL PHIR','MILTE HAIN']))]
CAP=[(0,1.45,'AAJ KI 3 BADI KHABREIN'),(1.45,2.75,'30 SECOND MEIN'),(2.75,5.6,'VANDE BHARAT SLEEPER'),(5.6,8.6,'BHOPAL MEIN TEST PASS'),(8.6,10.5,'80 TRAINON KE LIYE'),(10.5,12.4,'RAFTAAR: 160 KM/H'),
(12.4,13.5,'NUMBER DO'),(13.5,15.2,'ISTANBUL MEIN AAJ SE'),(15.2,17.1,'WORLD RAPID CHESS'),(17.1,18.2,'13 ROUND'),(18.2,20.85,'HAR KHILADI KO 15 MINUTE'),
(20.85,22.0,'NUMBER EK'),(22.0,25.2,'22 BACHCHON KO BAL PURASKAR'),(25.2,27.5,'16 RAJYA AUR UT SE'),(27.5,30.95,'BAHADURI, KALA, VIGYAN, KHEL'),(30.95,32.2,'AISI HI KHABRON KE LIYE'),(32.2,99,'FOLLOW KAR LO')]
SRC=[(2.7,12.3,'Source: BHEL via Aaj Tak, RaillyNews'),(12.3,20.8,'Source: myKhel, News Today'),(20.8,30.95,'Source: DD News, Nation Press')]
NUM=[(2.7,12.3,3),(12.3,20.8,2),(20.8,30.95,1)]
TICKER='VANDE BHARAT SLEEPER: BHEL AUR TITAGARH MILKAR BANAYENGE   •   RAPID MEIN HAR CHAAL PAR 10 SECOND EXTRA   •   BLITZ CHAMPIONSHIP MEIN 19 ROUND   •   BAL PURASKAR VIGYAN BHAWAN, NAI DILLI MEIN DIYE GAYE   •   '

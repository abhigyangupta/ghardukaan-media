# Episode 2026-12-24. Copy this file for a new day and redraw the three scenes.
from engine import *
DATE='24 DEC 2026'
T=33.2
# voice file (relative to this file), start time
VOICE=[(f'../voice/2026-12-24/{f}.mp3',t) for f,t in (('h',.05),('a1',2.75),('a2',5.55),('b1',9.55),('b2',15.9),('c1',20.85),('c2',26.85),('d',30.7))]
SOURCES=['https://kashmirobserver.net/2026/12/24/jk-braces-for-fresh-spell-of-heavy-snow-rain/','https://news24online.com/photos/india/weather-today-december-24-2026-fresh-snowfall-spell-in-kashmir-ladakh-cold-wave-dense-fog-alert-in-delhi-ncr-up-bihar-punjab-check-full-imd-forecast-965600','https://kashmirobserver.net/2026/12/24/chillai-kalan-tightens-grip-as-jk-braces-for-snowfall-this-week-gulmarg-freezes-at-5-8c-pahalgam-slips-below-zero/','https://kalingachronicletv.in/from-odishas-gahirmatha-to-sri-lanka-back-the-epic-8000km-odyssey-of-turtle-gf05/','https://www.thedailyscrumnews.com/tagged-olive-ridley-turtle-returns-to-odisha-coast-after-journey-of-7000-kilometres/','https://www.insightsonindia.com/2026/12/24/olive-ridley-turtles-3/','https://khelnow.com/cricket/india-2000th-international-match-record-202612','https://sports.yahoo.com/cricket/articles/ind-vs-sl-2nd-t20i-085158750.html','https://www.india.com/sports/cricket/ind-vs-sl-2026-live-streaming-info-2nd-t20i-match-at-barabati-stadium-cuttack-24-dec-when-where-how-to-watch-india-vs-sri-lanka-live-score-tv-telecast-online-8556376/','https://www.theweek.in/news/india/2026/12/24/imd-fog-warning-no-relief-for-northeast-delhi-ncr-himachal-cold-day.html']
SFX=[(4.0,'slide',900,400,.8),(7.05,'thud',90),(8.3,'thud',120),(8.9,'ding',79),(12.3,'ding',84),(12.7,'ding',84),(13.3,'slide',500,250,1.2),(17.75,'thud',80),(19.85,'win'),(23.9,'thud',85),(24.2,'ding',76),(25.0,'win'),(27.55,'slide',300,150,.6),(28.0,'thud',70)]
SNOW=hx('F4F8FC')
def flakes(g,t,n,a,sp=1):
  rnd=random.Random(7)
  for i in range(n):
    x=rnd.random()*W; y=(rnd.random()*1400+t*(90+rnd.random()*110)*sp)%1400-60; r=6+rnd.random()*9
    g.el(x+25*math.sin(t*1.3+i),y,r,r,(1,1,1,a),0)
def scarf(g,x,y,t):
  g.rr(x-95,y-22,190,44,20,RED,7)
  c=g.c; c.save(); c.translate(x+55,y+10); c.rotate(.15+.12*math.sin(t*4)); g.rr(-20,0,44,120,14,RED,7)
  for k in(30,70): g.rc(-14,k,32,12,WH)
  c.restore()
def s_snow(g,t):
  c=g.c; g.rc(0,0,W,H,hx('9DB7D3'))
  # mountains
  for xs,h,col in(((-100,300,700),620,hx('7C93AE')),((350,700,1150),560,hx('6A819C'))):
    a,m,b=xs; g.po([(a,1100),(m,1100-h),(b,1100)],col,8); g.po([(m-120,1100-h+150),(m,1100-h),(m+120,1100-h+150),(m+60,1100-h+120),(m,1100-h+160),(m-60,1100-h+125)],SNOW,6)
  # ground and rising snow
  lvl=E(t,5.6,9.2)
  g.rc(0,1100,W,300,hx('8AA35E'))
  y=1100-130*lvl
  c.new_path(); c.move_to(-20,1400); [c.line_to(x,y+14*math.sin(x*.02)) for x in range(-20,1110,30)]; c.line_to(1110,1400); c.close_path(); g.fs(SNOW,8)
  # dog getting buried, pops out
  pop_=E(t,8.25,8.45)
  dy=L(160*lvl,-40,pop_) if t>8.25 else 160*lvl
  c.save(); c.rectangle(0,0,W,y+6 if t<8.25 else H); c.clip()
  doghead(g,760,1000+dy,1.0,t,False,-.4,-.2,.04*math.sin(t*3)); c.restore()
  if t>8.25: # snow on head
    g.el(760,1000+dy-128,88,34,SNOW,6)
  # cat with scarf and chai, shivering
  sh=math.sin(t*50)*4
  c.save(); c.translate(250+sh,1180)
  g.el(0,-30,120,140,OR); g.el(0,-10,70,95,CRM,0)
  cathead(g,0,-250,'s' if t>7 else 'c',t,.3,-.2); scarf(g,0,-150,t)
  g.rr(70,-80,70,80,12,WH,7); g.tx('CHAI',105,-32,26,BK)
  for q in(0,18): c.new_path(); [c.line_to(90+q+8*math.sin(j*.7+t*6),-90-j*7) for j in range(10)]; c.set_source_rgba(1,1,1,.8); c.set_line_width(7); c.stroke()
  c.restore()
  flakes(g,t,30+int(60*E(t,3.0,6.0)),.95,1+E(t,3,6))
  def temp(): g.rr(-260,-75,520,150,24,hx('12161C'),10); g.tx('GULMARG (KAL RAAT)',0,-18,40,WH); g.tx('-5.8°C',0,62,82,hx('6EC6FF'))
  pop(g,t,2.9,540,420,temp,0,6.9)
  def num():
    g.rr(-300,-130,600,260,26,YE,10); g.tx('4-5 INCH',0,30,150,BK,maxw=540); g.tx('BARF KA ANUMAAN',0,100,48,BK)
  pop(g,t,7.0,540,420,num,-.03)
  # ruler beside snow
  if t>5.6:
    g.rr(930,y-120,60,250,8,YE,7)
    for k in range(6): g.rc(930,y-110+k*40,30,6,BK)
def turtle(g,x,y,s,t,ang,specs_=False):
  c=g.c; c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s)
  fl=math.sin(t*7)*.5
  for q in(-1,1):
    c.save(); c.translate(q*70,-40); c.rotate(q*(.6+fl)); g.el(q*55,0,70,26,hx('6FAE7A'),7); c.restore()
    c.save(); c.translate(q*60,60); c.rotate(q*(.3-fl*.6)); g.el(q*30,20,34,22,hx('6FAE7A'),7); c.restore()
  g.el(0,-120,48,52,hx('6FAE7A'),8); eye(g,-18,-130,13,0,-.4); eye(g,18,-130,13,0,-.4)
  if specs_: specs(g,0,-130,.55)
  g.el(0,0,110,125,hx('3E7D4E'),9)
  for a,b in((0,-50),(-50,10),(50,10),(0,60)): g.el(a,b,34,30,hx('5C9A5E'),5)
  # satellite tag + antenna
  g.rr(-22,-20,44,30,6,hx('DDDDDD'),5); g.ln([(0,-20),(0,-75)],BK,5,False)
  if int(t*3)%2: g.el(0,-80,12,12,RED,4)
  c.restore()
def s_turtle(g,t):
  c=g.c; g.rc(0,0,W,H,hx('1E7FB8'))
  for i in range(7):
    y=380+i*140; c.new_path(); [c.line_to(x,y+10*math.sin(x*.015+t*2+i)) for x in range(0,1100,30)]; c.set_source_rgba(1,1,1,.12); c.set_line_width(6); c.stroke()
  # land: Odisha top-left coast, Sri Lanka bottom-left
  g.po([(-20,300),(560,300),(470,420),(320,500),(160,560),(-20,600)],hx('E8D29A'),8)
  g.po([(-20,300),(520,300),(430,390),(260,470),(-20,540)],hx('7DBB6A'),0)
  g.tx('ODISHA',150,420,60,BK)
  c.save(); c.translate(250,1170); g.el(0,0,95,140,hx('7DBB6A'),8,.2); c.restore(); g.tx('SRI LANKA',250,1340,52,WH,ow=12)
  # path: Odisha (360,480) -> far out (820,800) -> Sri Lanka (380,1080), back the same way
  def P(u):
    pts=[(380,500),(860,760),(420,1030)]
    if u<.5: a,b=pts[0],pts[1]; k=u/.5
    else: a,b=pts[1],pts[2]; k=(u-.5)/.5
    return (L(a[0],b[0],k),L(a[1],b[1],k))
  if t<15.85: u=E(t,10.4,15.6); back_=False
  else: u=1-E(t,16.0,20.4); back_=True
  # dotted trail
  n=int(40*(E(t,10.4,15.6)))
  for i in range(n):
    q=i/40; px,py=P(q); g.el(px,py,6,6,(1,1,1,.75),0)
  x,y=P(u)
  # direction of motion
  x2,y2=P(min(1,max(0,u+(.02 if not back_ else -.02))))
  ang=math.atan2(y2-y,x2-x)+pi/2
  turtle(g,x,y,.75,t,ang,specs_=t>19.0)
  # beeping satellite
  c.save(); c.translate(900,410+8*math.sin(t*2)); g.rr(-40,-30,80,60,10,hx('C8D0DA'),7); g.rr(-140,-20,90,40,6,hx('3E5FA8'),6); g.rr(50,-20,90,40,6,hx('3E5FA8'),6); c.restore()
  if 12.2<t<15.8 and int(t*2.5)%2: g.tx('BEEP!',900,520,52,YE,ow=12)
  def tag(): g.rr(-280,-70,560,140,22,WH,9); g.tx('TAG LAGA: 23 DEC 2025',0,-10,40,BK); g.tx('GAHIRMATHA, ODISHA',0,48,40,RED)
  pop(g,t,10.7,640,1200,tag,.03,13.3)
  def num(): g.rr(-330,-120,660,240,26,YE,10); g.tx('~7,000 KM',0,40,150,BK,maxw=600); g.tx('1 SAAL MEIN',0,100,44,BK)
  pop(g,t,17.75,690,1160,num,-.03)
  # dog on the beach with welcome sign
  if t>19.6:
    k=back(t,19.6,19.95); c.save(); c.translate(760,640+(1-k)*300+6*math.sin(t*3))
    g.el(0,60,120,40,hx('FF8A2B'),8); g.el(0,60,60,18,hx('1E7FB8'),0)
    g.rr(70,-200,24,200,8,hx('8A5532'),6); g.rr(-60,-300,280,120,14,WH,8); g.tx('WELCOME',80,-250,46,RED); g.tx('BACK!',80,-202,46,RED)
    doghead(g,0,0,.55,t,False,-.5,0,.1*math.sin(t*6)); c.restore()
def cake(g,x,y,t):
  c=g.c
  g.rr(x-330,y-60,660,220,30,hx('F7C6D6'),9); g.rr(x-240,y-230,480,180,30,hx('FFE9CC'),9)
  for i in range(9): g.el(x-300+i*75,y-60,22,30,WH,0)
  for i in range(5):
    cx=x-180+i*90; g.rr(cx-12,y-330,24,100,8,hx('6EC6FF'),5); g.el(cx,y-350+3*math.sin(t*18+i),13,22,hx('FFB020'),4)
def s_cri(g,t):
  c=g.c
  if t<26.85:
    g.rc(0,0,W,H,hx('101B45'))
    for x in(110,970):
      g.rc(x-8,330,16,500,hx('56628F')); g.po([(x,360),(x-260,1100),(x+260,1100)],(1,1,.8,.10),0); g.rr(x-85,300,170,90,12,hx('FFF6C8'),8)
    rnd=random.Random(5); cs=[RED,YE,WH,hx('FF8A2B'),hx('3E7CC9'),hx('19A65A')]
    g.rc(0,760,W,260,hx('22306B'))
    for i in range(170):
      x=rnd.random()*W;r=int(rnd.random()*5); g.el(x,790+r*46-9*abs(math.sin(t*8+i)),17,17,cs[i%6],0)
    g.rc(0,1010,W,900,hx('3FA34D'))
    def place(): g.rr(-300,-70,600,140,22,hx('12161C'),10); g.tx('CUTTACK • AAJ RAAT',0,30,66,WH)
    pop(g,t,21.6,540,450,place,0,23.85)
    # cake rolls in
    k=out(t,22.2,23.0); cake(g,540+(1-k)*900,1200,t)
    def num():
      g.rr(-380,-150,760,300,28,YE,10); g.tx('2000',0,50,200,BK); g.tx('VAAN INTERNATIONAL MATCH',0,118,42,BK)
    pop(g,t,23.9,540,520,num,.02)
    # monkey with bat cutting cake, cat and dog cheering
    sw=math.sin(t*6)*.4 if t>24.2 else 0
    mx,my=300,1120
    monkey(g,mx,my,.8,t,(-80,140),(120+40*sw,60),'g' if t>24 else 'n',False,(.6,0),False)
    c.new_path(); c.arc(mx,my-72,108,pi,0); c.close_path(); g.fs(hx('1F6FD6'),8)
    g.rr(mx-58,my+60,116,80,24,hx('1F6FD6'),7); g.tx('IND',mx,my+120,48,hx('FF9A3C'))
    if t>24.2:
      for i in range(50): r=random.Random(i); x=r.random()*W; y=((t-24.2)*(500+r.random()*500)+r.random()*-700); g.rc(x+30*math.sin(t*5+i),y,20,30,cs[i%6]) if y>0 else 0
    doghead(g,900,1180,.7,t,False,-.5,-.2,.1*math.sin(t*7))
  else:
    # 1932 flashback in sepia
    g.rc(0,0,W,H,hx('3A2A1A'))
    g.rr(90,300,900,1000,20,hx('D9C29A'),12); g.rr(130,340,820,920,10,hx('C9AE80'),6)
    g.rc(130,900,820,360,hx('A88E5E'))
    for x in(300,780): g.rr(x-60,560,120,200,30,hx('B39466'),6)
    mx,my=540,960
    monkey(g,mx,my,.95,t,(-90,170),(150,40),'n',False,(0,0),False)
    # old cap and moustache
    c.new_path(); c.arc(mx,my-100,120,pi,0); c.close_path(); g.fs(hx('F2EAD8'),7); g.rr(mx-10,my-112,170,26,12,hx('F2EAD8'),6)
    g.ln([(mx-60,my-55),(mx-10,my-62),(mx,my-55),(mx+10,my-62),(mx+60,my-55)],hx('3A2A1A'),14,False)
    c.save(); c.translate(mx+150,my+40); c.rotate(-.4); g.rr(-14,-160,28,170,8,hx('F4DDA8'),6); c.restore()
    # sepia wash + scratches + flicker
    g.rc(0,0,W,H,(.55,.4,.2,.18+.04*math.sin(t*30)))
    rnd=random.Random(int(t*8))
    for i in range(4): x=rnd.random()*W; g.rc(x,300,3,1000,(0,0,0,.25))
    def num(): g.rr(-260,-110,520,220,24,hx('F2EAD8'),10); g.tx('1932',0,50,170,hx('3A2A1A'))
    pop(g,t,27.6,540,520,num,-.03)
    def lords(): g.rr(-250,-55,500,110,20,hx('12161C'),8); g.tx("LORD'S, LONDON",0,22,56,WH)
    pop(g,t,29.1,540,1180,lords,.02)
SC=[(0,2.7,lambda g,t:desk(g,t,0,['AAJ KI','3 BADI KHABREIN'])),(2.7,9.5,s_snow),(9.5,20.8,s_turtle),(20.8,30.6,s_cri),(30.6,99,lambda g,t:desk(g,t,30.6,['KAL PHIR','MILTE HAIN']))]
CAP=[(0,1.4,'AAJ KI 3 BADI KHABREIN'),(1.4,2.7,'30 SECOND MEIN'),(2.7,4.0,'KASHMIR MEIN'),(4.0,5.5,'KAL SE PHIR BARFBARI'),(5.5,7.0,'MAIDANI ILAAKON MEIN'),(7.0,9.5,'4-5 INCH BARF KA ANUMAAN'),
(9.5,10.6,'NUMBER DO'),(10.6,12.3,'ODISHA KI OLIVE RIDLEY'),(12.3,13.3,'SATELLITE TAG KE SAATH'),(13.3,15.85,'SRI LANKA TAK GAYI'),(15.85,17.7,'EK SAAL MEIN'),(17.7,19.8,'LAGBHAG 7,000 KM'),(19.8,20.8,'AUR WAPAS AA GAYI'),
(20.8,21.9,'NUMBER EK'),(21.9,23.9,'AAJ CUTTACK MEIN'),(23.9,26.8,'BHARAT KA 2000VAAN MATCH'),(26.8,28.0,'PEHLA MATCH'),(28.0,29.1,'1932 MEIN'),(29.1,30.6,"LORD'S PAR"),(30.6,31.9,'KAL KI KHABRON KE LIYE'),(31.9,99,'FOLLOW KAR LO')]
SRC=[(2.7,9.5,'Source: MeT Srinagar, via Kashmir Observer'),(9.5,20.8,'Source: Odisha Forest Dept & WII'),(20.8,30.6,'Source: Khel Now, The Cricket News')]
NUM=[(2.7,9.5,3),(9.5,20.8,2),(20.8,30.6,1)]
TICKER='SRINAGAR MEIN RAAT KA PAARA 2°C   •   DELHI, UP MEIN GHANE KOHRE KA ALERT   •   T20 SERIES MEIN BHARAT 1-0 SE AAGE   •   MUGHAL ROAD FILHAAL BAND   •   '

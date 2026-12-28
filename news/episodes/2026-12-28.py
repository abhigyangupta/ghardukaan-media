# Episode 2026-12-28 (three stories). Copy this file for a new day and redraw the scenes.
from engine import *
DATE='28 DEC 2026'
T=35.9
VOICE=[(f'../voice/2026-12-28/{f}.mp3',t) for f,t in (('h',.05),('a1',2.6),('a2',8.49),('b1',14.72),('b2',21.69),('c1',23.43),('c2',30.74),('d',34.06))]
SOURCES=['https://www.millenniumpost.in/delhi/rain-lashes-parts-of-delhi-dense-fog-delays-flights-at-igi-airport-aqi-remains-very-poor-at-326-688620','https://english.revoi.in/light-rain-dense-fog-in-delhi-several-flights-delayed-at-igi-airport/','https://itdcindia.com/rain-dense-fog-disrupt-114-flights-delhi-airport/','https://www.thehansindia.com/andhra-pradesh/railways-to-run-115-special-trains-for-sankranti-1156462','https://telugu.oneindia.com/news/telangana/sankranti-special-trains-south-central-railway-to-operate-115-trains-on-54-routes-here-the-schedul-521049.html','https://www.rajasthanroyals.com/latest-news/vijay-hazare-trophy-2026-27-aman-rao-century-hyderabad-jharkhand-report','https://newsdive.net/2026/12/28/vijay-hazare-trophy-nikin-s-fourth-consecutive-century-ends-in-super-over-heartbreak-for-hyderabad/','https://indianopinion.org/hyderabad-beat-jharkhand-after-tied-388-in-vijay-hazare-super-over','https://abcnews.com/Sports/wireStory/india-wins-high-scoring-3rd-t20-sweep-cricket-139197726','https://t2online.in/goodlife/sports/india-complete-t20i-series-clean-sweep-with-17-run-victory-over-sri-lanka-in-pune/2010032']
SFX=[(2.65,'thud',80),(3.8,'ding',72),(5.3,'slide',300,150,1.0),(7.0,'thud',110),(7.3,'ding',84),(11.45,'win'),(12.55,'slide',400,900,.8),(13.3,'thud',90),
(15.8,'slide',300,700,.9),(17.9,'ding',79),(19.95,'win'),(20.6,'slide',500,1300,.8),(21.75,'ding',84),
(24.5,'ding',79),(26.9,'thud',100),(27.0,'ding',84),(28.35,'slide',200,800,1.2),(29.7,'thud',120),(29.8,'ding',91),(30.8,'thud',70),(31.85,'slide',400,1200,.6),(32.6,'win')]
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
FOG=(.86,.88,.92)
def rain(g,t,n=70,a=.55):
  for i in range(n):
    r=random.Random(i); x=(r.random()*1200-60+t*60)%1140-30; y=(r.random()*1100+t*(900+r.random()*300))%1050+290
    g.ln([(x,y),(x-10,y+38)],(.75,.85,1,a),5,False)
def fogbands(g,t,k):
  for i in range(5):
    x=((t*(40+i*15)+i*300)%1700)-500; y=420+i*170
    g.el(x,y,520,90,(FOG[0],FOG[1],FOG[2],.55*k),0); g.el(x+700,y+40,480,80,(FOG[0],FOG[1],FOG[2],.45*k),0)
def umbrella(g,x,y,s,col,r=0):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
  g.ln([(0,-10),(0,200),(-30,220)],hx('3A2A20'),10,False)
  c.new_path(); c.arc(0,0,150,pi,2*pi); 
  for k in range(4): c.arc_negative(-112+k*75,0,37.5,0,pi) if False else None
  c.close_path(); g.fs(col,8); c.restore()
def s_delhi(g,t):
  c=g.c; g.rc(0,0,W,H,hx('7E8C9E'))
  # skyline
  for x,h in((0,300),(170,420),(330,260),(470,500),(640,330),(800,440),(950,280)):
    g.rc(x,1100-h,150,h+300,hx('5B6676'))
    for j in range(int(h/70)):
      for i in range(2): g.rc(x+30+i*60,1130-h+j*70,30,34,hx('E8D27A') if (i+j+x//10)%3 else hx('3F4856'))
  g.rc(0,1090,W,300,hx('4A5260'))
  for i in range(8): g.rc(i*150+((t*200)%150)-150,1210,90,12,hx('E9EEF7'))
  if t<8.45:
    # IGI departures board: flights flip to LATE, one plane waits, dog holds umbrella
    g.rr(520,520,500,380,22,hx('1C2430'),8); g.tx('IGI DEPARTURES',770,585,50,YE,maxw=460)
    for i in range(4):
      yy=650+i*62; g.rr(545,yy-34,450,54,10,hx('2C3646'),0); g.tx(f'FLIGHT {i+1}',570,yy+6,36,WH,'l','Poppins',True)
      late=t>6.9+i*.12
      g.tx('LATE' if late else 'ON TIME',975,yy+8,40,RED if late else hx('19A65A'),'l' if False else 'c',maxw=150) if False else None
      s='LATE' if late else 'ON TIME'; c.select_font_face('Anton',0,0); c.set_font_size(40); w=c.text_extents(s)[4]
      g.tx(s,975-w,yy+10,40,RED if late else hx('5FD38A'))
    # plane on the ground, wobbling in the fog
    px=270+8*math.sin(t*2); c.save(); c.translate(px,1060); c.scale(.8,.8)
    g.po([(-40,-10),(60,-10),(-10,-130),(-50,-130)],hx('D8DEE6'),7); g.po([(-190,-30),(-150,-30),(-170,-120),(-205,-120)],hx('3E7CC9'),7)
    g.rr(-210,-40,420,80,40,WH,8); g.el(195,0,35,38,WH,0)
    for k in range(6): g.el(-130+k*50,-8,13,13,hx('BFE6F5'),4)
    g.el(-60,52,18,18,hx('2A2A2A'),5); g.el(120,52,18,18,hx('2A2A2A'),5); c.restore()
    # dog with umbrella, looking up at drops
    umbrella(g,830,1010,.8,RED,.08*math.sin(t*3)); doghead(g,830,1110,.45,t,False,0,-.8,.05*math.sin(t*4))
    if t>7.0:
      k=back(t,7.0,7.3); c.save(); c.translate(300,740); c.rotate(-.04); c.scale(k,k)
      g.rr(-230,-70,460,140,22,YE,10); g.tx('KAI FLIGHTS LATE',0,26,70,BK,maxw=420); c.restore()
  else:
    # thermometer climbs to 14.1; cat in sweater + muffler gets warm and pulls muffler off
    u=E(t,8.6,11.4)
    g.rr(120,450,120,560,60,WH,8); g.el(180,1010,85,85,RED,8)
    g.rc(160,1000-u*470,40,u*470+20,RED)
    for k in range(6): g.ln([(240,520+k*80),(270,520+k*80)],BK,5,False)
    sweat=E(t,12.5,13.3)
    c.save(); c.translate(640,1180); 
    g.rr(-150,-170,300,260,90,hx('3E7CC9')); 
    for k in range(4): g.ln([(-130,-120+k*55),(130,-120+k*55)],hx('2A5A9A'),8,False)
    c.save(); c.translate(0,-250); cathead(g,0,0,'s' if t>12.5 else 'c',t,.4*math.sin(t*2),0); c.restore()
    # muffler: wrapped, then flung up and away
    fl=E(t,13.0,14.2)
    c.save(); c.translate(L(0,260,fl),L(-150,-520,fl)); c.rotate(L(0,2.5,fl))
    g.rr(-130,-25,260,50,20,hx('F59A3C'),7); g.rr(60,-25,50,140,16,hx('F59A3C'),7); c.restore()
    if sweat>0:
      for q in(-1,1): g.el(q*95,-330+((t*120)%60),12,18,(.6,.85,1,sweat),4)
    c.restore()
    def tn(): g.rr(-260,-120,520,240,26,YE,10); g.tx('14.1°C',0,50,170,BK); g.tx('NYUNTAM, SAFDARJUNG',0,104,40,BK)
    pop(g,t,11.4,600,560,tn,-.03)
    def nm(): g.rr(-230,-60,460,120,22,RED,10); g.tx('+7.3°C ZYADA',0,24,70,WH,maxw=420)
    pop(g,t,12.5,600,800,nm,.03)
  fogbands(g,t,1-.6*E(t,8.0,9.0)); rain(g,t)
def kite(g,x,y,s,col,r):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
  g.po([(0,-80),(60,0),(0,90),(-60,0)],col,7); g.ln([(0,-80),(0,90)],(1,1,1,.7),4,False); g.ln([(-60,0),(60,0)],(1,1,1,.7),4,False)
  g.ln([(0,90),(20,130),(-15,170),(10,210)],col,8,False); c.restore()
def s_train(g,t):
  c=g.c; g.rc(0,0,W,H,hx('8FD6F2')); g.el(880,420,80,80,hx('FFE36B'),0)
  kc=[RED,YE,hx('19A65A'),hx('3E7CC9'),hx('F48C9A'),OR]
  for i in range(7):
    r=random.Random(i+5); kx=80+i*150+30*math.sin(t*1.5+i); ky=380+r.random()*260+20*math.sin(t*2+i)
    kite(g,kx,ky,.7,kc[i%6],.2*math.sin(t*2+i))
  g.rc(0,1100,W,300,hx('9BCB6B')); g.rc(0,1250,W,30,hx('7A6A5A')); g.ln([(-10,1240),(1100,1240)],hx('8A8F99'),8,False)
  arr=out(t,14.8,15.9); X0=1150-arr*1000-E(t,22.2,23.3)*2000
  # many coaches; joke: monkey on the roof flying a kite that lifts the last coach a little
  c.save(); c.translate(X0,1225)
  g.po([(0,-170),(-150,-170),(-230,-50),(-230,20),(0,20)],WH,8); g.po([(-55,-160),(-130,-160),(-188,-80),(-55,-80)],hx('1C2A44'),6); g.rc(-226,-20,226,22,RED)
  c.restore()
  for k in range(4):
    lift=E(t,20.6,21.3)*40*(k==3)*(1+.2*math.sin(t*8))
    coach(g,X0+10+k*390,1225-lift,[['c','d','m'],['d','m','x'],['m','c','d'],['x','d','c']][k],t)
  mx=X0+300; monkey(g,mx,985+6*math.sin(t*7),.42,t,(-80,-40),(110,-160),'g',False,(.5,-.8),True)
  g.ln([(mx+46,920),(mx+200,700),(mx+300,560)],(1,1,1,.8),3,False); kite(g,mx+300,520+20*math.sin(t*3),1.0,RED,.2)
  def rly(): g.rr(-330,-70,660,140,22,hx('12161C'),10); g.tx('SOUTH CENTRAL RAILWAY',0,28,62,WH,maxw=610)
  pop(g,t,17.9,540,700,rly,0,19.9)
  def big(): g.rr(-300,-140,600,280,26,YE,10); g.tx('115',0,60,220,BK); g.tx('SPECIAL TRAINEIN',0,118,48,BK)
  pop(g,t,19.95,540,700,big,-.02,21.7)
  def dt(): g.rr(-320,-110,640,220,26,WH,10); g.tx('5 - 22 JAN',0,30,140,RED,maxw=600); g.tx('SANKRANTI SPECIAL',0,90,42,BK)
  pop(g,t,21.75,540,700,dt,.02)
  if t<17.9:
    def sk(): g.rr(-280,-70,560,140,22,hx('12161C'),10); g.tx('SANKRANTI RUSH',0,28,72,YE,maxw=520)
    pop(g,t,15.8,540,780,sk,.02)
def board(g,x,y,lab,v,col):
  g.rr(x-220,y-110,440,220,22,hx('12161C'),8); g.tx(lab,x,y-45,50,col,maxw=400); g.tx(str(v),x,y+80,140,YE)
def s_crick(g,t):
  c=g.c; g.rc(0,0,W,H,hx('0E1A3A'))
  for x in(80,1000):
    g.rc(x-8,330,16,300,hx('5E6B7A')); g.rr(x-70,300,140,60,10,hx('FFF6C8'),6)
  g.el(540,1200,760,420,hx('3FA34D'),8); g.rr(440,960,200,420,10,hx('D9C38A'),0)
  # two scoreboards: Jharkhand 388 fixed, Hyderabad counter climbs (only real values shown: 0 -> 388 shown once complete)
  if t>26.85:
    board(g,290,610,'JHARKHAND',388,WH)
  if t>28.3:
    hv=388 if t>29.7 else None
    g.rr(570,500,440,220,22,hx('12161C'),8); g.tx('HYDERABAD',790,565,50,WH,maxw=400)
    if hv: g.tx('388',790,690,140,YE)
    else:
      for k in range(3): g.el(730+k*60,650,14,14,(1,1,1,.4+.6*(int(t*6)%3==k)),0)
  if 29.7<t<30.75:
    k=back(t,29.7,30.0); c.save(); c.translate(540,610); c.scale(k,k); g.el(0,0,60,60,RED,8); g.tx('=',0,34,100,WH); c.restore()
  # balance scale joke: two run-piles on a scale, wobbling, then perfectly level at the tie
  bal=0 if t>29.7 else .25*math.sin(t*3)
  if 26.85<t<31.8:
    c.save(); c.translate(800,880); c.scale(.7,.7); g.rc(-10,0,20,200,hx('8A8F99')); g.el(0,0,20,20,YE,6); c.rotate(bal)
    g.ln([(-250,0),(250,0)],hx('C9A227'),14)
    for q,lab in((-1,'J'),(1,'H')):
      x=q*250; g.ln([(x,0),(x-60,110)],WH,3,False); g.ln([(x,0),(x+60,110)],WH,3,False); g.rr(x-90,110,180,30,10,hx('C9A227'),6)
      if q<0 or t>28.3: g.el(x,85,60,40,RED,6); g.tx(lab,x,100,40,WH)
    c.restore()
  # super over: cat batter hits, dog bowler
  sw=E(t,32.0,32.25) if t>31.8 else 0
  batter(g,470,1150,t,sw if t<33.3 else .2*abs(math.sin(t*3)))
  if t>31.8:
    run=E(t,31.8,32.0); doghead(g,L(1180,840,run),980,.5,t,False,-.8,0,.1*math.sin(t*12))
    if t>32.25:
      u=min(1,(t-32.25)/.9); bx,by=L(600,1100,u),1060-800*math.sin(u*pi*.6); g.el(bx,by,16,16,RED,5)
  for i in range(26):
    g.el(40+i*40,760+10*math.sin(t*8+i)*(t>32.6),15,15,[RED,YE,WH,hx('3E7CC9'),hx('19A65A')][i%5],0)
  g.rc(0,780,W,30,hx('22305A'))
  def vh(): g.rr(-330,-70,660,140,22,WH,10); g.tx('VIJAY HAZARE TROPHY',0,28,72,RED,maxw=610)
  pop(g,t,24.45,540,600,vh,.02,26.85)
  def tie(): g.rr(-260,-90,520,180,24,RED,10); g.tx('MATCH TIE!',0,36,110,WH,maxw=480)
  pop(g,t,30.75,540,395,tie,-.03,31.8)
  def so(): g.rr(-330,-80,660,160,24,hx('19A65A'),10); g.tx('SUPER OVER:',0,-10,56,WH); g.tx('HYDERABAD JEETA',0,56,66,YE,maxw=600)
  pop(g,t,32.6,540,395,so,.02)
  if 31.8<t<32.6:
    def s2(): g.rr(-230,-60,460,120,22,hx('12161C'),10); g.tx('SUPER OVER',0,26,80,YE)
    pop(g,t,31.85,540,395,s2,0)
SC=[(0,2.55,lambda g,t:desk(g,t,0,['AAJ KI','3 BADI KHABREIN'])),(2.55,14.65,s_delhi),(14.65,23.35,s_train),(23.35,34.0,s_crick),(34.0,99,lambda g,t:desk(g,t,34.0,['KAL PHIR','MILTE HAIN']))]
CAP=[(0,1.4,'AAJ KI 3 BADI KHABREIN'),(1.4,2.55,'30 SECOND MEIN'),(2.55,3.75,'NUMBER TEEN'),(3.75,5.3,'DELHI: SUBAH BAARISH'),(5.3,6.95,'AUR GHANA KOHRA'),(6.95,8.45,'KAI FLIGHTS LATE'),(8.45,11.4,'SAFDARJUNG KA NYUNTAM'),(11.4,12.5,'14.1°C'),(12.5,14.65,'SAAMANYA SE 7.3° ZYADA'),
(14.65,15.75,'NUMBER DO'),(15.75,17.9,'SANKRANTI PAR GHAR?'),(17.9,19.9,'SOUTH CENTRAL RAILWAY'),(19.9,21.65,'115 SPECIAL TRAINEIN'),(21.65,23.35,'5 SE 22 JANUARY TAK'),
(23.35,24.45,'NUMBER EK'),(24.45,26.85,'VIJAY HAZARE TROPHY'),(26.85,28.3,'JHARKHAND: 388 RUN'),(28.3,30.7,'HYDERABAD: BHI 388!'),(30.7,31.8,'MATCH TIE!'),(31.8,34.0,'SUPER OVER: HYDERABAD JEETA'),
(34.0,35.0,'AISI HI KHABRON KE LIYE'),(35.0,99,'FOLLOW KAR LO')]
SRC=[(2.55,14.65,'Source: Millennium Post, Revoi, ITDC India'),(14.65,23.35,'Source: The Hans India, Oneindia Telugu'),(23.35,34.0,'Source: Rajasthan Royals, NewsDive, Indian Opinion')]
NUM=[(2.55,14.65,3),(14.65,23.35,2),(23.35,34.0,1)]
TICKER='PUNE T20: BHARAT 17 RUN SE JEETA, SERIES 3-0   •   DELHI KA AQI 326, "VERY POOR"   •   JHARKHAND: UTKARSH SINGH 150, KUMAR KUSHAGRA 127   •   HYDERABAD: ABHIRATH REDDY 120, AMAN RAO 105   •   '

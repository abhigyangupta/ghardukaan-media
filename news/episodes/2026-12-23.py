# Episode 2026-12-23. Copy this file for a new day and redraw the three scenes.
from engine import *
DATE='23 DEC 2026'
T=31.3
# voice file (relative to this file), start time
VOICE=[(f'../voice/2026-12-23/{f}.mp3',t) for f,t in (('h',.05),('a1',3.5),('a2',7.1),('b1',10.35),('b2',16.9),('c1',19.7),('c2',25.1),('d',28.65))]
SOURCES=['https://www.outlookindia.com/national/dense-fog-disrupts-delhi-flights-more-than-150-delayed-and-over-20-cancelled','https://www.freepressjournal.in/india/dense-fog-disrupts-flight-operations-at-delhi-airport-over-150-flights-delayed-20-cancelled-air-india-indigo-issue-advisories','https://eng.ruralvoice.in/international/el-ni%C3%B1o-peak-is-near-but-its-climate-impact-is-far-from-over-india-faces-above-normal-temperatures-in-early-2027-wmo.html','https://www.newsbytesapp.com/news/india/persistent-el-nino-brings-heat-and-flood-risks-to-india/tldr','https://www.deccanherald.com/sports/india-beat-sri-lanka-by-5-wickets-in-first-t20i-4264307','https://www.aljazeera.com/sports/2026/12/22/india-beat-sri-lanka-by-5-wickets-as-axar-abhishek-and-sooryavanshi-shine']
SFX=[(7.1,'ding',72),(8.75,'thud',85),(13.0,'slide',300,600,.4),(13.15,'ding',74),(13.51,'ding',77),(13.87,'ding',80),(14.4,'slide',260,900,1.7),(17.75,'thud',75),(20.9,'ding',72),(22.75,'thud',190),(22.85,'slide',600,1500,.6),(23.7,'win'),(26.95,'thud',150),(27.2,'thud',150),(27.45,'thud',150),(27.7,'thud',150)]
def cloud(g,x,y,s,a,col=(.93,.95,.97)):
  c=g.c; c.push_group()
  for d,e,r in((-230,20,90),(-120,-30,125),(20,-50,150),(160,-15,120),(270,25,85),(0,40,130)): g.el(x+d*s,y+e*s,r*1.35*s,r*s,col,0)
  c.pop_group_to_source(); c.paint_with_alpha(a)
def s_fog(g,t):
  c=g.c; g.rc(0,0,W,H,hx('A9B8C4')); g.rc(0,1130,W,800,hx('5E6A73')); 
  for i in range(5): g.rc(-60+i*260,1240,150,18,(1,1,1,.8))
  # plane
  c.save(); c.translate(0,5*math.sin(t*2)); 
  g.po([(700,700),(1010,420),(1130,420),(1000,760)],hx('E0232E'),9)
  c.new_path(); c.move_to(1150,690); c.line_to(420,690); c.curve_to(240,690,110,840,90,940); c.curve_to(100,1040,260,1070,420,1070); c.line_to(1150,1070); c.close_path(); g.fs(WH,10)
  g.rc(330,985,800,22,RED)
  g.rr(250,745,270,190,50,hx('27394D'),10)
  c.save(); c.rectangle(256,600,258,330); c.clip(); c.save(); c.translate(385,880); c.scale(.92,.92); cathead(g,0,0,'c' if t<7 else 's',t,math.sin(t*3),0); c.restore(); c.restore()
  g.rr(292,752,186,38,16,hx('16264F'),7); g.po([(272,790),(498,790),(470,806),(300,806)],BK,4); g.el(385,770,14,12,YE,3)
  for i in range(4): g.rr(610+i*125,800,72,100,34,hx('9CC9E8'),8)
  g.el(330,1120,42,42,BK,0); g.el(330,1120,18,18,hx('AAAAAA'),0); g.el(820,1120,48,48,BK,0); g.el(820,1120,20,20,hx('AAAAAA'),0); c.restore()
  th=.45+.4*E(t,7,8.6)
  for i,(x,y,s) in enumerate(((150,1130,1.2),(800,1180,1.35),(500,620,1.0),(950,900,1.1),(60,820,.95),(560,1000,1.05))):
    a=th*(.95 if i<2 else .75*E(t,3.6+i*.25,5.5+i*.25)+.0); cloud(g,x+70*math.sin(t*.5+i*2),y,s,a)
  g.rc(0,0,W,H,(.9,.93,.96,.38*E(t,7,8.8)))
  def board():
    g.rr(-450,-150,900,300,24,hx('12161C'),10); g.tx('DELHI AIRPORT',-410,-78,58,YE,'l')
    n=int(150*out(t,5.2,6.4)); g.tx(f'{n}+' if t>5.2 else '...',-410,110,170,WH,'l'); g.tx('FLIGHTS',30,30,72,WH,'l'); g.tx('DELAYED',30,115,82,hx('FF5A52') if int(t*4)%2 or t<5.4 else hx('8E2430'),'l')
  pop(g,t,3.5,540,480,board,0,7.0)
  def vis(): g.tx('PALAM VISIBILITY',0,-70,82,WH,ow=22); g.tx('50 METER',0,130,210,YE,ow=34)
  pop(g,t,8.75,540,480,vis,-.03)
  def bub():
    g.rr(-330,-70,660,130,60,WH,8); g.po([(-120,52),(-60,52),(-130,120)],WH,8); g.rc(-125,40,70,16,WH); g.tx('KUCH DIKH RAHA HAI?',0,26,68,BK)
  pop(g,t,7.1,500,590,bub,0,8.7)
def s_heat(g,t):
  c=g.c; k=E(t,13.0,13.6); n=E(t,16.8,17.3)
  a,b=hx('9CCBEB'),hx('FFB347'); g.rc(0,0,W,H,tuple(L(a[i],b[i],k) for i in range(3)))
  if k>0:
    c.save(); c.translate(880,440+(1-k)*-500); c.scale(.85,.85); c.rotate(t*.4)
    for i in range(12): c.rotate(pi/6); g.po([(120,-26),(215,0),(120,26)],hx('FFE36B'),7)
    g.el(0,0,112,112,hx('FFD12E'),9); c.restore()
  rnd=random.Random(3)
  if k<1:
    for i in range(45): X=rnd.random()*W;Y=(rnd.random()*1500+t*(120+rnd.random()*120))%1500; g.el(X+20*math.sin(t+i),Y,9,9,(1,1,1,.9*(1-k)),0)
  e=hx('FFFFFF'),hx('E8C27A'); g.el(540,1480,900,330,tuple(L(e[0][i],e[1][i],k) for i in range(3)),9)
  sh=math.sin(t*45)*5*(1-k); X=400
  g.el(X,1230,190,230,DOG); g.el(X,1260,110,170,CRM,0)
  doghead(g,X+sh,840,1.35,t,False,.4,.1 if k<1 else -.2,.03*math.sin(t*3))
  if k<.5:
    g.rr(X-190,985,380,90,42,RED,9); g.rr(X+70,1040,86,210,20,RED,9)
    for i in range(4): g.rc(X-130+i*85,992,26,76,YE)
    c.save(); c.translate(X+330,1120); g.rr(-60,-60,120,130,16,hx('C98A4B'),9); g.el(0,-60,60,18,hx('8A4F20'),7)
    for q in(-22,22):
      c.new_path(); [c.line_to(q+10*math.sin(j*.6+t*6),-95-j*7) for j in range(16)]; c.set_source_rgba(1,1,1,.9); c.set_line_width(9); c.stroke()
    c.restore(); g.tx('CHAI',X+330,1150,42,WH)
  else:
    g.rr(X-30,955,60,86+8*math.sin(t*14),28,hx('F48C9A'),8)
    for i in range(3): y=(t*1.1+i*.33)%1; g.el(X+(-175,170,215)[i],720+y*260,13,19,hx('6EC6FF'),5)
  def th():
    g.rr(-48,-330,96,560,48,WH,10); h=70+380*E(t,14.3,16.3); g.rc(-17,205-h,34,h,RED); g.el(0,245,86,86,RED,10)
    for i in range(6): g.ln([(52,-240+i*70),(82,-240+i*70)],BK,8,False)
  pop(g,t,13.5,890,930,th)
  for i,m in enumerate(('JAN','FEB','MAR')):
    def cal(m=m): g.rr(-105,-100,210,200,18,WH,9); g.rr(-105,-100,210,58,18,RED,9); g.tx(m,0,72,96,BK)
    pop(g,t,13.15+i*.36,140+i*222,440,cal,(-.05,.03,-.03)[i],16.85)
  if n>0:
    y=1500-n*330
    for q,cl_ in((0,hx('FF7A3C')),(60,hx('E0452E'))):
      c.new_path(); c.move_to(-20,H); [c.line_to(x,y+q+22*math.sin(x*.012+t*3+q)) for x in range(-20,1110,20)]; c.line_to(1110,H); c.close_path(); g.fs(cl_,9)
    g.tx('PRASHANT MAHASAGAR KA PAANI GARAM',540,1335,56,WH,ow=14)
  def el(): g.tx('EL NIÑO',0,60,220,YE,ow=34)
  pop(g,t,17.75,385,500,el,-.05)
def s_cri(g,t):
  c=g.c; g.rc(0,0,W,H,hx('101B45'))
  for x in(110,970):
    g.rc(x-8,330,16,500,hx('56628F')); g.po([(x,360),(x-260,1100),(x+260,1100)],(1,1,.8,.10),0); g.rr(x-85,300,170,90,12,hx('FFF6C8'),8)
  rnd=random.Random(5); cs=[RED,YE,WH,hx('FF8A2B'),hx('3E7CC9'),hx('19A65A')]
  g.rc(0,760,W,260,hx('22306B'))
  for i in range(170):
    x=rnd.random()*W;r=int(rnd.random()*5); g.el(x,790+r*46+(-9*abs(math.sin(t*8+i)) if t>22.6 else 0),17,17,cs[i%6],0)
  g.rc(0,1010,W,900,hx('3FA34D')); g.el(540,1330,620,130,hx('D9B77A'),8)
  if t<25.0:
    hit=22.75
    for i in range(3): g.rr(230+i*36,1010,17,230,6,hx('F4DDA8'),6)
    sw=E(t,hit-.18,hit+.12); wu=E(t,21.6,22.4)
    mx,my,s=430,1010,1.0
    h=(L(120,L(70,170,sw),wu),L(60,L(-20,-20,sw),wu)); ang=L(.25,L(-.9,-2.6+1.0,0),0); ang=L(L(.35,2.4,wu),-1.0,sw)
    c.save(); c.translate(mx+h[0],my+h[1]); c.rotate(-ang); g.ln([(0,0),(0,80)],BK,20,False); g.rr(-34,70,68,240,22,hx('EBC88B'),9); c.restore()
    monkey(g,mx,my,s,t,(h[0]-25,h[1]+20),h,'g' if t>hit else 'n',False,(.8,.0))
    # helmet + jersey stripe
    c.new_path(); c.arc(mx,my-120,138,pi,0); c.close_path(); g.fs(hx('1F6FD6'),9); g.rr(mx+20,my-138,175,30,14,hx('1F6FD6'),8)
    g.rr(mx-72,my+75,144,100,30,hx('1F6FD6'),8); g.tx('IND',mx,my+148,60,hx('FF9A3C'))
    if 21.7<t<hit: q=(t-21.7)/(hit-21.7); g.el(L(1150,640,q),L(900,1010,q)+130*math.sin(q*pi)*.5,24,24,RED,7)
    elif hit<=t<24: 
      q=(t-hit)/1.1; X,Y=640+q*330,1010-q*900
      for j in range(1,6): g.el(X-j*20,Y+j*54,18-2*j,18-2*j,(1,1,1,.5),0)
      g.el(X,Y,26,26,RED,7)
    def sb():
      g.rr(-460,-140,920,280,24,hx('12161C'),10); g.tx('SRI LANKA',-420,-35,76,WH,'l'); g.tx('168/8',400-150,-35,84,WH)
      g.tx('INDIA',-420,95,96,hx('6EC6FF'),'l')
      if t>23.7: g.tx('5 WICKET SE JEET',190,90,76,YE,maxw=500)
      else: g.tx('TARGET 169',215,90,72,WH)
    pop(g,t,20.9,540,500,sb)
    if t>23.7:
      for i in range(60): r=random.Random(i); x=r.random()*W; y=((t-23.7)*(500+r.random()*500)+r.random()*-700); g.rc(x+30*math.sin(t*5+i),y,20,30,cs[i%6]) if y>0 else 0
  else:
    fl=[26.95,27.2,27.45,27.7]
    for i in range(4):
      x=190+i*233; f=t-fl[i]
      for j in range(3):
        c.save(); q=out(t,fl[i],fl[i]+.4) if f>0 else 0; c.translate(x-36+j*36,1240-q*30); c.rotate((j-1)*.55*q); g.rr(-9,-240,18,240,6,hx('F4DDA8'),6); c.restore()
      if f>0:
        u=cl(f/.7); 
        for d in(-1,1): c.save(); c.translate(x+d*(20+70*u),980-170*math.sin(u*pi*.8)); c.rotate(d*u*6); g.rr(-22,-7,44,14,5,RED,5); c.restore()
        def o(): g.tx('OUT!',0,30,100,YE,ow=22)
        pop(g,t,fl[i],x,905,o,(-.1,.08)[i%2])
    if t>26.6 and t<27.9: g.el(L(-60,1000,(t-26.7)/1.05),1130,26,26,RED,7)
    def cd():
      g.rr(-460,-215,920,430,28,WH,10); g.rr(-460,-215,920,130,28,hx('1F6FD6'),10); g.tx('AXAR PATEL',0,-115,96,WH)
      w=min(4,sum(t>q for q in fl)); g.tx('4/26' if w==4 else (f'{w} WICKET' if w else '...'),0,120,220 if w==4 else 150,RED); g.tx('T20I MEIN KARIYAR KA BEST',0,190,50,BK)
    pop(g,t,25.05,540,565,cd)
SC=[(0,3.4,lambda g,t:desk(g,t,0,['AAJ KI','3 BADI KHABREIN'])),(3.4,10.2,s_fog),(10.2,19.6,s_heat),(19.6,28.5,s_cri),(28.5,99,lambda g,t:desk(g,t,28.5,['KAL PHIR','MILTE HAIN']))]
CAP=[(0,2.1,'AAJ KI 3 BADI KHABREIN'),(2.1,3.4,'30 SECOND MEIN'),(3.4,5.15,'DELHI MEIN GHANA KOHRA'),(5.15,7.05,'150+ FLIGHTS LATE'),(7.05,8.8,'PALAM PAR VISIBILITY'),(8.8,10.2,'SIRF 50 METER'),
(10.2,11.35,'NUMBER DO'),(11.35,13.05,'THAND KA MAZA ABHI LE LO'),(13.05,14.65,'JANUARY SE MARCH'),(14.65,16.8,'ZYADA GARMI KA ANUMAAN'),(16.8,19.6,'VAJAH: TAAQATVAR EL NIÑO'),
(19.6,20.95,'NUMBER EK'),(20.95,22.8,'RAJKOT MEIN BHARAT NE'),(22.8,25.05,'SRI LANKA KO HARAYA'),(25.05,26.3,'AXAR PATEL'),(26.3,28.5,'26 RUN DEKAR 4 WICKET'),(28.5,29.95,'KAL KI KHABRON KE LIYE'),(29.95,99,'FOLLOW KAR LO')]
SRC=[(3.4,10.2,'Source: Flightradar24, via Outlook'),(10.2,19.6,'Source: WMO (UN weather agency)'),(19.6,28.5,'Source: PTI')]
NUM=[(3.4,10.2,3),(10.2,19.6,2),(19.6,28.5,1)]
TICKER='DELHI KA AQI 319, "VERY POOR"   •   AAJ KISAN DIWAS HAI   •   T20 SERIES MEIN BHARAT 1-0 SE AAGE   •   NITI VALLEY MEIN MINUS 16°C   •   '

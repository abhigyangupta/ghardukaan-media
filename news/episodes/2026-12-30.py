# Episode 2026-12-30 (two stories). Copy this file for a new day and redraw the scenes.
from engine import *
DATE='30 DEC 2026'
T=34.85
VOICE=[(f'../voice/2026-12-30/{f}.mp3',t) for f,t in (('h',.05),('b1',2.53),('b2',11.85),('c1',18.07),('c2',26.04),('d',32.72))]
SOURCES=['https://www.devdiscourse.com/article/headlines/4026552-shimla-administration-gears-up-for-new-years-rush-dc-appeals-to-residents-to-avoid-using-private-vehicles','https://inshorts.com/en/news/shimla-dc-urges-residents-to-avoid-private-vehicles-for-new-year-1798535285693','https://www.newshubonline.com/from-jaisalmer-fort-to-shimla-and-manali-tourist-spots-packed-with-visitors-ahead-of-new-year/','https://chessbase.in/news/fide-world-blitz-championship-2026-day-1-report','https://www.indiasportshub.com/articles/arjun-erigaisi-fourth-praggnanandhaa-sixth-as-hans-niemann-takes-day-1-lead-at-world-blitz-championship-2026','https://www.nationpress.com/sports/pragg-stuns-carlsen-at-world-blitz','https://www.southmatters.com/sports/world-blitz-championship-2026-praggnanandhaa-carlsen-final-day/']
SFX=[(3.3,'slide',300,600,.6),(4.2,'thud',80),(6.1,'ding',72),(7.5,'ding',79),(8.9,'thud',100),(8.95,'ding',84),(10.4,'slide',600,300,.8),
(12.0,'ding',76),(12.3,'ding',79),(12.6,'ding',83),(14.2,'ding',72),(15.9,'thud',90),(16.6,'slide',300,900,.8),(17.4,'ding',88),
(19.0,'ding',79),(21.8,'thud',110),(22.6,'thud',70),(23.9,'win'),(26.1,'ding',76),(27.4,'ding',84),(28.7,'win'),(30.3,'ding',88),(31.5,'slide',400,1200,.7)]
CARC=[hx('E0232E'),hx('3E7CC9'),hx('19A65A'),hx('F59A3C'),hx('8E44AD'),WH]
def car(g,x,y,s,col,t,who=None):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  g.rr(-120,-70,240,70,22,col,7); g.rr(-75,-125,150,62,20,col,7); g.rr(-62,-115,124,44,12,hx('BFE6F5'),5)
  if who=='dog': doghead(g,0,-92,.18,t,False,.5,0,0)
  elif who=='cat': c.save(); c.translate(0,-90); c.scale(.22,.22); cathead(g,0,0,'s',t,.5,0); c.restore()
  for q in(-70,70): g.el(q,0,28,28,hx('2A2A2A'),6); g.el(q,0,10,10,hx('8A8F99'),0)
  g.el(116,-45,10,8,YE,4)
  c.restore()
def hills(g,t):
  c=g.c; g.rc(0,0,W,H,hx('9CC9E8'))
  c.new_path(); c.move_to(0,820); c.curve_to(250,520,450,560,600,700); c.curve_to(760,540,950,520,1080,640); c.line_to(1080,1400); c.line_to(0,1400); c.close_path(); g.fs(hx('3F7D5A'),8)
  c.new_path(); c.move_to(0,980); c.curve_to(300,800,700,860,1080,900); c.line_to(1080,1400); c.line_to(0,1400); c.close_path(); g.fs(hx('5E9E6E'),8)
  for x,y,w,h,col in((90,760,110,90,'F0B98D'),(240,690,120,110,'E8A27C'),(400,740,100,80,'D96C5A'),(640,690,120,100,'F0B98D'),(820,640,110,110,'E8A27C'),(960,700,90,80,'D96C5A')):
    g.rc(x,y,w,h,hx(col)); g.po([(x-12,y),(x+w/2,y-55),(x+w+12,y)],hx('7A3E2E'),6); g.rc(x+w/2-15,y+h-40,30,40,hx('6B4A2B'))
  for i in range(16):
    r=random.Random(i); x=(r.random()*1100); y=(r.random()*900+t*90)%1000+300
    g.el(x,y,9,9,(1,1,1,.9),0)
def road(g,t):
  g.rc(0,1060,W,330,hx('5B6070'))
  for i in range(10): g.rc(i*140-((t*30)%140),1215,70,14,(1,1,1,.7))
def walker(g,x,y,t):
  c=g.c; c.save(); c.translate(x,y); c.scale(.6,.6); sw=math.sin(t*14)*30
  g.ln([(-80,-60),(-170,-90),(-190,-170)],OR,26)
  for i,a in enumerate((-55,-25,35,65)): q=sw if i%2 else -sw; g.ln([(a,-40),(a+q,40)],OR,30); g.el(a+q,44,22,14,CRM)
  g.el(0,-70,110,62,OR); c.translate(95,-160+abs(sw)*.3); c.scale(.8,.8); cathead(g,0,0,'c',t,.6,0); c.restore()
def s_shimla(g,t):
  c=g.c; hills(g,t); road(g,t)
  if t<11.85:
    # endless queue of cars crawling in; monkey traffic cop on a box with whistle
    off=(t-2.5)*40
    for k in range(9):
      x=560-k*250+min(off,60)+8*math.sin(t*2+k)
      car(g,x,1180,1.0,CARC[k%6],t,'dog' if k==1 else ('cat' if k==4 else None))
    for k in range(5): car(g,1250+k*260-off*.6,1330,.9,CARC[(k+3)%6],t)
    # arch
    g.rr(700,840,40,360,10,hx('7A5A1E'),7); g.rr(1040,840,40,360,10,hx('7A5A1E'),7)
    g.rr(680,800,420,90,18,RED,8); g.tx('SHIMLA',890,868,64,WH)
    hop=abs(math.sin(t*5))*12
    g.rr(560,1000,150,70,10,hx('E9CDA8'),7)
    monkey(g,635,880-hop,.42,t,(-120,-120+40*math.sin(t*8)),(110,60),'o',False,(-.6,0),True)
    g.el(560,860-hop,14,10,hx('C0C0C0'),5)
    if t>4.2 and int(t*4)%2: g.tx('PEEP!',420,830-hop,58,YE,ow=12)
    def nb(): g.rr(-300,-70,600,140,22,hx('12161C'),10); g.tx('NAYE SAAL KI BHEED',0,28,70,YE,maxw=560)
    if t<8.84: pop(g,t,3.3,540,420,nb,.02)
    def d31(): g.rr(-150,-90,300,180,24,YE,10); g.tx('31 DEC',0,40,100,BK)
    if t<8.84: pop(g,t,7.5,830,640,d31,-.04)
    def num(): g.rr(-400,-150,800,300,28,YE,10); g.tx('8,000-10,000',0,40,150,BK,maxw=740); g.tx('TOURIST GAADIYAN (PRASHASAN)',0,115,38,BK,maxw=720)
    pop(g,t,8.84,540,520,num,-.02)
  else:
    # map of 7 sectors, then the cat walks past the jam faster than the cars
    if t<15.8:
      cx,cy,R=540,640,250; k=E(t,11.85,12.9)
      cols=[hx('E0232E'),hx('3E7CC9'),hx('19A65A'),hx('F59A3C'),hx('8E44AD'),hx('FFD12E'),hx('2BB3A3')]
      for i in range(7):
        a0=-pi/2+i*2*pi/7; a1=a0+2*pi/7*k
        c.new_path(); c.move_to(cx,cy); c.arc(cx,cy,R,a0,a1); c.close_path(); g.fs(cols[i],7)
        if k>.9:
          am=a0+pi/7; g.tx(str(i+1),cx+R*.65*math.cos(am),cy+R*.65*math.sin(am)+22,64,WH,ow=10)
      def sec(): g.rr(-260,-60,520,120,22,hx('12161C'),10); g.tx('7 SECTOR',0,28,82,YE)
      pop(g,t,12.0,540,330,sec,.02)
      for k2 in range(6): car(g,-100+k2*230+5*math.sin(t*3+k2),1200,.9,CARC[k2%6],t,'dog' if k2==2 else None)
      if t>14.11:
        def ap(): g.rr(-360,-60,720,120,22,WH,10); g.tx('APEEL: GAADI KAM CHALAO',0,26,62,BK,maxw=680)
        pop(g,t,14.11,540,980,ap,-.02)
    else:
      for k2 in range(6): car(g,-100+k2*230,1200,.9,CARC[k2%6],t,'dog' if k2==2 else None)
      # dog honks, stuck; cat strolls past on foot
      if t>16.0: g.tx('PEE PEE!',560,1020+4*math.sin(t*30),50,WH,ow=10)
      cx=L(-150,1250,E(t,16.3,18.0)); walker(g,cx,1300,t)
      def dn(): g.rr(-250,-130,500,260,26,YE,10); g.tx('3-4 DIN',0,40,140,BK); g.tx('PRIVATE GAADI KAM',0,105,40,BK)
      pop(g,t,15.9,540,560,dn,-.03)
      def sw(): g.rr(-200,-55,400,110,22,hx('19A65A'),10); g.tx('PAIDAL ZINDABAD',0,24,56,WH,maxw=370)
      pop(g,t,17.3,540,800,sw,.03)
def board(g,x,y,sz,t,shake=0):
  c=g.c; c.save(); c.translate(x,y)
  for i in range(8):
    for j in range(4):
      g.rc(-sz*4+i*sz,-sz*2+j*sz,sz,sz,hx('F0D9B5') if (i+j)%2 else hx('B58863'))
  c.restore()
def piece(g,x,y,s,col,kind,r=0):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
  g.po([(-40,0),(40,0),(28,-30),(-28,-30)],col,6); g.rr(-20,-110,40,85,10,col,6)
  if kind=='k': g.rc(-6,-150,12,40,col); g.rc(-20,-138,40,12,col); g.el(0,-115,26,16,col,6)
  else: g.el(0,-120,24,24,col,6)
  c.restore()
def trophy(g,x,y,s):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  g.rr(-70,60,140,40,8,hx('7A5A1E'),6); g.rr(-20,0,40,70,6,YE,6)
  c.new_path(); c.move_to(-90,-140); c.line_to(90,-140); c.curve_to(90,-20,40,10,0,10); c.curve_to(-40,10,-90,-20,-90,-140); c.close_path(); g.fs(YE,7)
  for q in(-1,1): c.new_path(); c.arc(q*95,-100,32,0,2*pi); c.set_source_rgba(*OL); c.set_line_width(10); c.stroke()
  c.restore()
def clock(g,x,y,s,t,run):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  g.rr(-220,-110,440,180,26,hx('2A2A2A'),8)
  for q in(-1,1):
    g.el(q*105,-20,80,80,WH,7); a=(t*6 if run==q else 1)*1.0
    g.ln([(q*105,-20),(q*105+60*math.sin(a),-20-60*math.cos(a))],RED,8,False)
    g.rr(q*105-25,-140,50,30,6,RED if run==q else hx('8A8F99'),6)
  c.restore()
def s_chess(g,t):
  c=g.c; g.rc(0,0,W,H,hx('0E1A3A'))
  c.save(); c.translate(540,700); c.rotate(t*.06)
  for i in range(16): c.rotate(pi/8); g.po([(0,0),(1600,-90),(1600,90)],(1,1,1,.04),0)
  c.restore()
  if t<26.04:
    g.rr(80,1060,920,260,20,hx('6B4A2B'),8); board(g,540,1120,70,t)
    win=t>22.6
    # monkey plays black very fast (blitz), dog plays white; dog's king topples
    clock(g,540,960,.55,t,-1 if (int(t*3)%2) else 1)
    monkey(g,230,880+(-20*abs(math.sin(t*7)) if win else 0),.55,t,(-120,40+30*math.sin(t*14)),(150,120+30*math.cos(t*14)),'g' if win else 'n',False,(.6,.4),True)
    doghead(g,850,900,.5,t,False,-.7,.3,L(0,1.2,E(t,23.0,23.5)) if win else .05*math.sin(t*4))
    if t>23.5:
      for i in range(3): a=t*4+i*2.1; g.tx('★',850+90*math.cos(a),770+25*math.sin(a),46,YE,font='DejaVu Sans',ow=8)
    fall=E(t,22.6,23.1)
    piece(g,470,1110 if not win else 1130,.8,WH,'k',L(0,-1.5,fall)); piece(g,620,1110,.8,BK,'k')
    piece(g,400,1180,.6,WH,'p'); piece(g,690,1180,.6,BK,'p')
    if t<21.72:
      def wb(): g.rr(-360,-120,720,240,26,YE,10); g.tx('WORLD BLITZ',0,-10,110,BK,maxw=660); g.tx('ISTANBUL',0,90,90,RED,maxw=660)
      pop(g,t,19.0,540,470,wb,-.02)
    else:
      def pg(): g.rr(-380,-120,760,240,26,WH,10); g.tx('PRAGGNANANDHAA',0,-15,92,BK,maxw=700); g.tx('NE CARLSEN KO HARAYA',0,80,64,RED,maxw=700)
      pop(g,t,21.8,540,470,pg,.02)
      def bl(): g.rr(-170,-45,340,90,18,hx('12161C'),8); g.tx('KAALE MOHRE SE',0,20,48,YE,maxw=310)
      pop(g,t,23.9,540,680,bl,0)
  else:
    # leaderboard after 13 rounds; Arjun's row at #4 glows
    rows=[('1','NIEMANN (USA)','10.5'),('2','GUREL (TUR)','10'),('3','XIONG (USA)','10'),('4','ARJUN ERIGAISI','9.5')]
    def hd(): g.rr(-300,-60,600,120,22,hx('12161C'),10); g.tx('13 ROUND KE BAAD',0,28,74,YE,maxw=560)
    pop(g,t,26.1,540,380,hd,0)
    for i,(p,nm,sc) in enumerate(rows):
      a=26.4+i*.25
      if t<a: continue
      k=out(t,a,a+.3); y=540+i*150; me=i==3
      c.save(); c.translate((1-k)*-900,0)
      if me and t>27.4: g.rr(70,y-70,940,135,22,YE,10)
      else: g.rr(70,y-70,940,135,22,WH,8)
      g.tx(p,140,y+30,90,RED); g.tx(nm,200,y+28,70,BK,'l',maxw=560); g.tx(sc,930,y+28,80,BK)
      c.restore()
    if 28.63<t<31.45:
      def big(): g.rr(-200,-110,400,220,26,hx('19A65A'),10); g.tx('9.5',0,50,170,WH); g.tx('ANK',0,98,36,WH)
      pop(g,t,28.7,800,1150,big,.03)
    if 30.25<t<31.45:
      def no4(): g.el(0,0,110,110,RED,10); g.tx('#4',0,40,110,WH)
      pop(g,t,30.3,260,1150,no4,-.05)
    if t<31.45: monkey(g,540,1180,.35,t,(-110,-150),(120,-150),'g',False,(0,0),False)
    if t>31.45:
      def fd(): g.rr(-320,-90,640,180,26,RED,10); g.tx('AAJ FINAL DAY',0,40,110,WH,maxw=590)
      pop(g,t,31.5,540,1180,fd,-.02)
SC=[(0,2.53,lambda g,t:desk(g,t,0,['AAJ KI','2 BADI KHABREIN'])),(2.53,18.07,s_shimla),(18.07,32.72,s_chess),(32.72,99,lambda g,t:desk(g,t,32.72,['KAL PHIR','MILTE HAIN']))]
CAP=[(0,1.4,'AAJ KI 2 BADI KHABREIN'),(1.4,2.53,'30 SECOND MEIN'),(2.53,3.25,'NUMBER DO'),(3.25,6.04,'SHIMLA MEIN NAYE SAAL KI BHEED'),(6.04,7.44,'PRASHASAN KE MUTABIK'),(7.44,8.84,'31 DECEMBER KO'),(8.84,11.85,'8-10 HAZAAR TOURIST GAADIYAN'),
(11.85,14.11,'SHEHAR 7 SECTOR MEIN BANTA'),(14.11,15.8,'LOCAL LOGON SE APEEL:'),(15.8,18.07,'3-4 DIN PRIVATE GAADI KAM'),
(18.07,18.81,'NUMBER EK'),(18.81,21.72,'ISTANBUL: WORLD BLITZ CHESS'),(21.72,23.8,'PEHLE DIN PRAGG NE'),(23.8,26.04,'CARLSEN KO HARAYA!'),(26.04,27.31,'13 ROUND KE BAAD'),(27.31,30.25,'ARJUN ERIGAISI 9.5 ANK'),(30.25,31.45,'CHAUTHE NUMBER PAR'),(31.45,32.72,'AAJ FINAL DAY'),
(32.72,33.7,'AISI HI KHABRON KE LIYE'),(33.7,99,'FOLLOW KAR LO')]
SRC=[(2.53,18.07,'Source: ANI, NewsHub Online'),(18.07,32.72,'Source: ChessBase India, IndiaSportsHub, NationPress')]
NUM=[(2.53,18.07,2),(18.07,32.72,1)]
TICKER='WORLD BLITZ: HANS NIEMANN (USA) 10.5/13 KE SAATH AAGE   •   PRAGGNANANDHAA 9 ANK, CHHATHE STHAN PAR   •   WOMEN: VAISHALI AUR HUMPY 7.5 ANK   •   AAJ 6 AUR ROUND, PHIR SEMI-FINAL AUR FINAL   •   '

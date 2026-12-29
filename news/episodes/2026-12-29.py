# Episode 2026-12-29 (three stories). Copy this file for a new day and redraw the scenes.
from engine import *
DATE='29 DEC 2026'
T=35.95
VOICE=[(f'../voice/2026-12-29/{f}.mp3',t) for f,t in (('h',.05),('a1',2.43),('a2',6.63),('b1',11.21),('b2',18.07),('c1',23.30),('c2',28.15),('d',33.89))]
SOURCES=['https://www.businesstoday.in/india/story/delhi-ncr-weather-imd-warns-of-cold-wave-snowfall-across-north-india-several-flights-61-trains-dealyed-576069-2026-12-29','https://thedailyjagran.com/india/news/delhi-several-long-route-trains-delayed-rescheduled-due-to-dense-fog-flights-disrupted-10341681','https://english.punjabkesari.com/india/delhi-braces-for-colder-days-as-temp-set-to-dip-fog-likely-to-persist-aqi-remains-in-moderate-category','https://www.theweek.in/news/india/2026/12/29/temperatures-drop-in-delhi-before-new-years-due-to-light-rain-winds-was-it-cloud-seeding-efforts-or-western-disturbance.html','https://www.etvbharat.com/en/bharat/new-year-2027-southern-railway-special-vande-bharat-trains-between-chennai-egmore-madurai-timings-stoppages-booking-details-enn26122901327','https://www.dtnext.in/news/chennai/new-year-special-vande-bharat-special-train-to-run-between-chennai-egmore-and-madurai-on-december-31','https://www.fide.com/fide-world-rapid-championship-2026-day-3-pranav-v-and-lei-tingjie-new-fide-world-rapid-champions/']
SFX=[(2.5,'thud',80),(3.5,'slide',300,150,1.0),(5.63,'ding',72),(6.9,'thud',100),(8.31,'slide',700,200,1.4),(9.75,'thud',90),(9.8,'ding',84),
(12.25,'ding',79),(13.0,'slide',300,1200,.7),(14.53,'ding',84),(15.94,'win'),(18.1,'ding',76),(19.71,'slide',400,900,.8),(20.4,'ding',88),(22.05,'ding',79),(22.4,'ding',83),(22.75,'ding',86),
(24.51,'win'),(25.6,'thud',110),(28.2,'ding',84),(29.72,'thud',90),(29.8,'ding',91),(31.07,'slide',300,900,.8),(32.0,'win')]
FOG=(.86,.88,.92)
def fogbands(g,t,k):
  for i in range(6):
    x=((t*(40+i*15)+i*300)%1700)-500; y=380+i*160
    g.el(x,y,520,90,(FOG[0],FOG[1],FOG[2],.6*k),0); g.el(x+700,y+40,480,80,(FOG[0],FOG[1],FOG[2],.5*k),0)
def engine_(g,x,y,s,t):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  g.rr(-260,-230,520,230,24,hx('C0392B'),8); g.rr(-200,-330,200,110,16,hx('A93226'),8); g.rr(-170,-310,140,70,10,hx('BFE6F5'),6)
  g.rc(-256,-120,512,20,YE)
  for q in(-180,0,180): g.el(q,10,46,46,hx('2A2A2A'),7); g.el(q,10,16,16,hx('8A8F99'),0)
  # headlight beam
  g.po([(260,-170),(760,-300),(760,-20)],(1,1,.7,.35),0); g.el(262,-170,26,26,YE,6)
  c.restore()
def snail(g,x,y,s,t):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  g.el(0,0,110,40,hx('9BCB6B')); g.el(-20,-70,70,70,hx('F59A3C'))
  c.new_path()
  for i in range(30): a=i*.5; r=60*i/30; c.line_to(-20+r*math.cos(a),-70+r*math.sin(a))
  c.set_source_rgba(*BK); c.set_line_width(5); c.stroke()
  for q in(60,85): g.ln([(q,-30),(q+10,-90)],hx('9BCB6B'),8,False); g.el(q+10,-95,10,10,BK,0)
  c.restore()
def blanket(g,x,y,w,h,col):
  g.rr(x-w/2,y-h/2,w,h,40,col,8)
  for k in range(3): g.ln([(x-w/2+30,y-h/2+40+k*h/4),(x+w/2-30,y-h/2+40+k*h/4)],(1,1,1,.4),6,False)
def s_fog(g,t):
  c=g.c; g.rc(0,0,W,H,hx('7E8C9E'))
  if t<8.25:
    for x,h in((0,300),(170,420),(330,260),(470,500),(640,330),(800,440),(950,280)):
      g.rc(x,1050-h,150,h+300,hx('5B6676'))
    g.rc(0,1000,W,400,hx('6A5F55'))
    for i in range(14): g.rc(i*90-((t*20)%90),1150,40,20,hx('8A6A4A'))
    g.ln([(-10,1140),(1100,1140)],hx('B0B5BD'),10,False); g.ln([(-10,1180),(1100,1180)],hx('B0B5BD'),10,False)
    # joke: the train crawls, a snail overtakes it
    tx=L(80,330,E(t,2.5,8.2)); engine_(g,tx,1120,.85,t)
    sx=L(-200,820,E(t,3.6,8.2)); snail(g,sx,1110,.9,t)
    fogbands(g,t,1)
    if t>6.9:
      k=back(t,6.9,7.2); c.save(); c.translate(sx+40,880); c.rotate(.08); c.scale(k,k); g.rr(-150,-50,300,100,20,WH,8); g.tx('BYE BYE!',0,24,60,BK); c.restore()
    def tl(): g.rr(-280,-75,560,150,24,RED,10); g.tx('KAI TRAINEIN LATE',0,28,74,WH,maxw=520)
    pop(g,t,5.63,540,560,tl,-.03)
    def dl(): g.rr(-280,-70,560,140,22,hx('12161C'),10); g.tx('DELHI: GHANA KOHRA',0,28,70,YE,maxw=520)
    pop(g,t,3.5,540,400,dl,.02)
  else:
    # thermometer drops; cat under blankets shivers, dog in muffler
    u=E(t,8.3,9.7)
    g.rr(110,440,120,600,60,WH,8); g.el(170,1040,85,85,hx('3E7CC9'),8)
    g.rc(150,500+u*380,40,560-u*380,hx('3E7CC9'))
    for k in range(7): g.ln([(230,500+k*80),(260,500+k*80)],BK,5,False)
    fogbands(g,t,.45)
    sh=6*math.sin(t*40)*(t>9.0)
    c.save(); c.translate(sh,0)
    blanket(g,560,1200,420,240,hx('E0232E')); blanket(g,560,1110,380,200,hx('19A65A')); blanket(g,560,1030,340,170,hx('3E7CC9'))
    c.save(); c.translate(560,880); c.scale(.8,.8); cathead(g,0,0,'s',t,0,-.3); c.restore()
    c.restore()
    doghead(g,900,1060,.55,t,False,-.8,-.2,.06*math.sin(t*30))
    g.rr(810,1120,180,46,18,hx('F59A3C'),7)
    for i in range(14):
      r=random.Random(i); x=(r.random()*1100)%1080; y=(r.random()*900+t*120)%950+330
      g.tx('*',x,y,50,(1,1,1,.8),font='DejaVu Sans')
    def tn(): g.rr(-280,-130,560,260,26,YE,10); g.tx('5-7°C',0,55,170,BK); g.tx('KAL RAAT KA NYUNTAM (IMD)',0,108,34,BK,maxw=520)
    pop(g,t,9.75,620,560,tn,-.03)
    def kl(): g.rr(-200,-60,400,120,22,hx('12161C'),10); g.tx('PAARA GIREGA',0,26,70,WH)
    if t<9.75: pop(g,t,8.31,620,560,kl,.02)
def vb(g,X,Y,t,n=4):
  c=g.c
  # generic white-blue express, nose on the right
  for k in range(n):
    x=X-k*400; g.rr(x-390,Y-200,390,200,18,WH,8); g.rc(x-386,Y-70,382,28,hx('1F4FA8'))
    for j in range(3):
      wx=x-360+j*120; g.rr(wx,Y-170,96,70,10,hx('1C2A44'),5)
      f=(k+j)%3; cc=c; cc.save(); cc.rectangle(wx+4,Y-166,88,62); cc.clip()
      if f==0: cc.translate(wx+48,Y-130); cc.scale(.3,.3); cathead(g,0,0,'c',t,0,0); g.po([(-30,-80),(30,-80),(0,-200)],YE,6)
      elif f==1: doghead(g,wx+48,Y-130,.24,t,False,0,0,0); g.po([(wx+38,Y-162),(wx+58,Y-162),(wx+48,Y-190)],PK,4)
      else: monkey(g,wx+48,Y-108,.2,t,(-60,60),(60,60),'g',False,(0,0),False)
      cc.restore()
    for q in(60,330): g.el(x-q,Y+18,26,26,hx('2A2A2A'),6)
  c.new_path(); c.move_to(X,Y-200); c.curve_to(X+170,Y-190,X+260,Y-60,X+260,Y); c.line_to(X,Y); c.close_path(); g.fs(WH,8)
  c.new_path(); c.move_to(X+20,Y-180); c.curve_to(X+130,Y-170,X+190,Y-110,X+205,Y-80); c.line_to(X+20,Y-80); c.close_path(); g.fs(hx('1C2A44'),5)
  g.po([(X,Y-70),(X+240,Y-70),(X+250,Y-42),(X,Y-42)],hx('1F4FA8'),0); g.el(X+235,Y-30,14,10,YE,4)
def firework(g,x,y,t,t0,col):
  if t<t0: return
  k=cl((t-t0)/.9);
  for i in range(12):
    a=i*pi/6; r=30+150*k; g.ln([(x+r*.6*math.cos(a),y+r*.6*math.sin(a)),(x+r*math.cos(a),y+r*math.sin(a))],(col[0],col[1],col[2],1-k*.7),8,False)
def s_vb(g,t):
  c=g.c; g.rc(0,0,W,H,hx('1B2550'))
  for i in range(40):
    r=random.Random(i); g.el(r.random()*W,300+r.random()*500,3,3,(1,1,1,.7),0)
  for j,(x,y,col) in enumerate(((200,450,YE),(850,420,PK),(560,330,hx('5FD38A')),(320,620,hx('8FD6F2')),(800,640,OR))):
    firework(g,x,y,(t-11.2)%2.2+11.2,11.4+j*.35,col)
  g.rc(0,1100,W,300,hx('4A5260')); g.rc(0,1240,W,30,hx('7A6A5A')); g.ln([(-10,1230),(1100,1230)],hx('8A8F99'),8,False)
  if t<18.0:
    X=L(-300,820,out(t,11.2,13.0))+ (E(t,16.6,17.95)*1400)
  else:
    X=L(-300,820,out(t,18.0,19.6))
  vb(g,X,1215,t)
  # monkey with party hat on platform; hat blows away as train arrives
  hb=E(t,12.4,13.2) if t<18 else 0
  mx=900; monkey(g,mx,960 if t<18 else -500,.5,t,(-110,-40),(120,-150),'g',False,(-.8,0),True)
  if t<18:
    c.save(); c.translate(L(mx,mx+400,hb),L(870,500,hb)); c.rotate(hb*4); g.po([(-40,0),(40,0),(0,-110)],YE,6); g.el(0,-112,14,14,RED,4); c.restore()
  if t<14.5:
    def dt(): g.rr(-260,-140,520,280,26,YE,10); g.tx('31 DEC',0,50,180,BK); g.tx('NAYE SAAL KI SPECIAL',0,112,40,BK)
    pop(g,t,12.25,540,560,dt,-.02)
  elif t<18.0:
    def rt(): g.rr(-380,-120,760,240,26,WH,10); g.tx('CHENNAI EGMORE',0,-15,78,RED,maxw=700); g.tx('→  MADURAI',0,80,78,BK,maxw=700)
    pop(g,t,14.53,540,520,rt,.02)
    def sv(): g.rr(-320,-60,640,120,22,hx('1F4FA8'),10); g.tx('SPECIAL VANDE BHARAT',0,26,64,WH,maxw=600)
    pop(g,t,15.94,540,760,sv,-.02)
  else:
    def a(): g.rr(-220,-100,440,200,24,WH,10); g.tx('CHALEGI',0,-30,40,BK); g.tx('6:00 AM',0,70,110,BK)
    pop(g,t,18.1,290,520,a,-.03)
    def b(): g.rr(-220,-100,440,200,24,YE,10); g.tx('MADURAI',0,-30,40,BK); g.tx('12:10 PM',0,70,110,BK,maxw=400)
    pop(g,t,19.71,790,520,b,.03)
    for i,(nm,tt) in enumerate((('TAMBARAM',22.05),('TIRUCHY',22.4),('DINDIGUL',22.75))):
      def st(nm=nm): g.rr(-150,-45,300,90,18,hx('12161C'),8); g.tx(nm,0,20,54,YE,maxw=270)
      pop(g,t,tt,200+i*340,770,st,0)
    if t>22.0:
      g.tx('SIRF 3 STOP',540,900,70,WH,ow=16)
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
def s_chess(g,t):
  c=g.c; g.rc(0,0,W,H,hx('0E1A3A'))
  c.save(); c.translate(540,700); c.rotate(t*.06)
  for i in range(16): c.rotate(pi/8); g.po([(0,0),(1600,-90),(1600,90)],(1,1,1,.04),0)
  c.restore()
  g.rr(80,1060,920,260,20,hx('6B4A2B'),8)
  board(g,540,1120,70,t)
  # cat (champion) left, dog (opponent) right; dog's king topples, dog faints
  win=t>25.6
  c.save(); c.translate(250,960+(-25*abs(math.sin(t*6)) if t>24.5 else 0)); cathead(g,0,0,'c' if win else 'n',t,.4,0)
  if t>24.5:
    k=back(t,24.5,24.8); c.save(); c.translate(0,-100); c.scale(k,k); g.po([(-70,0),(-80,-80),(-40,-40),(0,-95),(40,-40),(80,-80),(70,0)],YE,7); c.restore()
  c.restore()
  fall=E(t,25.6,26.1)
  doghead(g,840,930,.5,t,False,-.8,0,L(0,1.3,E(t,26.4,26.9)) if win else .05*math.sin(t*4))
  if t>26.9:
    for i in range(3): a=t*4+i*2.1; g.tx('★',840+90*math.cos(a),800+25*math.sin(a),46,YE,font='DejaVu Sans',ow=8)
  piece(g,470,1110,.8,WH,'k'); piece(g,620,1110 if not win else 1130,.8,BK,'k',L(0,1.5,fall))
  piece(g,400,1180,.6,WH,'p'); piece(g,690,1180,.6,BK,'p')
  if t<28.1:
    def wr(): g.rr(-360,-120,720,240,26,YE,10); g.tx('WORLD RAPID',0,-10,100,BK,maxw=660); g.tx('CHAMPION',0,90,100,RED,maxw=660)
    pop(g,t,24.51,540,470,wr,-.02)
    def ag(): g.rr(-200,-55,400,110,22,WH,10); g.tx('PRANAV, 20 SAAL',0,24,60,BK,maxw=370)
    pop(g,t,25.2,540,700,ag,.03)
  else:
    trophy(g,540,800+8*math.sin(t*3),.9)
    def sc(): g.rr(-250,-110,500,220,26,YE,10); g.tx('10/13',0,50,160,BK); g.tx('POINT',0,98,36,BK)
    pop(g,t,28.2,290,450,sc,-.03)
    def hr(): g.rr(-220,-110,440,220,26,hx('19A65A'),10); g.tx('0',0,50,160,WH); g.tx('HAAR',0,98,36,WH)
    pop(g,t,29.72,790,450,hr,.03)
    if t>31.07:
      def an(): g.rr(-360,-60,720,120,22,hx('12161C'),10); g.tx('ANAND (2017) KE BAAD',0,26,66,YE,maxw=680)
      pop(g,t,31.07,540,640,an,0)
  for i in range(26):
    if t>32.0: g.el(40+i*40,330+((t-32)*500+i*37)%700,12,12,[RED,YE,WH,hx('3E7CC9'),hx('19A65A')][i%5],0)
SC=[(0,2.43,lambda g,t:desk(g,t,0,['AAJ KI','3 BADI KHABREIN'])),(2.43,11.15,s_fog),(11.15,23.24,s_vb),(23.24,33.83,s_chess),(33.83,99,lambda g,t:desk(g,t,33.83,['KAL PHIR','MILTE HAIN']))]
CAP=[(0,1.4,'AAJ KI 3 BADI KHABREIN'),(1.4,2.43,'30 SECOND MEIN'),(2.43,3.5,'NUMBER TEEN'),(3.5,5.6,'DELHI MEIN GHANA KOHRA'),(5.6,6.6,'KAI TRAINEIN LATE'),(6.6,8.3,'MAUSAM VIBHAG:'),(8.3,9.75,'KAL RAAT PAARA GIREGA'),(9.75,11.15,'NYUNTAM 5 SE 7°C'),
(11.15,12.2,'NUMBER DO'),(12.2,14.5,'NAYE SAAL PAR 31 DEC KO'),(14.5,15.9,'CHENNAI EGMORE → MADURAI'),(15.9,18.0,'SPECIAL VANDE BHARAT'),(18.0,19.7,'SUBAH 6 BAJE RAWANA'),(19.7,22.0,'12:10 PAR MADURAI'),(22.0,23.24,'BEECH MEIN SIRF 3 STOP'),
(23.24,24.5,'NUMBER EK'),(24.5,26.3,'PRANAV VENKATESH, 20'),(26.3,28.1,'WORLD RAPID CHESS CHAMPION'),(28.1,29.7,'13 ROUND, 10 POINT'),(29.7,31.0,'EK BHI HAAR NAHIN'),(31.0,33.83,'ANAND KE BAAD DOOSRE BHARATIYA'),
(33.83,34.8,'AISI HI KHABRON KE LIYE'),(34.8,99,'FOLLOW KAR LO')]
SRC=[(2.43,11.15,'Source: Business Today, Daily Jagran, IANS, The Week'),(11.15,23.24,'Source: ETV Bharat, DT Next'),(23.24,33.83,'Source: FIDE')]
NUM=[(2.43,11.15,3),(11.15,23.24,2),(23.24,33.83,1)]
TICKER='WOMEN\'S WORLD RAPID: LEI TINGJIE (CHINA) CHAMPION   •   CARLSEN DOOSRE STHAN PAR   •   AAJ SE ISTANBUL MEIN WORLD BLITZ SHURU   •   31 DEC KO TIRUNELVELI-TAMBARAM SPECIAL BHI   •   '

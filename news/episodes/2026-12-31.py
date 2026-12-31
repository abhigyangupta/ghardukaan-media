# Episode 2026-12-31 (three stories). Copy this file for a new day and redraw the scenes.
from engine import *
DATE='31 DEC 2026'
T=35.95
VOICE=[(f'../voice/2026-12-31/{f}.mp3',t) for f,t in (('h',.05),('a1',2.86),('a2',8.12),('b1',12.27),('b2',16.69),('c1',22.71),('c2',27.53),('d',33.55))]
SOURCES=['https://www.timesindian.com/sports-news/world-blitz-chess-2026-carlsen-wins-title-arjun-6th-humpy-7th','https://envisionchessacademy.com/blog/fide-world-blitz-championship-2026','https://www.etvbharat.com/en/state/new-year-celebrations-bangalore-metro-to-extend-services-on-december-31-enn26122905627','https://newsd.in/bengaluru-metro-new-year-2027-timings-check-last-train-schedule-for-all-four-lines/','https://www.oneindia.com/bengaluru/bengaluru-new-year-2027-metro-timings-extended-on-december-31-mg-road-station-to-remain-closed-8303261.html','https://www.wionews.com/india-news/north-india-braces-for-more-cold-wave-conditions-as-dense-fog-persists-on-new-year-s-eve-1798686049390','https://news24online.com/india/cold-wave-to-continue-across-north-india-on-new-years-eve-dense-fog-alert-in-several-states/967376','https://www.indiatvnews.com/news/india/no-warm-welcome-for-2027-cold-wave-to-grip-north-india-through-new-year-s-day-fog-alert-issued-2026-12-31-1063253']
SFX=[(3.4,'slide',300,600,.6),(5.6,'thud',70),(6.0,'win'),(6.95,'ding',76),(7.2,'ding',79),(7.45,'ding',84),(9.9,'slide',300,900,.9),(10.9,'thud',100),(11.3,'ding',84),
(13.4,'slide',400,800,1.0),(15.0,'ding',79),(16.7,'ding',72),(18.95,'ding',84),(19.9,'slide',300,1100,.6),(20.45,'thud',90),(21.7,'thud',80),
(23.9,'slide',900,300,.8),(26.1,'thud',70),(29.1,'ding',88),(29.5,'ding',91),(31.7,'ding',72),(32.3,'thud',80)]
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
  if t<8.12:
    win=t>5.55
    g.rr(80,1060,920,260,20,hx('6B4A2B'),8); board(g,540,1120,70,t)
    clock(g,540,960,.55,t,-1 if (int(t*3)%2) else 1)
    doghead(g,230,900-(25*abs(math.sin(t*7)) if win else 0),.5,t,False,.6,.3,0)
    monkey(g,850,880,.55,t,(-150,120+30*math.sin(t*14)),(120,40+30*math.cos(t*14)),'o' if win else 'n',False,(-.6,.4),True)
    fall=E(t,5.55,6.0)
    piece(g,620,1110 if not win else 1130,.8,BK,'k',L(0,1.5,fall)); piece(g,470,1110,.8,WH,'k')
    piece(g,400,1180,.6,WH,'p'); piece(g,690,1180,.6,BK,'p')
    if t<6.95:
      def wb(): g.rr(-370,-120,740,240,26,YE,10); g.tx('WORLD BLITZ',0,-10,110,BK,maxw=660); g.tx('FINAL: ISTANBUL',0,90,80,RED,maxw=660)
      pop(g,t,3.4,540,470,wb,-.02)
    else:
      # trophy tower wobbles on the dog's head
      for k in range(10):
        a=6.95+k*.09
        if t>a: trophy(g,230+12*math.sin(t*6+k*.5)*k/9,760-k*38,.28)
      def ten(): g.rr(-230,-130,460,260,28,YE,10); g.tx('10VI',0,30,150,BK); g.tx('BAAR CHAMPION',0,100,46,RED,maxw=420)
      pop(g,t,6.95,700,520,ten,.04)
  else:
    # ladder of ranks; monkey climbs and settles on rung 6 with a banana
    g.rr(330,320,40,980,10,hx('7A5A1E'),7); g.rr(690,320,40,980,10,hx('7A5A1E'),7)
    for k in range(1,11):
      y=340+(k-1)*100; me=k==6
      g.rr(350,y-14,360,28,10,YE if (me and t>11.24) else hx('B8894A'),6)
      g.tx(str(k),290,y+20,58,YE if me else WH,ow=10)
    up=E(t,8.4,10.9); my=L(1250,880,up)
    hop=abs(math.sin(t*9))*20*(1-E(t,10.8,11.0))
    monkey(g,530,my-150-hop,.42,t,(-120,-60+40*math.sin(t*10)),(120,-60-40*math.sin(t*10)),'g' if t>10.9 else 'n',False,(0,-.3),True)
    if t>11.0: banana(g,590,my-190,.4,-.4+.2*math.sin(t*5))
    def ar(): g.rr(-180,-120,360,240,26,hx('19A65A'),10); g.tx('#6',0,40,150,WH); g.tx('ARJUN ERIGAISI',0,100,40,WH,maxw=330)
    pop(g,t,9.86,850,560,ar,.03)
    if t>11.24:
      def nm(): g.rr(-150,-50,300,100,20,WH,8); g.tx('TOP INDIAN',0,22,52,BK,maxw=270)
      pop(g,t,11.24,850,780,nm,-.03)
def city(g,t,fw=True):
  c=g.c; g.rc(0,0,W,H,hx('101A3E'))
  for i in range(30):
    r=random.Random(i); g.el(r.random()*W,320+r.random()*500,3,3,(1,1,1,.4+.5*abs(math.sin(t*2+i))),0)
  if fw:
    for k,(x,y,col) in enumerate(((240,520,YE),(820,460,PK),(560,380,hx('7FE3F0')))):
      ph=((t*.8+k*.37)%1.2)/1.2; r=40+220*ph; a=max(0,1-ph)
      for i in range(12):
        an=i*pi/6; g.el(x+r*math.cos(an),y+r*math.sin(an),9,9,col+(a,) if len(col)==3 else col,0)
  for x,h in((0,330),(160,460),(330,280),(500,520),(700,380),(880,440)):
    g.rc(x,1060-h,170,h+400,hx('22305E'))
    for wy in range(1080-h,1050,70):
      for wx in (x+30,x+100): g.rc(wx,wy,34,36,(1,.85,.4,.7) if (wx+wy)%3 else (1,1,1,.12))
def train(g,x,y,col,t,who=True):
  c=g.c
  for k in range(3):
    bx=x+k*330; g.rr(bx,y,320,150,30,col,8); g.rc(bx,y+110,320,14,WH)
    for w in range(3): g.rr(bx+24+w*100,y+24,76,64,10,hx('BFE6F5'),5)
    if who and k==1: c.save(); c.translate(bx+162,y+70); c.scale(.24,.24); cathead(g,0,0,'c',t,.5,0); c.restore()
    if who and k==0: doghead(g,x+62,y+64,.18,t,False,.5,0,0)
def s_metro(g,t):
  c=g.c
  if t<16.69:
    city(g,t); g.rc(0,1140,W,40,hx('8A8F99')); g.rc(0,1180,W,260,hx('2A2A2A'))
    for q in(120,540,960): g.rr(q-30,1180,60,220,8,hx('8A8F99'),6)
    x=L(1150,-1100,E(t,12.3,16.6)); train(g,x,990,hx('8E44AD'),t)
    def ny(): g.rr(-330,-110,660,220,26,YE,10); g.tx('NAYE SAAL KI RAAT',0,-5,80,BK,maxw=600); g.tx('BENGALURU METRO',0,80,70,RED,maxw=600)
    pop(g,t,13.43,540,650,ny,-.02)
    if t>14.59:
      def dr(): g.rr(-190,-55,380,110,22,hx('19A65A'),10); g.tx('DER TAK!',0,25,76,WH)
      pop(g,t,14.59,540,860,dr,.04)
  elif t<20.40:
    city(g,t,False); g.rc(0,1100,W,300,hx('6B7280')); g.rc(0,1090,W,16,YE)
    g.rr(250,330,580,110,20,hx('19A65A'),8); g.tx('MAJESTIC',540,410,80,WH)
    tr=L(1100,180,E(t,16.7,17.6)); train(g,tr,880,hx('19A65A'),t,False)
    # cat in party hat runs for the last train
    run=E(t,18.9,20.2); cx=L(80,700,run); sw=math.sin(t*16)*25
    c.save(); c.translate(cx,1250); c.scale(.5,.5)
    for i,a in enumerate((-60,-20,40,80)): q=sw if i%2 else -sw; g.ln([(a,-20),(a+q,70)],OR,30)
    g.el(10,-50,120,62,OR); cathead(g,120,-160,'s',t,.6,0); g.po([(80,-245),(160,-245),(120,-360)],PK,7); g.el(120,-362,14,14,YE,5)
    c.restore()
    def tm(): g.rr(-260,-130,520,260,28,YE,10); g.tx('2:45 AM',0,40,150,BK); g.tx('AAKHIRI TRAIN',0,105,44,RED)
    pop(g,t,18.93,540,640,tm,-.03)
  else:
    city(g,t,False); g.rc(0,1100,W,300,hx('6B7280'))
    g.rr(220,560,640,560,24,hx('3D4452'),8)
    sh=E(t,20.5,21.4)
    for k in range(int(1+12*sh)): g.rc(240,580+k*44,600,30,hx('9AA0AA'))
    g.rr(250,450,580,110,20,hx('8E44AD'),8); g.tx('MG ROAD',540,530,80,WH)
    bump=abs(math.sin(t*3))*12
    doghead(g,540,1180-bump,.45,t,False,0,-.6,.12*math.sin(t*2))
    if t>21.66: g.tx('?',700,1060,120,YE,ow=12)
    def bd(): g.rr(-200,-110,400,220,26,RED,10); g.tx('BAND',0,10,110,WH); g.tx('RAAT 10 BAJE SE',0,80,44,WH,maxw=360)
    pop(g,t,21.66,540,840,bd,.05)
def snow(g,t,n=40):
  for i in range(n):
    r=random.Random(i+99); x=(r.random()*1120+30*math.sin(t+i))%1100; y=(r.random()*1100+t*120)%1050+300
    g.el(x,y,8,8,(1,1,1,.9),0)
def thermo(g,x,y,lv):
  g.rr(x-40,y-420,80,440,40,WH,8); g.el(x,y+40,70,70,RED,8); g.rc(x-18,y-lv,36,lv+30,RED)
  for k in range(6): g.rc(x+40,y-380+k*70,30,6,BK)
def s_cold(g,t):
  c=g.c
  if t<31.67:
    g.rc(0,0,W,H,hx('9CC4E4')); g.rc(0,1080,W,320,hx('EEF6FC'))
    shiv=8*math.sin(t*40)
    # banner, letters shivering
    g.ln([(80,470),(1000,470)],hx('7A5A1E'),8,False)
    for i,ch in enumerate('HAPPY NEW YEAR'):
      if ch==' ': continue
      x=120+i*64; y=530+6*math.sin(t*35+i)
      g.po([(x-30,480),(x+30,480),(x,580)],(YE,PK,hx('7FE3F0'))[i%3],5); g.tx(ch,x+3*math.sin(t*30+i),y,40,BK)
    # monkey in a blanket burrito
    c.save(); c.translate(380+shiv,960)
    monkey(g,0,0,.62,t,(-60,40),(60,40),'o',False,(0,0),False)
    for k in range(3): g.rr(-150+k*8,40+k*55,300-k*16,70,30,(RED,hx('3E7CC9'),YE)[k],7)
    c.restore()
    if t>26.06:
      def kd(): g.rr(-300,-60,600,120,22,hx('12161C'),10); g.tx('BRRR... KADAAKE KI THAND',0,26,60,hx('7FE3F0'),maxw=560)
      pop(g,t,26.06,540,370,kd,-.02)
    snow(g,t)
    lv=L(380,60,E(t,27.6,29.0)); thermo(g,860,1000,lv)
    if t>29.07:
      def pr(): g.rr(-230,-130,460,260,28,YE,10); g.tx('2.8°C',0,40,160,BK); g.tx('PALAM, DILLI',0,105,44,RED)
      pop(g,t,29.07,560,640,pr,.03)
  else:
    g.rc(0,0,W,H,hx('7C8DA6')); g.rc(0,1080,W,320,hx('5E6B7E'))
    for x,y,r in((300,430,110),(430,400,140),(580,430,110),(760,450,100)): g.el(x,y,r,r*.7,hx('D6DCE5'),7)
    for i in range(30):
      r=random.Random(i); x=200+r.random()*680; y=(r.random()*600+t*500)%650+520
      g.ln([(x,y),(x-8,y+40)],hx('7FB8F0'),6,False)
    # cat under umbrella, dog gets wet
    c.save(); c.translate(400,1250); c.scale(.55,.55); cathead(g,0,-60,'c',t,.4,0); c.restore()
    c.new_path(); c.arc(400,1080,170,pi,2*pi); c.close_path(); g.fs(RED,8); g.ln([(400,1080),(400,1240)],BK,8,False)
    doghead(g,760,1220,.35,t,False,-.5,-.6,.1*math.sin(t*20))
    def j3(): g.rr(-230,-120,460,240,26,YE,10); g.tx('3 JAN',0,30,140,BK); g.tx('BAARISH KA ANUMAAN',0,95,40,RED,maxw=420)
    pop(g,t,31.7,540,680,j3,-.03)
SC=[(0,2.86,lambda g,t:desk(g,t,0,['AAJ KI','3 BADI KHABREIN'])),(2.86,12.27,s_chess),(12.27,22.71,s_metro),(22.71,33.55,s_cold),(33.55,99,lambda g,t:desk(g,t,33.55,['HAPPY NEW YEAR','KAL PHIR MILTE HAIN']))]
CAP=[(0,1.5,'AAJ KI 3 BADI KHABREIN'),(1.5,2.86,'30 SECOND MEIN'),(2.86,5.55,'WORLD BLITZ CHESS FINAL'),(5.55,6.95,'CARLSEN NE JEETA'),(6.95,8.12,'10VI BAAR!'),
(8.12,9.86,'BHARAT SE SABSE AAGE'),(9.86,11.24,'ARJUN ERIGAISI'),(11.24,12.27,'CHHATHE STHAN PAR'),
(12.27,13.43,'NUMBER DO'),(13.43,14.59,'NAYE SAAL KI RAAT'),(14.59,16.69,'BENGALURU METRO DER TAK'),(16.69,18.93,'MAJESTIC SE AAKHIRI TRAIN'),(18.93,20.40,'RAAT 2:45 BAJE'),(20.40,22.71,'MG ROAD 10 BAJE SE BAND'),
(22.71,23.9,'NUMBER EK'),(23.9,26.06,'UTTAR BHARAT MEIN NAYA SAAL'),(26.06,27.53,'KADAAKE KI THAND KE SAATH'),(27.53,29.07,'DILLI KA PALAM'),(29.07,31.67,'PAARA 2.8°C'),(31.67,33.55,'3 JAN KO BAARISH KA ANUMAAN'),
(33.55,34.5,'AISI HI KHABRON KE LIYE'),(34.5,99,'FOLLOW KAR LO')]
SRC=[(2.86,12.27,'Source: Times Indian, Envision Chess Academy'),(12.27,22.71,'Source: BMRCL via ETV Bharat, newsd.in'),(22.71,33.55,'Source: IMD via WION, News24, India TV')]
NUM=[(2.86,12.27,3),(12.27,22.71,2),(22.71,33.55,1)]
TICKER='WORLD BLITZ WOMEN: ZHU JINER (CHINA) CHAMPION   •   HUMPY KONERU 7TH, BHARAT KI TOP WOMEN KHILADI   •   BENGALURU METRO: PURPLE-GREEN LINE PAR 11:30 PM SE HAR 8 MINUTE   •   TRINITY, CUBBON PARK PAR 11 PM KE BAAD TOKEN NAHIN   •   IMD: 2 JANUARY KE BAAD PAARA 2-4°C BADHEGA   •   '

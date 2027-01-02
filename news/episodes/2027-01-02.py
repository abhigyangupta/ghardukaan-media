# Episode 2027-01-02 (two stories: only two light stories passed the checks today).
from engine import *
DATE='2 JAN 2027'
T=33.6
VOICE=[(f'../voice/2027-01-02/{f}.mp3',t) for f,t in (('h',.05),('b1',2.80),('b2',9.30),('c1',15.40),('c2',23.75),('d',30.45))]
SOURCES=['https://newsonair.gov.in/imd-issues-fresh-warning-of-another-spell-of-rain-and-snowfall-in-the-region/','https://www.millenniumpost.in/delhi/shallow-fog-in-delhi-minimum-temperature-climbs-to-73-deg-c-689272','https://www.tribuneindia.com/news/delhi/delhi-records-slight-rise-in-minimum-temperature-to-7-3c-shallow-fog-in-parts/','https://www.sportstiger.com/cricket/yashasvi-jaiswal-slams-fifth-vht-ton-to-help-mumbai-into-semis/','https://revsportz.in/vijay-hazare-trophy-2026-27-jaiswal-and-malewar-hit-tons-mumbai-and-vidarbha-storm-into-semis/','https://www.rajasthanroyals.com/latest-news/vijay-hazare-trophy-2026-27-yashasvi-jaiswal-century-mumbai-up-report']
SFX=[(3.84,'slide',900,300,1.0),(5.69,'ding',79),(7.0,'thud',80),(8.37,'ding',84),(9.6,'slide',300,500,1.5),(12.36,'ding',88),(13.35,'slide',600,250,1.2),(14.6,'thud',70),
(16.69,'ding',76),(18.4,'thud',95),(19.4,'slide',300,1400,.6),(20.4,'slide',300,1400,.6),(22.16,'win'),(24.57,'ding',84),(25.0,'ding',86),(25.4,'ding',88),(26.05,'thud',80),(28.8,'win')]
def mount(g,t):
  g.po([(-60,1300),(230,640),(470,980),(720,560),(1140,1100),(1140,1400),(-60,1400)],hx('6D7FA8'),8)
  g.po([(230,640),(300,740),(260,760),(200,720),(160,740)],WH,6)
  g.po([(720,560),(810,680),(760,700),(700,670),(640,690)],WH,6)
  g.po([(-60,1400),(-60,1150),(350,1040),(700,1180),(1140,1060),(1140,1400)],hx('EAF2FA'),8)
def cloud(g,x,y,s,t,mad=True):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  for d,r in((-150,90),(-50,130),(80,110),(170,80)): g.el(d,0,r,r*.75,hx('9AA7BD'),8)
  g.rc(-230,0,420,60,hx('9AA7BD'))
  for q in(-1,1): g.el(q*45,0,16,16,BK,0); g.ln([(q*20,-30),(q*70,-45 if mad else -20)],BK,9,False)
  c.new_path(); c.arc(0,55,30,pi+.3,-.3); c.set_source_rgba(*BK); c.set_line_width(7); c.stroke(); c.restore()
def flakes(g,t,x0,x1,y0,y1,n=40):
  for i in range(n):
    r=random.Random(i); x=L(x0,x1,r.random())+20*math.sin(t*2+i); y=y0+((r.random()*(y1-y0))+t*140)%(y1-y0)
    g.el(x,y,9,9,WH,3)
def drops(g,t,x0,x1,y0,y1,n=25):
  for i in range(n):
    r=random.Random(i+99); x=L(x0,x1,r.random()); y=y0+((r.random()*(y1-y0))+t*700)%(y1-y0)
    g.ln([(x,y),(x-8,y+34)],hx('3E7CC9'),6,False)
def s_wx(g,t):
  c=g.c
  if t<9.30:
    g.rc(0,0,W,H,hx('B7C8E0')); mount(g,t)
    cy=L(-200,430,out(t,2.8,3.9)); cloud(g,540,cy,1.15,t)
    if t>3.9: flakes(g,t,150,930,480,1300); drops(g,t,80,1000,480,1300,14)
    # dog on the slope slowly becomes a snowman
    pile=E(t,5.2,8.8)
    doghead(g,330,1090,.45,t,False,.3,-.6,.05*math.sin(t*3))
    g.el(330,1060-55*pile,120*pile+2,40*pile+2,WH,6 if pile>.05 else 0)
    if pile>.5: g.po([(330,1110),(330,1122),(400,1118)],OR,4)
    # monkey with umbrella, umbrella flips inside out at 7.0
    flip=t>7.0
    monkey(g,790,1060+4*math.sin(t*5),.38,t,(-120,60),(110,-180),'o' if flip else 'n',False,(0,-.6),True)
    ux,uy=790+110*.38,1060-180*.38
    g.ln([(ux,uy),(ux,uy-170)],hx('7A5A1E'),8,False)
    c.save(); c.translate(ux,uy-170)
    if flip: c.scale(1,-1); c.rotate(.2*math.sin(t*14))
    c.new_path(); c.arc(0,0,120,pi,0); c.close_path(); g.fs(RED,7); c.restore()
    def wd(): g.rr(-340,-105,680,210,26,YE,10); g.tx('MAUSAM VIBHAG (IMD)',0,-10,78,BK,maxw=620); g.tx('AAJ SE SOMVAR TAK',0,72,58,RED,maxw=620)
    pop(g,t,3.84,540,760,wd,-.02,8.37)
    def bb(): g.rr(-350,-100,700,200,26,WH,10); g.tx('BAARISH + BARFBAARI',0,-5,80,BK,maxw=650); g.tx('PAHADON PAR PHIR',0,70,54,hx('3E7CC9'),maxw=650)
    pop(g,t,8.37,540,760,bb,.02)
  else:
    # Delhi: shallow fog, cat in a blanket with a giant thermometer
    g.rc(0,0,W,H,hx('C9CFD8'))
    for x,h in((0,300),(180,440),(380,260),(560,520),(780,340),(940,420)):
      g.rc(x,1000-h,170,h+300,hx('9AA2AE'))
      for wy in range(1030-h,980,80): g.rc(x+40,wy,30,36,hx('E8D9A0')); g.rc(x+100,wy,30,36,hx('E8D9A0'))
    g.rc(0,1000,W,400,hx('7E848C'))
    cat(g,300,1250,'sit',t,0,.7,.7)
    g.rr(150,1160,300,180,60,hx("3E7CC9"),8); g.ln([(170,1220),(430,1220)],YE,10,False)
    th=E(t,10.0,11.0)
    g.rr(610,620,90,520,45,WH,8); g.el(655,1150,80,80,RED,8); g.rc(635,1150-420*th*.55,40,420*th*.55,RED)
    # fog bands drift in and hide the dog; only its eyes show
    doghead(g,900,1150,.42,t,False,-.6,0,0)
    fo=E(t,13.0,14.6)
    for k in range(4):
      x=((t*60+k*300)%1500)-400; y=900+k*110
      g.rr(x,y,900,110,55,(1,1,1,.25+.55*fo),0)
    if fo>.7:
      for q in(-1,1): eye(g,900+q*55*.42,1150-28*.42,14,-.6,0,.6)
    def tm(): g.rr(-300,-140,600,280,30,YE,12); g.tx('7.3°C',0,50,170,BK); g.tx('DELHI, NYUNTAM TAAPMAAN',0,115,42,RED,maxw=560)
    pop(g,t,12.36,540,500,tm,-.02)
    def dl(): g.rr(-220,-50,440,100,20,WH,8); g.tx('DELHI, AAJ SUBAH',0,22,56,BK)
    pop(g,t,9.30,540,500,dl,0,12.36)
    def fg(): g.rr(-230,-50,460,100,20,WH,8); g.tx('HALKA KOHRA',0,24,64,BK)
    pop(g,t,13.35,540,760,fg,.03)
def bat(g,x,y,r):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); g.rr(-14,-180,28,90,10,hx('2A2A2A'),5); g.rr(-34,-95,68,220,18,hx('E8C98A'),7); c.restore()
def ball(g,x,y,r=22): g.el(x,y,r,r,RED,5); g.ln([(x-r*.6,y-r*.5),(x+r*.6,y+r*.5)],WH,3,False)
def s_cric(g,t):
  c=g.c; g.rc(0,0,W,H,hx('8FD6F2'))
  for i in range(3): g.el(540,1450,900-i*1,520,(0,0,0,0),0)
  g.rc(0,780,W,700,hx('4FA84A'))
  for i in range(8): g.rc(0,780+i*80,W,40,hx('47A043'))
  # stands with crowd dots
  g.rc(0,560,W,220,hx('2E3F73'))
  for i in range(60):
    r=random.Random(i); b=abs(math.sin(t*7+i))*10
    g.el(20+r.random()*1040,600+r.random()*150-b*(t>20.9),12,12,(OR,YE,WH,PK)[i%4],3)
  g.rc(430,820,220,560,hx('D8C08A'))
  for x in(500,540,580): g.rr(x-6,1200,12,110,4,hx('F4E6C4'),4)
  if t<23.75:
    # monkey batter swings; balls fly out over the stands
    sw=(t*1.0)%1.0; sw=E(sw,0,.25) if t>16.0 else 0
    monkey(g,380,1150,.5,t,(60,-40),(120,-60),'g' if t>19.4 else 'n',False,(.5,-.5),True)
    bat(g,380+110*.5,1150-60*.5,L(-1.2,1.3,sw))
    # dog bowler runs in from the far end, gets dizzy later
    dz=t>21.0
    doghead(g,780,980,.35,t,False,-.6,-.2,.2*math.sin(t*6) if dz else 0)
    if dz: dizzy(g,760,930,22,t); dizzy(g,800,930,22,-t)
    for k,t0 in enumerate((18.4,19.4,20.4,21.4)):
      if t0<t<t0+1.1:
        p=(t-t0)/1.1; bx=L(420,200+k*220,p); by=L(1100,360,p)-300*math.sin(pi*p); ball(g,bx,by)
        if p>.6: g.tx('6!',bx,by-50,70,YE,ow=10)
    def vh(): g.rr(-360,-100,720,200,26,YE,10); g.tx('VIJAY HAZARE TROPHY',0,-5,80,BK,maxw=660); g.tx('QUARTER-FINAL',0,72,58,RED,maxw=660)
    pop(g,t,16.69,540,420,vh,-.02,20.92)
    def rn(): g.rr(-330,-150,660,300,30,YE,12); g.tx('117',0,55,200,BK); g.tx('71 GENDON PAR',0,125,48,RED,maxw=600)
    pop(g,t,20.92,540,420,rn,.02)
    def yj(): g.rr(-290,-45,580,90,18,WH,8); g.tx('YASHASVI JAISWAL',0,20,56,BK,maxw=550)
    pop(g,t,19.37,540,700,yj,-.02)
  else:
    # five golden stars pop one by one over the monkey's head; team bus to the semi-final
    monkey(g,300,1120+(-30*abs(math.sin(t*8)) if t>28.8 else 0),.5,t,(-140,-200),(140,-200),'g',False,(0,-.6),True)
    bat(g,300+140*.5,1120-200*.5,.2)
    for k in range(5):
      if t>24.57+k*.2:
        s=back(t,24.57+k*.2,24.87+k*.2); x=160+k*190; y=420
        c.save(); c.translate(x,y); c.scale(max(s,.01),max(s,.01))
        g.po([(math.cos(a)*(70 if i%2==0 else 30),math.sin(a)*(70 if i%2==0 else 30)) for i,a in enumerate([j*pi/5-pi/2 for j in range(10)])],YE,6)
        g.tx(str(k+1),0,18,48,BK); c.restore()
    def ps(): g.rr(-310,-60,620,120,22,WH,8); g.tx('SEASON KA 5VA SHATAK',0,25,64,BK,maxw=580)
    pop(g,t,24.57,540,590,ps,-.02,26.05)
    def wk(): g.rr(-330,-110,660,220,26,hx('19A65A'),10); g.tx('6 WICKET SE JEET',0,0,86,WH,maxw=600); g.tx('MUMBAI vs UP',0,80,56,YE,maxw=600)
    pop(g,t,26.05,650,650,wk,.03,28.8)
    def sf(): g.rr(-300,-110,600,220,26,YE,10); g.tx('SEMI-FINAL',0,10,110,BK,maxw=560); g.tx('MUMBAI PAHUNCHI',0,85,50,RED,maxw=560)
    pop(g,t,28.8,650,650,sf,-.03)
SC=[(0,2.80,lambda g,t:desk(g,t,0,['AAJ KI','2 BADI KHABREIN'])),(2.80,15.40,s_wx),(15.40,30.45,s_cric),(30.45,99,lambda g,t:desk(g,t,30.45,['KAL PHIR MILTE HAIN','FOLLOW KAR LO']))]
CAP=[(0,1.45,'AAJ KI 2 BADI KHABREIN'),(1.45,2.80,'30 SECOND MEIN'),(2.80,3.84,'NUMBER DO'),(3.84,5.69,'MAUSAM VIBHAG KE ANUSAAR'),(5.69,8.37,'AAJ SE SOMVAR TAK PAHADON PAR'),(8.37,9.30,'PHIR BAARISH, BARFBAARI'),
(9.30,12.36,'DELHI MEIN AAJ NYUNTAM TAAPMAAN'),(12.36,13.35,'7.3 DEGREE'),(13.35,15.40,'KAI ILAAKON MEIN HALKA KOHRA'),
(15.40,16.69,'NUMBER EK'),(16.69,19.37,'VIJAY HAZARE QUARTER-FINAL'),(19.37,20.92,'YASHASVI JAISWAL NE'),(20.92,23.75,'71 GENDON PAR 117 RUN'),
(23.75,26.05,'SEASON KA 5VA SHATAK!'),(26.05,28.80,'MUMBAI NE UP KO 6 WICKET SE'),(28.80,30.45,'HARAKAR SEMI-FINAL MEIN'),
(30.45,31.80,'AISI HI KHABRON KE LIYE'),(31.80,99,'FOLLOW KAR LO')]
SRC=[(2.80,9.30,'Source: IMD via AIR News'),(9.30,15.40,'Source: PTI via Millennium Post, Tribune'),(15.40,30.45,'Source: SportsTiger, RevSportz')]
NUM=[(2.80,15.40,2),(15.40,30.45,1)]
TICKER='UP NE BANAYE 327/8, RINKU SINGH 84   •   MUMBAI NE 328 KA TARGET 41.5 OVER MEIN CHASE KIYA   •   TUSHAR DESHPANDE: 4 WICKET   •   IMD: DELHI, PUNJAB, HARYANA, UP MEIN GHANA KOHRA SAMBHAV   •   HIMACHAL, J&K MEIN 2-3 DIN COLD DAY   •   '

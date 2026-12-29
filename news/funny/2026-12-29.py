# Funny reel 2026-12-29: doggy ki yoga class (shavasan mein so gaye), billi ka catch (ball waapas nahi), bandar ji aur golgappe ("bas ek aur" x40).
from engine import *
LABEL='MASTI'
DATE=''
T=31.8
VOICE=[(f'../voice/funny-2026-12-29/{f}.mp3',t) for f,t in (('h',.05),('a1',3.6),('a2',7.2),('b1',12.2),('b2',16.35),('c1',20.1),('c2',23.9),('d',28.1))]
SRC=[]
GRN=hx('19A65A'); LEAF=hx('4E9A3A'); PURI=hx('E2B25C')

def cnt(t):
  # how many times "bas ek aur" has been said (continuous): 0..1 slowly, then 1..40 faster and faster
  if t<24.97: return cl((t-24.3)/.67)
  return min(40.0,1+39*cl((t-24.97)/2.7)**1.7)
TICKS=[24.97]+[24.97+2.7*((k-1)/39)**(1/1.7) for k in range(2,12)]
SFX=[(4.85,'ding',84),(7.2,'slide',300,700,.5),(7.7,'ding',88),(8.0,'ding',93),(9.04,'slide',600,200,.6),(9.6,'thud',80),(10.86,'slide',500,800,.6),(11.15,'ding',72),
(13.55,'slide',400,700,.3),(14.25,'thud',160),(14.27,'ding',96),(14.3,'slide',500,1400,.6),(15.5,'thud',120),(15.6,'win'),(16.9,'ding',79),(17.9,'ding',76),(18.9,'thud',70),(18.95,'ding',57),
(21.5,'ding',84)]+[(k,'ding',84+(i%3)*3) for i,k in enumerate(TICKS)]+[(26.0,'slide',300,1200,1.6),(27.67,'win')]
TICKER='YOGA MAT NE OVERTIME MAANGA   •   BALL AB BILLI KI NIJI SAMPATTI   •   THELE PAR "EK AUR" KA BOARD LAGA   •   '
NUM=[(3.55,12.1,3),(12.1,20.05,2),(20.05,28.0,1)]

def label(g,txt,col=WH,tc=BK,w=760):
  g.rr(-w/2,-72,w,144,26,col,9); g.tx(txt,0,32,84,tc,maxw=w-60)
def card(g,lab,ok):
  g.rr(-360,-70,720,140,26,WH,9); g.tx(lab,-320,26,72,BK,'l',maxw=500); g.el(270,0,52,52,GRN if ok else RED,7)
  g.tx('✓' if ok else '✗',270,30,80,WH,font='DejaVu Sans',bold=True)
def dogbody(g,x,y,t,step):
  for i,a in enumerate((-80,-35,35,80)):
    lift=18*step*(1 if i%2 else -1)
    g.ln([(x+a,y),(x+a+lift*.3,y+105-max(0,lift))],DOG,30); g.el(x+a+lift*.3,y+110-max(0,lift),24,13,CRM)
  g.el(x,y-10,130,75,DOG); g.el(x+20,y+10,70,40,CRM,0)
def lids(g,x,y,s,k):
  if k<=0: return
  c=g.c
  for q in(-1,1):
    ex,ey,r=x+q*55*s,y-28*s,36*s
    c.save(); c.rectangle(ex-r-6,ey-r-6,2*r+12,(2*r+12)*k); c.clip(); g.el(ex,ey,r,r,DOG,6); c.restore()
def zzz(g,x,y,t):
  for i in range(3):
    p=(t*.7+i/3)%1; g.tx('Z',x+40*p+i*10,y-160*p,40+40*p,(1,1,1,1-p*.6),ow=8)
def park(g):
  outdoor(g); g.rc(0,1130,W,800,hx('7CC36A')); g.rc(0,1120,W,18,OL)
  for i in range(12): g.ln([(i*95+20,1150+(i%3)*30),(i*95+30,1130+(i%3)*30)],hx('4E9A3A'),6,False)
def street(g):
  outdoor(g); g.rc(0,1130,W,800,hx('B9A58C')); g.rc(0,1120,W,18,OL)
  for i in range(5): g.rr(i*240+30,1260,140,16,8,(1,1,1,.6),0)

# ---------- #3 doggy ki yoga class ----------
def s_dog(g,t):
  c=g.c; park(g)
  leave=E(t,10.86,11.8)
  # mats
  for mx,col,mine in((180,hx('E85A8A'),0),(540,hx('3F7CC2'),1),(890,hx('F2A33A'),0)):
    w=260 if mine else 260*(1-leave)
    if w>4: g.rr(mx-130,1225,w,30,12,col,7)
  # cat, stretching like a pro (sits, lifts paw)
  cx=180-560*leave
  if leave>0: cat(g,cx,1235,'sit',t,0,.62,.62)
  else: cat(g,cx,1235,'sit',t,.05*math.sin(t*2),.62,.62)
  # monkey in tree pose, arms up
  mx=890+500*leave; sw=.04*math.sin(t*3)
  c.save(); c.translate(mx,1060); c.rotate(sw); c.translate(-mx,-1060)
  look=(-.9,.2) if 7.2<t<10.86 else (0,0)
  monkey(g,mx,1010,.62,t,(-40,-300),(40,-300),'o' if 7.7<t<8.6 else 'n',False,look,False)
  c.restore()
  # the dog
  x=540; step=math.sin(t*22)*(4.85<t<5.6)
  if t<7.2:
    wag=math.sin(t*(24 if t>4.85 else 8))
    g.ln([(x-120,1080),(x-190+20*wag,990-30*abs(wag))],DOG,24)
    dogbody(g,x,1110,t,step); doghead(g,x+70,950-6*abs(step),.6,t,False,.8,-.3,.05*step)
  elif t<9.04:
    # down-dog: rear high on the left, head low on the right
    k=back(t,7.2,7.5); wag=math.sin(t*26)
    g.ln([(x-110,975),(x-170+25*wag,880-20*abs(wag))],DOG,24)
    g.ln([(x-90,1000),(x-115,1230)],DOG,30); g.ln([(x-60,1010),(x-75,1230)],DOG,30)
    g.el(x-115,1234,26,13,CRM); g.el(x-75,1234,26,13,CRM)
    g.ln([(x+80,1100),(x+180,1228)],DOG,30); g.ln([(x+50,1110),(x+140,1228)],DOG,30)
    g.el(x+186,1232,26,13,CRM); g.el(x+146,1232,26,13,CRM)
    c.save(); c.translate(x,1060); c.rotate(.42*k); g.el(0,0,140,62,DOG); g.el(15,20,70,32,CRM,0); c.restore()
    doghead(g,x+150,1120,.55,t,False,.3,.6,.35)
    if t>7.7:
      for i,(sx,sy) in enumerate(((x-200,860),(x+40,820),(x+230,930))):
        if int(t*6+i)%2: g.tx('★',sx,sy,70,YE,font='DejaVu Sans',ow=8)
  else:
    # shavasan: flat on the mat, fast asleep
    fl=out(t,9.04,9.4); sq=1+.15*math.exp(-cl(t-9.4,0,9)*8)
    by=L(1080,1185,fl)
    for a,b in((-100,-170),(-60,-110),(60,110),(100,175)): g.ln([(x+a,by+10),(x+b,by+40)],DOG,26); g.el(x+b,by+44,24,13,CRM)
    g.ln([(x-140,by),(x-230,by+30)],DOG,22)
    g.el(x,by,150*sq,52/sq,DOG); g.el(x+10,by+12,80,22,CRM,0)
    hx_,hy=x+170,by-20+8*math.sin(t*2)
    doghead(g,hx_,hy,.55,t,False,0,.5,.45); lids(g,hx_,hy,.55,1)
    if t>9.5: zzz(g,hx_-50,hy-90,t)
  if t>4.85 and t<7.2: pop(g,t,4.9,540,470,lambda:label(g,'YOGA CLASS: 7 AM'),-.03)
  if 7.7<t<9.04: pop(g,t,7.72,540,470,lambda:label(g,'PERFECT!',YE),.03)
  if t>11.1: pop(g,t,11.15,540,470,lambda:card(g,'CLASS: KHATAM',True),-.02)
  if t>11.1: pop(g,t,11.4,560,650,lambda:card(g,'DOGGY: UTHE',False),.03)

# ---------- #2 billi ka catch ----------
def ball(g,x,y,r=26): g.el(x,y,r,r,hx('C8202B'),6); g.ln([(x-r*.7,y-r*.3),(x+r*.7,y+r*.3)],(1,1,1,.8),3,False)
def s_cat(g,t):
  c=g.c; street(g)
  # stumps (three sticks in a brick)
  for k in(-26,0,26): g.ln([(150+k,1010),(150+k,1215)],hx('E9CDA8'),12)
  g.rr(95,1205,110,40,6,hx('C25B4A'),7)
  # monkey bowler
  bw=E(t,13.35,13.9); arm=pi*.9*bw
  mx=920; ask=E(t,16.6,17.2); mx=L(920,880,ask)
  th=pi/2-1.5*pi*bw; hr=(95+170*math.cos(th),50+170*math.sin(th)) if t<14.6 else (150,190)
  hl=(-150,190) if t<16.6 else (L(-150,-240,ask),L(190,60,ask))
  mood='o' if 15.45<t<16.6 or t>18.9 else ('g' if 14.25<t<15.4 else 'n')
  monkey(g,mx,985,.7,t,hl,hr,mood,False,(-1,0) if t>14.25 else (-1,.2),True)
  # dog batter
  dx=300; sw=E(t,14.05,14.3) if t<16.35 else 0
  drop=t>16.35
  wag=math.sin(t*(28 if 14.3<t<15.4 else 5))
  g.ln([(dx-120,1080),(dx-190+20*wag,990-30*abs(wag))],DOG,24)
  dogbody(g,dx,1110,t,0)
  if not drop:
    a=L(.5,-1.1,sw); c.save(); c.translate(dx+120,1000); c.rotate(a); g.rr(-14,0,28,90,8,hx('B5733E'),6); g.rr(-30,85,60,180,16,hx('E2B25C'),7); c.restore()
  else:
    c.save(); c.translate(dx+60,1225); c.rotate(-1.45); g.rr(-14,0,28,90,8,hx('B5733E'),6); g.rr(-30,85,60,180,16,hx('E2B25C'),7); c.restore()
  sad=t>18.9
  doghead(g,dx+70,950,.6,t,False,.9 if t<18.9 else .3,.9 if sad else -.2,.25 if sad else 0)
  # cat fielder
  cx=620; jy=330*math.sin(pi*cl((t-15.2)/.6)) if 15.2<t<15.8 else 0
  cy=1240-jy
  if t>16.6:
    c.save(); c.translate(cx,cy); c.rotate(-.05*math.sin(t*3)); c.translate(-cx,-cy)
  cat(g,cx,cy,'sit',t,0,.7,.7)
  if t>16.6: c.restore()
  # ball
  if 13.75<t<14.25:
    u=cl((t-13.75)/.5); ball(g,L(810,440,u),L(890,1110,u)-80*math.sin(pi*u))
  elif 14.25<=t<15.5:
    u=cl((t-14.25)/1.25); ball(g,L(440,635,u),L(1110,880,u)-1000*4*u*(1-u))
  elif t>=15.5:
    if t<16.35: ball(g,cx+15,cy-30)
    else: ball(g,cx+18,cy-20,28); g.el(cx+50,cy-20,30,18,OR,6); g.el(cx-10,cy-24,30,18,OR,6)
  if 14.25<t<14.9:
    k=back(t,14.25,14.45); c.save(); c.translate(560,700); c.rotate(-.08); c.scale(k,k); g.tx('THAKK!',0,0,110,WH,ow=22); c.restore()
  if 15.55<t<16.35: pop(g,t,15.55,540,470,lambda:label(g,'CATCH!',YE),-.03)
  if 16.85<t<18.9:
    k=back(t,16.9,17.15); c.save(); c.translate(520,720); c.scale(k,k)
    g.rr(-230,-75,460,130,30,WH,8); g.po([(20,50),(80,50),(110,120)],WH,0); g.ln([(20,52),(110,120),(80,52)],BK,8,False)
    g.tx('BALL MERI HAI',0,15,64,BK,maxw=410); c.restore()
  if t>18.9: pop(g,t,18.92,540,470,lambda:card(g,'MATCH: KHATAM',False),.03)

# ---------- #1 bandar ji aur golgappe ----------
def puri(g,x,y,r=24): g.el(x,y,r,r*.85,PURI,5); g.el(x,y-r*.25,r*.4,r*.25,hx('8A5A20'),0)
def dona(g,x,y): c=g.c; c.new_path(); c.arc(x,y,62,0,pi); c.close_path(); g.fs(LEAF,7)
def s_mon(g,t):
  c=g.c; street(g)
  n=cnt(t); ni=int(n)
  # dona tower of finished plates
  for i in range(min(ni,40)): g.el(120,1235-i*12,64,12,LEAF if i%2 else hx('6BB54F'),4)
  # thela
  g.el(700,1240,62,62,hx('555555'),8); g.el(980,1240,62,62,hx('555555'),8)
  g.el(700,1240,20,20,YE,5); g.el(980,1240,20,20,YE,5)
  # dog vendor behind the cart
  sweat=n>12; dgx=850
  doghead(g,dgx,700+4*math.sin(t*5),.7,t,False,-.8,.1,-.06)
  if sweat:
    for i in range(2):
      p=((t*1.6)+i*.5)%1; g.po([(dgx-110-i*40,640+p*90),(dgx-96-i*40,640+p*90),(dgx-103-i*40,615+p*90)],(.6,.85,1),4)
  g.rr(560,900,500,260,24,hx('3F7CC2'),9); g.rr(560,880,500,40,12,hx('F2D9A2'),8)
  g.tx('GOLGAPPE',810,1065,80,YE,ow=10)
  g.rr(830,760,200,125,14,(.85,.95,1,.85),7)
  for i in range(7): puri(g,870+(i%4)*42,840-(i//4)*34,20)
  g.el(650,830,70,62,hx('B5733E'),8); g.el(650,780,48,14,hx('6E3F1E'),6)
  # serving phase: paw goes matka -> dona and back
  ph=n%1 if n<40 else 0
  serving=23.9<t<27.7
  mx=L(-200,330,E(t,21.5,22.6)); my=990-14*abs(math.sin(t*12))*(21.5<t<22.6)
  dnx,dny=mx+165*.85,my+150*.85
  if serving:
    k=math.sin(pi*ph); px,py=L(650,dnx+60,k),L(780,dny-60,k)
    g.ln([(dgx-60,800),(L(dgx-60,px,.5),py-40),(px,py)],DOG,30); g.el(px,py,26,26,DOG)
    if k>.2: puri(g,px-10,py+20,20)
  # monkey: one hand to the dona, other hand pops puri into mouth
  eat=abs(math.sin(pi*ph)) if serving and n>=1 else 0
  hl=(L(-150,-20,eat),L(190,-40,eat)); hr=(165,150)
  mood='o' if serving and eat>.5 else ('g' if t<23.9 else 'n')
  monkey(g,mx,my,.85,t,hl,hr,mood,False,(.9,-.3),True)
  dona(g,dnx,dny-6)
  if t>22.6: puri(g,dnx-15,dny-14,20)
  if serving and eat<.5 and n>=1: puri(g,mx+hl[0]*.85,my+hl[1]*.85-20,20)
  # cheeks fill up
  if n>=1:
    r=min(48,12+n*1.1)
    for q in(-1,1): g.el(mx+q*62*.85,my-42*.85,r,r*.9,TAN,6)
  # counter
  if t>24.95:
    k=back(t,24.97,25.25); c.save(); c.translate(540,470); c.rotate(-.02); c.scale(k,k)
    hot=ni>=40
    g.rr(-400,-80,800,160,26,YE if hot else WH,9); g.tx(f'"BAS EK AUR" × {ni}',0,36,92,RED if hot else BK,maxw=740); c.restore()
  if 21.6<t<24.95: pop(g,t,21.65,540,470,lambda:label(g,'BHAIYA, EK PLATE!'),.03)

SC=[(0,3.55,lambda g,t:desk(g,t,0,['AAJ KI 3 GHATNAAYEIN','DHYAAN: ZERO'])),(3.55,12.1,s_dog),(12.1,20.05,s_cat),(20.05,28.0,s_mon),(28.0,99,lambda g,t:desk(g,t,28.0,['AISA EK DOST','HAI?']))]
CAP=[(0,1.7,'TEEN GHATNAAYEIN'),(1.7,3.55,'DHYAAN KISI NE NAHI DIYA'),
(3.55,4.85,'NUMBER TEEN'),(4.85,7.15,'DOGGY KI YOGA CLASS'),(7.15,8.95,'STRETCHING: PERFECT'),(8.95,10.8,'PHIR SHAVASAN...'),(10.8,12.1,'DOGGY ABHI BHI SO RAHE'),
(12.1,13.45,'NUMBER DO'),(13.45,14.2,'GULLY CRICKET'),(14.2,15.45,'ZORDAAR SHOT!'),(15.45,16.3,'BILLI KA CATCH!'),(16.3,18.85,'BALL WAAPAS? NAHI!'),(18.85,20.05,'MATCH WAHIN KHATAM'),
(20.05,21.45,'NUMBER EK'),(21.45,23.85,'BANDAR JI, GOLGAPPA THELA'),(23.85,24.95,'UNHONE KAHA...'),(24.95,26.1,'"BAS EK AUR"'),(26.1,28.0,'YE BAAT 40 BAAR KAHI'),
(28.0,29.95,'AISA EK DOST HAI?'),(29.95,99,'YE USE BHEJ DO')]

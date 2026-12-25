# Funny reel 2026-12-25: billi ka sweater, cooker ki seeti vs chowkidar, bandar ka buffet tower.
from engine import *
LABEL='MASTI'
DATE=''
T=33.3
VOICE=[(f'../voice/funny-2026-12-25/{f}.mp3',t) for f,t in (('h',.05),('a1',2.1),('a2',6.6),('b1',10.6),('b2',14.6),('c1',20.0),('c2',25.0),('d',29.2))]
SRC=[]
WHISTLE=[(16.3,17.1),(17.7,18.3),(18.8,19.4)]
SFX=[(4.4,'slide',300,900,.5),(4.95,'thud',140),(6.9,'ding',74),(7.4,'ding',72),(7.9,'slide',600,200,.7),(8.6,'thud',80),(9.0,'ding',84),(9.9,'ding',79),
(11.9,'thud',210),(12.5,'thud',210),(13.1,'thud',210),(13.7,'thud',210),(14.3,'thud',210),
(16.3,'slide',1800,2300,.8),(16.55,'slide',400,1200,.3),(16.9,'thud',90),(17.7,'slide',1800,2300,.55),(18.4,'ding',79),(18.8,'slide',1800,2300,.55),
(21.3,'ding',72),(21.7,'ding',74),(22.1,'ding',76),(22.5,'ding',77),(22.9,'ding',79),(23.3,'ding',81),(23.7,'ding',83),(24.1,'ding',84),
(24.95,'slide',900,200,.25),(25.15,'thud',70),(25.7,'ding',88),(27.5,'win')]
TICKER='BILLI KA SWEATER FILHAAL JAANCH MEIN   •   COOKER NE CHAUTHI SEETI KI DHAMKI DI   •   BUFFET MEIN PANEER KI KAMI KI AFWAAH   •   '
NUM=[(2.05,10.55,3),(10.55,19.95,2),(19.95,29.0,1)]
SWR=hx('D8343F'); SWL=hx('FFF1E0'); GRN=hx('19A65A')

# ---------- #3 billi ka sweater ----------
def sweater_flat(g,x,y,r,s=1):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
  for q in(-1,1): g.po([(q*70,-60),(q*170,20),(q*140,60),(q*60,0)],SWR,7)
  g.rr(-80,-70,160,170,30,SWR,7)
  for k in(-20,30): g.ln([(-70,k),(-35,k+18),(0,k),(35,k+18),(70,k)],SWL,8,False)
  g.rr(-40,-90,80,30,12,SWR,6); c.restore()
def sweatercat(g,x,y,rot,t,shiver=0):
  c=g.c; c.save(); c.translate(x,y); c.rotate(rot)
  sh=shiver*math.sin(t*45)*3
  g.ln([(-150,-175),(-235,-345)],OR,30)
  for a in(-118,-52,52,118):
    b=a*1.15
    g.ln([(a,-100),(b,-6)],OR,34); g.el(b,-4,26,16,CRM)
    g.ln([(a,-120),(L(a,b,.45),-60)],SWR,40)
  g.el(0+sh,-160,175,100,SWR)
  for k in(-185,-140):
    g.ln([(-150,k),(-100,k+20),(-50,k),(0,k+20),(50,k),(100,k+20),(150,k)],SWL,9,False)
  g.rr(95+sh,-235,90,70,24,SWR,7)
  c.save(); c.translate(150+sh,-300); c.scale(.85,.85); cathead(g,0,0,'s',t,0,0); c.restore()
  c.restore()
def yarn(g):
  g.rr(830,1130,230,120,30,hx('B07A47'),8)
  for x,col in((880,hx('4F8FE0')),(960,hx('F2C230')),(1015,SWR)): g.el(x,1115,45,45,col,7); g.ln([(x-30,1100),(x+25,1130)],(1,1,1,.5),5,False)
  g.ln([(860,1060),(940,1140)],hx('7A5A1E'),10); g.ln([(910,1050),(920,1140)],hx('7A5A1E'),10)
def s_cat(g,t):
  c=g.c; c.save()
  th=math.exp(-cl(t-8.6,0,9)*8)*(t>8.6)
  c.translate(0,math.sin(t*80)*18*th)
  z=1+.06*E(t,2.05,10.5); c.translate(540,900); c.scale(z,z); c.translate(-540,-900)
  room(g,hx('E7F0FF'),hx('DCE8FB'),hx('9C7A5E'))
  # window with snow
  g.rr(130,420,300,250,14,hx('A9C8EE'),9); g.ln([(280,420),(280,670)],BK,8,False)
  rnd=random.Random(3)
  for i in range(10): g.el(150+rnd.random()*260,440+(rnd.random()*230+t*60)%230,6,6,WH,0)
  yarn(g)
  if t<4.95:
    g.el(560,1292,190,22,(0,0,0,.18),0); cat(g,560,1290,'sit',t)
    if t>4.4:
      k=(t-4.4)/.55; sweater_flat(g,L(-150,560,k),L(500,1080,k)-300*math.sin(k*pi),L(-4,0,k),1.2)
  else:
    sq=math.exp(-(t-4.95)*9); X=560
    rot=0
    if 6.6<t<7.9:
      w=math.exp(-cl(t-6.9,0,9)*6)*(t>6.9)+math.exp(-cl(t-7.4,0,9)*6)*(t>7.4); rot=.06*w*math.sin(t*30); X+=12*E(t,6.9,7.1)+12*E(t,7.4,7.6)
    if t>=7.9:
      X+=24; k=cl((t-7.9)/.7); rot=-pi/2*k*k-(.05*th*math.sin(t*40))
      g.el(X-260,1292,250,22,(0,0,0,.18),0)
      c.save(); c.translate(X-140,1290); c.rotate(rot); c.translate(140,0); sweatercat(g,0,0,0,t,0); c.restore()
    else:
      g.el(X,1292,200,22,(0,0,0,.18),0)
      c.save(); c.translate(X,1290); c.scale(1+.15*sq,1-.15*sq); sweatercat(g,0,0,rot,t,1 if t<6.6 else 0); c.restore()
  c.restore()
  def card(lab,ok):
    g.rr(-330,-70,660,140,26,WH,9); g.tx(lab,-290,26,76,BK,'l'); g.el(240,0,52,52,GRN if ok else RED,7)
    g.tx('✓' if ok else '✗',240,30,80,WH,font='DejaVu Sans',bold=True)
  pop(g,t,9.0,540,450,lambda:card('THAND: GAYI',True),-.03)
  pop(g,t,9.9,540,630,lambda:card('IZZAT: GAYI',False),.03)

# ---------- #2 chowkidar vs cooker ----------
def cooker(g,x,y,t,w):
  jig=-14*abs(math.sin(t*40))*w
  g.rr(x-90,y-160,180,160,40,hx('C8CED6'),8); g.rr(x-100,y-180,200,34,14,hx('AEB6C0'),8)
  g.rr(x+90,y-176,190,26,12,BK,6); g.rr(x-14,y-215+jig,28,40,8,BK,6)
  if w:
    c=g.c
    for i in range(3):
      c.new_path(); X=x-20+i*20
      for k in range(24): c.line_to(X+16*math.sin(k*.6+t*20+i),y-225-k*16)
      c.set_source_rgba(1,1,1,.8); c.set_line_width(12); c.stroke()
def guardcap(g,x,y,r=0,s=1):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
  g.rr(-95,-70,190,70,24,hx('22305E'),8); g.rr(-110,-10,220,26,12,BK,6); g.el(0,-40,18,18,YE,5); c.restore()
def dogbody(g,x,y,t,d,step):
  c=g.c; tw=math.sin(t*14)*14
  g.ln([(x-d*100,y-40),(x-d*170,y-110+tw)],DOG,26)
  for i,a in enumerate((-80,-35,35,80)):
    lift=18*step*(1 if i%2 else -1)
    g.ln([(x+a,y),(x+a+lift*.3,y+105-max(0,lift))],DOG,30); g.el(x+a+lift*.3,y+110-max(0,lift),24,13,CRM)
  g.el(x,y-10,130,75,DOG); g.el(x+d*20,y+10,70,40,CRM,0)
def s_dog(g,t):
  c=g.c; c.save()
  sh=math.exp(-cl(t-16.9,0,9)*8)*(t>16.9); c.translate(math.sin(t*90)*12*sh,0)
  room(g,hx('24305C'),hx('2B3869'),hx('4A3B5C'))
  g.rr(560,420,320,250,14,hx('0F1838'),9); g.el(780,500,46,46,hx('FFF3B0'),0); g.el(800,490,40,40,hx('0F1838'),0)
  for x,y in((620,450),(700,610),(840,620)): g.el(x,y,4,4,WH,0)
  # counter + cooker
  g.rr(640,1000,460,250,10,hx('8C7A6B'),9); g.rr(620,985,480,30,8,hx('B7A493'),8)
  w=any(a<t<b for a,b in WHISTLE)
  cooker(g,830,985,t,w)
  gone=t>16.75
  # table with cloth, dog hides behind it
  for a in(80,500): g.rr(a,1180,30,70,6,hx('6B4E36'),7)
  if gone:
    for q in(-1,1): g.el(300+q*28,1215,16,16 if int(t*3)%5 else 3,WH,5); g.el(300+q*28,1217,7,7,BK,0)
  g.rr(40,950,500,40,10,hx('A0774F'),9)
  g.po([(50,985),(530,985),(545,1185),(35,1185)],hx('E6ECF7'),8)
  for i in range(6): g.rc(70+i*80,990,36,190,(.85,.2,.25,.35))
  if gone:
    sv=math.sin(t*50)*10
    g.ln([(525,1200),(575,1190+sv),(610,1165-sv)],DOG,22)
  # dog in front of the table
  if t<16.35:
    ph=(t-10.6)*1.15; x=420+180*math.sin(ph); d=1 if math.cos(ph)>0 else -1; st=math.sin(t*10)
    y=1110-8*abs(st)
    dogbody(g,x,y,t,d,st)
    doghead(g,x+d*70,950+(-8*abs(st)),.62,t,False,d*.7,0,.04*st)
    guardcap(g,x+d*70,880,.05*st,.7)
  elif not gone:
    k=(t-16.35)/.4; x=L(420+180*math.sin((16.35-10.6)*1.15),300,k); y=L(1110,1150,k)-330*math.sin(k*pi)
    dogbody(g,x,y,t,-1,1); doghead(g,x-70,y-160,.62,t,False,0,-1,-.3*k)
  if t>=16.35:
    k=cl((t-16.35)/.7); guardcap(g,L(450,660,k),L(860,1225,k*k)-200*math.sin(k*pi),k*5,.7)
  c.restore()
  def plate():
    g.rr(-260,-75,520,150,22,YE,9); g.tx('SURAKSHA VIBHAAG',0,0,52,BK,maxw=470); g.tx('NAYA OFFICE ⬇',0,52,40,BK,font='DejaVu Sans',bold=True)
  pop(g,t,18.4,300,720,plate,-.04)
  if w:
    k=math.sin(t*30)*.03; c.save(); c.translate(840,420); c.rotate(k-.08); g.tx('SEETI!',0,0,140,WH,ow=26); c.restore()

# ---------- #1 bandar ka buffet ----------
FOOD=['rice','dal','paneer','puri','naan','jalebi','jamun','ladoo']
def food(g,kind,x,y):
  if kind=='rice': g.el(x,y,120,34,WH,7); [g.el(x+a,y-8,8,4,hx('E8E2C8'),0) for a in(-60,-20,30,70)]
  elif kind=='dal': g.el(x,y,95,30,hx('F2B531'),7); g.el(x,y-6,60,12,hx('F7CF62'),0)
  elif kind=='paneer':
    for a in(-70,-10,50): g.rr(x+a-26,y-28,52,52,8,hx('F7E6C4'),6); g.el(x+a,y-2,20,10,hx('E0702F'),0)
  elif kind=='puri':
    for k in range(3): g.el(x-10+k*10,y-k*14,110,22,hx('D9A04E'),6)
  elif kind=='naan': g.el(x,y,135,30,hx('F0D29A'),7); [g.el(x+a,y-6,10,6,hx('B07A3A'),0) for a in(-70,-20,40,90)]
  elif kind=='jalebi':
    for a in(-60,0,60):
      c=g.c; c.new_path()
      for i in range(30): q=i*.45; r=4+i*.9; c.line_to(x+a+r*math.cos(q),y-4+r*.7*math.sin(q))
      c.set_source_rgba(*hx('F28C1E')); c.set_line_width(9); c.stroke()
  elif kind=='jamun':
    for a in(-50,0,50): g.el(x+a,y-6,28,26,hx('6E2E18'),6); g.el(x+a-8,y-14,7,5,(1,1,1,.5),0)
  else: g.el(x,y-14,40,40,hx('FFC52E'),7); [g.el(x+a,y-14+b,4,4,hx('D9900F'),0) for a,b in((-15,-10),(10,5),(0,-25),(18,-18))]
def decor(g,t):
  g.rc(0,0,W,H,hx('7A1E3A'))
  for i in range(0,12): g.rc(i*95,0,46,1300,(1,.75,.4,.12))
  c=g.c
  for row,(y0,sag) in enumerate(((330,90),(470,70))):
    for i in range(26):
      k=i/25; x=-20+k*1120; y=y0+sag*4*k*(1-k)
      g.el(x,y,20,20,hx('F28C1E') if i%2 else hx('FFC52E'),4)
  for i in range(14):
    on=(i+int(t*4))%3
    g.el(40+i*78,560,9,9,(1,.95,.6) if on else (.5,.4,.3),0)
  g.rc(0,1240,W,700,hx('D8B37A')); g.rc(0,1225,W,22,OL)
def buffet(g,t):
  g.po([(640,1010),(1100,1010),(1100,1250),(640,1250)],WH,9)
  g.rc(640,1010,460,40,hx('F2C230'))
  for x in(720,850,980):
    g.el(x,960,60,52,hx('C9952E'),8); g.rr(x-66,912,132,24,10,hx('B07A1E'),7)
    c=g.c; c.new_path()
    for k in range(10): c.line_to(x+10*math.sin(k*.7+t*4),895-k*12)
    c.set_source_rgba(1,1,1,.5); c.set_line_width(8); c.stroke()
  g.rr(720,1080,300,90,14,hx('7A1E3A'),7); g.tx('BUFFET',870,1150,64,YE)
def stack(g,t,px,py,ang):
  c=g.c; c.save(); c.translate(px,py); c.rotate(ang)
  g.el(0,0,150,26,WH,8); g.el(0,-4,110,14,hx('EEEEEE'),0)
  y=-26
  for i,kd in enumerate(FOOD):
    ti=21.3+.4*i
    if t<ti: break
    dy=-200*(1-out(t,ti,ti+.15)); bx=math.sin(t*5+i*.5)*i*4*(1+E(t,24.2,24.9)*3)
    food(g,kd,bx,y+dy); y-=52
  c.restore()
def pile(g):
  rnd=random.Random(11)
  cols=[WH,hx('F2B531'),hx('F7E6C4'),hx('D9A04E'),hx('F0D29A'),hx('F28C1E'),hx('6E2E18'),hx('FFC52E')]
  for i in range(46):
    a=rnd.random()*pi; r=rnd.random()
    x=380+math.cos(a)*270*r; y=1235-math.sin(a)*150*r
    g.el(x,y,30+rnd.random()*40,18+rnd.random()*20,cols[i%8],6,rnd.random())
def s_mon(g,t):
  c=g.c; c.save()
  sh=math.exp(-cl(t-25.15,0,9)*7)*(t>25.15); c.translate(math.sin(t*90)*16*sh,math.sin(t*70)*12*sh)
  decor(g,t); buffet(g,t)
  mx=L(-200,360,out(t,19.95,20.9)); my=1010; walk=t<20.9
  if t<25.15:
    bob=-10*abs(math.sin(t*9)) if walk else 0
    hr=(170,-250)
    look=(.5,-.9) if t>21.3 else (.6,0)
    mood='o' if 24.2<t else 'n'
    monkey(g,mx,my+bob,1.0,t,(-140,180),hr,mood,False,look)
    px,py=mx+170,my+bob-250
    ang=0
    if t>24.95: k=cl((t-24.95)/.2); ang=-1.7*k*k
    stack(g,t,px,py,ang)
  else:
    up=back(t,25.7,26.0) if t>25.7 else 0
    hy=L(1300,1110,up)
    grin=t>27.4
    arm=E(t,27.4,27.75)
    hr=(L(60,180,arm),L(160,-300,arm))
    monkey(g,380,hy,1.0,t,(-140,180),hr,'g' if grin else 'n',False,(0,0) if not grin else (.5,-.4),False)
    if up>0:
      c.save(); c.translate(380,hy-205); c.rotate(.25); g.el(0,0,120,20,WH,7); c.restore()
      if not grin:
        ch=math.sin(t*14)*4; g.el(380,hy-30+ch,30,27,hx('6E2E18'),6)
    pile(g)
    if arm>0:
      bx,by=380+hr[0],hy+hr[1]
      g.el(bx,by,190,32,WH,9); g.el(bx,by-5,140,16,hx('EEEEEE'),0)
  c.restore()
  def r2(): g.rr(-200,-80,400,160,24,YE,10); g.tx('ROUND 2',0,40,110,BK)
  pop(g,t,27.6,760,520,r2,.08)

SC=[(0,2.05,lambda g,t:desk(g,t,0,['AAJ KI 3','BEKAAR KHABREIN'])),(2.05,10.55,s_cat),(10.55,19.95,s_dog),(19.95,29.0,s_mon),(29.0,99,lambda g,t:desk(g,t,29.0,['AISA EK DOST','HAI?']))]
CAP=[(0,2.05,'AAJ KI 3 BEKAAR KHABREIN'),(2.05,3.2,'NUMBER TEEN'),(3.2,5.6,'BILLI KO SWEATER PEHNAYA'),(5.6,8.5,'BILLI NE CHALNA BAND KIYA'),(8.5,9.5,'THAND GAYI...'),(9.5,10.55,'IZZAT BHI GAYI'),
(10.55,11.8,'NUMBER DO'),(11.8,14.55,'CHOWKIDAR KA RAAT BHAR PEHRA'),(14.55,16.8,'COOKER KI PEHLI SEETI'),(16.8,18.2,'SURAKSHA VIBHAAG'),(18.2,19.95,'AB TABLE KE NEECHE'),
(19.95,21.1,'NUMBER EK'),(21.1,24.95,'BANDAR JI: BAS EK PLATE'),(24.95,26.1,'PLATE GIR GAYI'),(26.1,27.4,'UNKA KEHNA HAI...'),(27.4,29.15,'"YE TOH STARTER THA"'),
(29.15,31.5,'AISA EK DOST HAI?'),(31.5,99,'YE USE BHEJ DO')]

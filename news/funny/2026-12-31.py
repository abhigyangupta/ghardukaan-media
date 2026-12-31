# Funny reel 2026-12-31: billi ka sankalp ("ab kuchh nahi nochungi", phir sankalp hi noch diya), doggy cake ka chowkidar ("cake kaato" -> poora kaat liya), bandar ji ki ulti ginti (ungliyan, pair, poonch khatam; ginti poori hui tab tak subah).
from engine import *
LABEL='MASTI'
DATE=''
T=33.9
VOICE=[(f'../voice/funny-2026-12-31/{f}.mp3',t) for f,t in (('h',.05),('a1',3.45),('a2',8.2),('b1',12.0),('b2',15.1),('c1',20.3),('c2',25.3),('d',30.8))]
SRC=[]
GRN=hx('19A65A'); PAPER=hx('FFF8E7'); CAKE=hx('F7A8C0'); CREAM=hx('FFF4F0'); WOOD=hx('A0703F')
SFX=[(7.8,'slide',500,700,.3),(8.1,'slide',700,500,.3),(8.45,'slide',500,800,.3),(8.75,'ding',84),
(9.15,'ding',93),(9.45,'slide',300,900,.3),(9.75,'thud',150),(9.9,'slide',1200,500,.25),(10.2,'slide',1200,500,.25),(10.5,'slide',1200,500,.25),
(10.95,'thud',110),(11.05,'thud',90),(11.15,'thud',100),(11.35,'thud',70),(11.4,'ding',72),
(13.1,'ding',79),(15.3,'win'),(16.7,'ding',88),(17.7,'slide',300,600,.5),(18.3,'thud',80),(18.32,'thud',120),(19.04,'ding',96),(19.2,'ding',100),
(21.4,'ding',84),(23.16,'ding',81),(23.99,'ding',79),(24.7,'ding',77),(25.3,'ding',76),(26.37,'slide',300,700,.35),(27.23,'slide',400,1000,.4),
(27.55,'ding',74),(27.75,'ding',72),(27.92,'ding',71),(28.09,'win'),(29.4,'slide',600,250,1.0)]
TICKER='SANKALP KE TUKDE BATORNE KA KAAM JAARI   •   CAKE KI PLATE NE CHUPPI SAADHI   •   BANDAR JI AB GINTI KI TUITION LENGE   •   '
NUM=[(3.45,12.0,3),(12.0,20.3,2),(20.3,30.8,1)]

def label(g,txt,col=WH,tc=BK,w=760):
  g.rr(-w/2,-72,w,144,26,col,9); g.tx(txt,0,32,84,tc,maxw=w-60)
def card(g,lab,ok):
  g.rr(-380,-70,760,140,26,WH,9); g.tx(lab,-340,26,72,BK,'l',maxw=540); g.el(290,0,52,52,GRN if ok else RED,7)
  g.tx('✓' if ok else '✗',290,30,80,WH,font='DejaVu Sans',bold=True)
def boom(g,t,a,x,y,txt,sz=110,r=-.08):
  k=back(t,a,a+.2); c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(max(k,.01),max(k,.01)); g.tx(txt,0,0,sz,YE,ow=22); c.restore()
def hat(g,x,y,s,r=0,col=None):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); col=col or hx('3FA7D6')
  g.po([(-55,0),(55,0),(0,-150)],col,7)
  for k in(.3,.6): g.ln([(-55*(1-k)+2,-150*k),(55*(1-k)-2,-150*k)],YE,10,False)
  g.el(0,-152,20,20,YE,6); c.restore()
def confetti(g,t,a,d=2.2,n=60):
  if not a<t<a+d: return
  rnd=random.Random(7)
  for i in range(n):
    x0=rnd.uniform(0,W); v=rnd.uniform(500,900); ph=rnd.uniform(0,6); col=rnd.choice((RED,YE,hx('3FA7D6'),GRN,PK))
    u=t-a; x=x0+40*math.sin(u*4+ph); y=250+v*u-rnd.uniform(0,300)
    if 250<y<1360:
      c=g.c; c.save(); c.translate(x,y); c.rotate(u*6+ph); g.rc(-12,-6,24,12,col); c.restore()
def catsit(g,x,y,s,t,mood,lx,ly,paw):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  q=math.sin(t*5)*30
  g.ln([(-90,-40),(-210,-20),(-200+q,-150),(-150+q,-190)],OR,34)
  g.el(-30,-95,125,105,OR); g.el(-70,-22,60,26,OR); g.el(20,-22,46,24,CRM)
  if paw: g.ln([(60,-120),paw],OR,40); g.el(*paw,30,26,CRM)
  else: g.el(70,-22,46,24,OR)
  cathead(g,52,-235,mood,t,lx,ly); c.restore()

# ---------- #3 billi ka sankalp ----------
PX0,PX1,PY0,PY1=600,1010,430,1150
def paper_body(g,t):
  g.rr(PX0,PY0,PX1-PX0,PY1-PY0,14,PAPER,9)
  g.tx('SANKALP 2027',805,535,74,RED,maxw=360)
  g.ln([(640,570),(970,570)],RED,5,False)
  for i,l in enumerate(('AB KUCHH','NAHI','NOCHUNGI!')): g.tx(l,805,680+i*105,88,BK,maxw=360)
  g.ln([(650,1085),(960,1085)],BK,4,False); g.tx('SIGN:',655,1070,34,BK,'l','Poppins',True)
  p=E(t,7.8,8.7)
  if p>0:
    c=g.c; c.new_path(); n=int(40*p)+1
    for k in range(n): u=k/40; c.line_to(760+190*u,1060-22*math.sin(u*26)-10*u)
    c.set_source_rgba(.1,.2,.7,1); c.set_line_width(6); c.stroke()
  # claw gashes left by the sliding cat
  if t>9.75:
    sy=slide_y(t)
    for px,py in((-136,-104),(136,-104),(-128,152),(128,152)):
      top=560+py*.8 if py<0 else 560+py*.8
      bot=sy+py*.8
      if bot>top:
        for k in(-16,0,16): g.ln([(805+px*.8+k,top),(805+px*.8+k*1.1,min(bot,PY1-10))],hx('6B3A1A'),6,False)
def slide_y(t): return L(560,1000,E(t,9.75,10.9))
def s_cat(g,t):
  c=g.c; room(g,hx('FFE3B8'),hx('FFD9A0'),hx('C9784A'))
  # easel legs
  for a,b in((650,600),(960,1010)): g.ln([(a,1150),(b,1240)],WOOD,22)
  # paper as 6 strips that fall apart after the shredding
  n=6; sw=(PX1-PX0)/n
  for i in range(n):
    tf=10.95+i*.06; c.save()
    if t>tf:
      u=t-tf; k=cl(u/.45); cx=PX0+sw*(i+.5); cy=(PY0+PY1)/2
      dy=min(1250-cy-25,1600*u*u); rr=(1 if i%2 else -1)*1.5*k
      c.translate(cx+(i-2.5)*60*k,cy+dy); c.rotate(rr); c.translate(-cx,-cy)
    c.rectangle(PX0+sw*i-6,PY0-20,sw+12,PY1-PY0+40); c.clip(); paper_body(g,t); c.restore()
  # cat
  if t<9.45:
    paw=None
    if t>7.55:
      k=E(t,7.55,7.8); wig=(8*math.sin(t*30),6*math.cos(t*26)) if 7.8<t<8.7 else (0,0)
      tgt=((760+190*E(t,7.8,8.7)-420)/.8+wig[0],(1060-1240)/.8+wig[1])
      paw=(L(70,tgt[0],k),L(-30,tgt[1],k))
      if t>8.75: paw=(L(paw[0],70,E(t,8.75,9.0)),L(paw[1],-30,E(t,8.75,9.0)))
    if t<7.55: mood,lx,ly='c',.6,-.3
    elif t<8.9: mood,lx,ly='n',.8,-.2
    else: mood,lx,ly='s',.9,-.6
    nod=.04*math.sin(t*4) if t<7.5 else 0
    c.save(); c.translate(420,1240); c.rotate(nod); c.translate(-420,-1240)
    catsit(g,420,1240,.8,t,mood,lx,ly,paw)
    if paw:
      wx,wy=420+paw[0]*.8,1240+paw[1]*.8
      c.save(); c.translate(wx,wy); c.rotate(-.6); g.rr(-8,-90,16,100,6,hx('2B4FB8'),5); c.restore()
    c.restore()
    if t>9.05:
      for i,(sx,sy) in enumerate(((560,900),(620,960))):
        if int(t*8+i)%2: g.tx('!',sx,sy,80,YE,ow=10)
  elif t<9.75:
    k=E(t,9.45,9.75); x=L(420,805,k); y=L(1100,560,k)-120*math.sin(k*pi)
    cat(g,x,y,'fly',t,L(-.5,0,k),.8,.8)
  elif t<10.95:
    y=slide_y(t)+6*math.sin(t*40); cat(g,805,y,'splat',t,.04*math.sin(t*30),.8,.8)
    if int(t*10)%2: g.tx('KHRRR!',805,y-230,70,YE,ow=12)
  else:
    k=E(t,10.95,11.25); y=L(1000,1240,k); catsit(g,L(805,560,k),y,.8,t,'c' if t>11.25 else 's',.2,-.2,None)
  if 4.6<t<6.6: pop(g,t,4.65,540,355,lambda:label(g,'NAYE SAAL KA SANKALP',YE),-.03)
  if t>11.35: pop(g,t,11.38,540,440,lambda:card(g,'UMAR: 2 SECOND',False),-.02)

# ---------- #2 doggy cake ka chowkidar ----------
def clock(g,x,y,r,hh,mm,lab=None):
  g.el(x,y,r,r,WH,9); g.el(x,y,r*.08,r*.08,BK,0)
  for i in range(12): a=i*pi/6; g.ln([(x+r*.82*math.sin(a),y-r*.82*math.cos(a)),(x+r*.92*math.sin(a),y-r*.92*math.cos(a))],BK,5,False)
  am=mm/60*2*pi; ah=((hh%12)+mm/60)/12*2*pi
  g.ln([(x,y),(x+r*.5*math.sin(ah),y-r*.5*math.cos(ah))],BK,12,False)
  g.ln([(x,y),(x+r*.78*math.sin(am),y-r*.78*math.cos(am))],RED,7,False)
  if lab:
    g.rr(x-110,y+r+16,220,72,14,BK,0); g.tx(lab,x,y+r+72,56,YE)
def window(g,x,y,w,h,dawn=0):
  sky=tuple(L(a,b,dawn) for a,b in zip(hx('1B2550'),hx('FFB36B')))
  g.rr(x,y,w,h,12,sky,9)
  if dawn<.6:
    rnd=random.Random(3)
    for i in range(9): g.tx('✦',x+rnd.uniform(20,w-20),y+rnd.uniform(40,h-20),30,(1,1,.8,1-dawn),font='DejaVu Sans')
    g.el(x+w-60,y+60,28,28,(1,1,.85,1-dawn/.6),0)
  if dawn>0:
    g.c.save(); g.c.rectangle(x,y,w,h); g.c.clip(); g.el(x+w/2,y+h+40-dawn*150,70,70,hx('FFE36B'),0); g.c.restore()
  g.ln([(x+w/2,y),(x+w/2,y+h)],BK,8,False); g.ln([(x,y+h/2),(x+w,y+h/2)],BK,8,False)
def cake(g,x,y,t):
  g.rr(x-140,y-170,280,170,26,CAKE,8); g.rr(x-140,y-170,280,40,20,CREAM,7)
  for k in range(5): g.el(x-110+k*55,y-130,16,22,CREAM,0)
  for k,d in ((-40,'2'),(40,'7')):
    g.rr(x+k-20,y-260,40,90,10,YE,6); g.tx(d,x+k,y-195,52,BK)
    fl=1+.15*math.sin(t*20+k); g.el(x+k,y-285,12,24*fl,hx('FF8A1E'),4)
def s_dog(g,t):
  c=g.c; room(g,hx('D7D0F0'),hx('CBC3EA'),hx('8E6E52'))
  window(g,70,430,260,280)
  if t<15.3: mm=58+2*(t-12)/3.3; hh=11; lab='11:'+f'{int(mm):02d}'
  else: hh,mm,lab=0,0,'12:00'
  clock(g,770,560,85,hh,mm,lab)
  confetti(g,t,15.3)
  # table
  g.rr(300,1000,520,40,10,WOOD,9)
  for a in(330,760): g.rr(a,1040,32,200,6,hx('8A5E33'),8)
  g.el(560,1000,190,26,WH,8)
  if t<18.3: cake(g,560,995,t)
  else:
    for k in range(6): g.el(470+k*36,990-8*(k%2),9,6,hx('F7A8C0'),0)
  # monkey with party hat on the left
  sp=16.64<t<17.7
  mhl=(-150,170); mhr=(170,-40+12*math.sin(t*14)) if sp else (150,170)
  monkey(g,175,1045,.68,t,mhl,mhr,'o' if sp else ('s' if t>18.3 else 'n'),False,(.8,0) if t<18.3 else (.9,.3),False)
  hat(g,175,1045-205*.68,.6,-.12)
  if sp:
    k=back(t,16.64,16.9); c.save(); c.translate(330,600); c.scale(max(k,.01),max(k,.01))
    g.rr(-200,-70,400,130,30,WH,9); g.po([(-120,55),(-80,55),(-150,120)],WH,0); g.tx('CAKE KAATO!',0,22,70,RED,maxw=360); c.restore()
  # dog
  g.el(930,1190,110,80,DOG); g.el(930,1205,60,50,CRM,0)
  for q in(-1,1): g.el(930+q*60,1260,40,22,CRM)
  wag=math.sin(t*20); g.ln([(1030,1200),(1080+20*wag,1120-20*abs(wag))],DOG,24)
  if t<17.7: hx_,hy,rt=900,900,0
  elif t<18.3: k=E(t,17.7,18.25); hx_,hy,rt=L(900,620,k),L(900,880,k),L(0,-.35,k)
  else: k=E(t,18.3,18.8); hx_,hy,rt=L(620,900,k),L(880,900,k),L(-.35,0,k)
  doghead(g,hx_,hy,.78,t,False,-.9 if t<18.3 else 0,.4 if t<15.3 else 0,rt)
  if t<17.7 and t>13.0:
    ph=(t*1.3)%1; g.el(hx_+5,hy+75+ph*120,8,8+6*ph,(.7,.9,1,1-ph),3)
  if t>18.3:
    bul=1+.25*math.exp(-(t-18.3)*2)
    for q in(-1,1): g.el(hx_+q*80*.78,hy+60*.78,40*bul,30*bul,DOG,0)
    for a,b,r in((-50,85,22),(10,100,16),(55,80,20),(-15,70,12)): g.el(hx_+a*.78,hy+b*.78,r,r*.8,CREAM,4)
    g.el(hx_+30,hy+95,10,7,CAKE,0)
  hat(g,hx_-10,hy-100,.6,.15+rt,hx('F06292'))
  if 18.28<t<19.0: boom(g,t,18.3,400,560,'CHOMP!',130,.06)
  if 13.1<t<15.2: pop(g,t,13.1,540,375,lambda:label(g,'CHOWKIDAR: DOGGY',WH,BK,640),-.03)
  if t>19.04: pop(g,t,19.04,540,375,lambda:card(g,'CAKE: KAAT DIYA',True),-.02)

# ---------- #1 bandar ji ki ulti ginti ----------
def monkey3(g,x,y,s,t,hl,hr,mood,look,foot,tl):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  w=20*math.sin(t*3); te=(L(210+w,-40,tl),L(-30,-300,tl)); tc=(L(290+w,330,tl),L(0,-150,tl))
  g.ln([(90,120),(260,160),tc,te],BR,28)
  if tl>.5: g.el(te[0],te[1],22,22,BR,0)
  g.el(0,110,112,130,BR); g.el(0,130,70,88,TAN,0)
  g.el(-92,225,62,34,TAN)
  if foot<=0: g.el(92,225,62,34,TAN)
  for q in(-1,1): g.el(q*135,-85,42,46,BR); g.el(q*135,-85,22,26,TAN,0)
  g.el(0,-90,132,122,BR); g.el(-42,-105,58,60,TAN,0); g.el(42,-105,58,60,TAN,0); g.el(0,-42,96,62,TAN,0)
  for q in(-1,1): eye(g,q*42,-108,29,*look,.55)
  g.el(-10,-58,6,5,BK,0); g.el(10,-58,6,5,BK,0)
  if mood=='g':
    c.new_path(); c.arc(0,-40,58,.1,pi-.1); c.close_path(); g.fs(WH,7); g.ln([(-46,-14),(46,-14)],BK,4,False)
    for k in(-24,0,24): g.ln([(k,-32),(k,8)],BK,4,False)
  elif mood=='o': g.el(0,-22,20,18,hx('8E2430'),6)
  elif mood=='w': g.ln([(-30,-22),(-15,-30),(0,-22),(15,-30),(30,-22)],BK,7,False)
  else: c.new_path(); c.arc(8,-46,34,.4,pi-.6); c.set_source_rgba(*BK); c.set_line_width(7); c.stroke()
  for q,h in((-1,hl),(1,hr)):
    sh=(q*95,50); m=((sh[0]+h[0])/2+q*34,(sh[1]+h[1])/2+40)
    g.ln([sh,m,m,h],BR,36)
  if foot>0:
    ft=(L(92,250,foot),L(225,60,foot)); kn=(L(120,210,foot),L(200,190,foot))
    g.ln([(60,190),kn,kn,ft],BR,36); g.el(ft[0],ft[1],44,30,TAN,7,-.6*foot)
    for k in(-2,-1,0,1,2): g.el(ft[0]+38*math.cos(-1.2+k*.35),ft[1]-30+38*math.sin(-1.2+k*.35)+20,9,9,TAN,4)
  c.restore()
def hand(g,x,y,nf,q):
  g.el(x,y,34,34,TAN,7)
  for j in range(5):
    a=-pi/2+q*(j-2)*.42
    if j<nf: g.el(x+52*math.cos(a),y+52*math.sin(a),11,20,TAN,5,a+pi/2)
def sleeper_cat(g,x,y,t,sl):
  c=g.c; g.el(x,y+40,120,60,OR); g.el(x-20,y+55,60,30,CRM,0)
  c.save(); c.translate(x+30,y-40); c.rotate(L(0,.5,sl)); c.translate(0,L(0,40,sl)); c.scale(.7,.7)
  cathead(g,0,0,'c' if sl>.5 else 'n',t,.6,0); c.restore(); hat(g,x+30+L(0,60,sl),y-120+L(0,40,sl),.5,L(-.1,.7,sl),hx('9C6ADE'))
def sleeper_dog(g,x,y,t,sl):
  c=g.c; g.el(x,y+60,120,70,DOG); g.el(x+10,y+70,60,40,CRM,0)
  hy=y-60+L(0,50,sl); doghead(g,x,hy,.62,t,False,-.6,0,L(0,-.45,sl))
  if sl>.5:
    c.save(); c.translate(x,hy); c.rotate(L(0,-.45,sl)); c.scale(.62,.62)
    for q in(-1,1): g.el(q*55,-28,38,38,DOG,0); g.ln([(q*55-26,-24),(q*55,-12),(q*55+26,-24)],BK,7,False)
    c.restore()
  hat(g,x-20,hy-95,.5,-.3+L(0,-.4,sl),hx('F06292'))
def zzz(g,t,x,y):
  for i in range(3):
    u=((t*.8+i/3)%1); g.tx('Z',x+40*u+i*10,y-120*u,40+30*u,(1,1,1,1-u),ow=6)
def s_mon(g,t):
  c=g.c; room(g,hx('2E3566'),hx('343C70'),hx('5B4A6B'))
  dawn=E(t,27.3,29.6); window(g,60,430,250,270,dawn)
  # time: 11:59 -> 12:00 at "aath", then runs to 5:30
  if t<24.7: hh,mm=11,59
  else:
    m=330*E(t,25.3,29.4); hh,mm=int(m//60),m%60
  lab=(f'{12 if hh==0 else hh}:{int(mm):02d}') if not(hh==11) else '11:59'
  clock(g,890,575,90,hh,mm,lab)
  sl=E(t,26.3,29.3)
  sleeper_cat(g,150,1150,t,sl); sleeper_dog(g,940,1120,t,sl)
  if t>29.3: zzz(g,t,230,1000); zzz(g,t,990,980)
  S=1.25; MX,MY=540,960
  nf=10
  if t>23.99: nf=9
  if t>24.7: nf=8
  if t>24.9: nf=int(L(8,0,E(t,24.9,25.3)))
  foot=E(t,26.37,26.7)*(1-E(t,28.0,28.3)); tl=E(t,27.23,27.6)*(1-E(t,28.0,28.3))
  if t<21.3: hl,hr=(-150,170),(150,170)
  elif t<23.0: hl,hr=(-150,170),(180,-170+10*math.sin(t*8))
  elif t<25.3: hl,hr=(-230,0),(230,0)
  elif t<28.09:
    sh=10*math.sin(t*30) if t<26.3 else 0; hl,hr=(-240+sh,-80),(240-sh,-80)
  else:
    j=math.sin(t*14); hl,hr=(-230,-260+20*j),(230,-260+20*j)
  if t<23.0: mood,look='n',(0,0)
  elif t<25.3: mood,look='o',(0,.5)
  elif t<28.09: mood,look='w',((-.8 if t<26.37 else .9),(.2 if t<27.23 else -.6))
  else: mood,look='g',(0,0)
  jy=-40*abs(math.sin((t-28.09)*7)) if 28.09<t<29.3 else 0
  monkey3(g,MX,MY+jy,S,t,hl,hr,mood,look,foot,tl)
  for q,h in((-1,hl),(1,hr)):
    hx_,hy=MX+h[0]*S,MY+jy+h[1]*S
    n=cl(nf-(0 if q<0 else 5),0,5) if q<0 else cl(nf-5,0,5)
    if q<0: n=min(5,nf)
    hand(g,hx_,hy,n if t<28.09 else 5,q)
  hat(g,MX+10,MY+jy-205*S,.85,.1)
  confetti(g,t,28.09,2.0,40)
  # big countdown number
  seq=[(23.16,'10'),(23.99,'9'),(24.7,'8'),(25.3,'7?'),(26.37,'6?'),(27.23,'5?'),(27.55,'4'),(27.75,'3'),(27.92,'2'),(28.09,'1!')]
  cur=[s for a,s in seq if t>=a]
  if cur and t<29.35:
    a=[a for a,s in seq if t>=a][-1]; k=back(t,a,a+.2); c.save(); c.translate(540,420); c.scale(max(k,.01),max(k,.01))
    g.el(0,0,82,82,YE if cur[-1]!='1!' else GRN,9); g.tx(cur[-1],0,32,90 if len(cur[-1])<3 else 74,BK); c.restore()
  if 25.3<t<26.37: pop(g,t,25.32,540,1290-100,lambda:label(g,'UNGLIYAN: KHATAM',WH,BK,640),-.02)
  if 26.37<t<27.23: pop(g,t,26.4,540,1190,lambda:label(g,'PAIR: KHATAM',WH,BK,560),.02)
  if 27.23<t<28.05: pop(g,t,27.26,540,1190,lambda:label(g,'POONCH: KHATAM',WH,BK,600),-.02)
  if t>29.4: pop(g,t,29.4,540,375,lambda:card(g,'5 GHANTE LATE',False),-.02)

SC=[(0,3.45,lambda g,t:(desk(g,t,0,['AAJ KI 3 GHATNAAYEIN','SAAL NAYA, AADATEIN WAHI']),confetti(g,t,0,3.45,30))),(3.45,12.0,s_cat),(12.0,20.3,s_dog),(20.3,30.8,s_mon),(30.8,99,lambda g,t:desk(g,t,30.8,['AISA EK DOST','HAI?']))]
CAP=[(0,1.5,'AAJ KI 3 GHATNAAYEIN'),(1.5,3.45,'SAAL NAYA, AADATEIN WAHI'),
(3.45,4.6,'NUMBER TEEN'),(4.6,6.6,'BILLI KA NAYA SANKALP'),(6.6,8.2,'"AB KUCHH NAHI NOCHUNGI"'),(8.2,9.4,'SIGN HOTE HI...'),(9.4,11.1,'SANKALP HI NOCH DIYA'),(11.1,12.0,'SANKALP KI UMAR: 2 SEC'),
(12.0,13.0,'NUMBER DO'),(13.0,15.1,'DOGGY: CAKE KA CHOWKIDAR'),(15.1,16.6,'BAJE BAARAH...'),(16.6,17.7,'SAB BOLE: CAKE KAATO!'),(17.7,19.0,'DOGGY NE KAAT LIYA...'),(19.0,20.3,'...POORA CAKE'),
(20.3,21.3,'NUMBER EK'),(21.3,23.1,'BANDAR JI KI ULTI GINTI'),(23.1,25.3,'DAS... NAU... AATH...'),(25.3,26.35,'UNGLIYAN KHATAM'),(26.35,27.2,'PAIR KHATAM'),(27.2,28.05,'POONCH BHI KHATAM'),(28.05,29.35,'GINTI POORI!'),(29.35,30.8,'PAR SAB SO CHUKE THE'),
(30.8,32.1,'AISA EK DOST HAI?'),(32.1,99,'YE USE BHEJ DO')]

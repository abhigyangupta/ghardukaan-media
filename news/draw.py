import cairocffi as C, math, sys, subprocess, random
W,H,F=1080,1920,30; T=30.2; OL=(.13,.1,.12)
pi=math.pi
def cl(x,a=0,b=1): return max(a,min(b,x))
def E(t,a,b): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def out(t,a,b): x=cl((t-a)/(b-a)); return 1-(1-x)**3
def back(t,a,b): x=cl((t-a)/(b-a))-1; return 1+2.7*x**3+1.7*x*x
def L(a,b,k): return a+(b-a)*k
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
class G:
  def __init__(s,c): s.c=c
  def fs(s,f,w=8,o=OL):
    c=s.c
    if f: c.set_source_rgba(*f); (c.stroke_preserve if 0 else (c.fill_preserve if w else c.fill))()
    if w: c.set_source_rgba(*o); c.set_line_width(w); c.stroke()
  def el(s,x,y,rx,ry,f,w=8,r=0,o=OL):
    c=s.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); s.fs(f,w,o)
  def rr(s,x,y,w,h,r,f,lw=8,o=OL):
    c=s.c; c.new_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path(); s.fs(f,lw,o)
  def rc(s,x,y,w,h,f): s.c.new_path(); s.c.rectangle(x,y,w,h); s.fs(f,0)
  def po(s,p,f,w=8):
    c=s.c; c.new_path(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); s.fs(f,w)
  def ln(s,p,col,w,ol=True):
    c=s.c; c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    for wd,k in ([(w+16,OL)] if ol else [])+[(w,col)]:
      c.new_path(); c.move_to(*p[0])
      if len(p)==4: c.curve_to(*p[1],*p[2],*p[3])
      else: [c.line_to(*q) for q in p[1:]]
      c.set_source_rgba(*k); c.set_line_width(wd); c.stroke()
  def tx(s,t,x,y,sz,col,al='c',font='Anton',bold=False,ow=0,maxw=None):
    c=s.c; c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL); c.set_font_size(sz)
    a=c.text_extents(t)[4]
    if maxw and a>maxw: sz*=maxw/a; c.set_font_size(sz); a=maxw
    x-= a/2 if al=='c' else 0
    if ow: c.new_path(); c.move_to(x,y); c.text_path(t); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(*OL); c.set_line_width(ow); c.stroke()
    c.new_path(); c.move_to(x,y); c.set_source_rgba(*col); c.show_text(t); return a
WH=(1,1,1);BK=OL
OR=hx('F59A3C');CRM=hx('FFE9CC');PK=hx('F48C9A');BR=hx('8A5532');TAN=hx('EDC49A');DOG=hx('D9A05B');RED=hx('E0232E');YE=hx('FFD12E')
def eye(g,x,y,r,dx=0,dy=0,p=.5): g.el(x,y,r,r,WH,6); g.el(x+dx*r*.45,y+dy*r*.45,r*p,r*p,BK,0); g.el(x+dx*r*.45-r*.15,y+dy*r*.45-r*.18,r*.15,r*.15,WH,0)
def dizzy(g,x,y,r,t):
  g.el(x,y,r,r,WH,6); c=g.c; c.new_path()
  for i in range(40): a=i*.38+t*6; q=r*.8*i/40; c.line_to(x+q*math.cos(a),y+q*math.sin(a))
  c.set_source_rgba(*BK); c.set_line_width(5); c.stroke()
def cathead(g,x,y,m,t,dx=0,dy=0):
  c=g.c
  for s in(-1,1):
    g.po([(x+s*92,y-20),(x+s*84,y-128),(x+s*18,y-82)],OR); g.po([(x+s*76,y-52),(x+s*74,y-98),(x+s*42,y-78)],PK,0)
  g.el(x,y,108,92,OR)
  for k in(-26,0,26): g.ln([(x+k,y-84),(x+k*.8,y-54)],hx('C96F1C'),9,False)
  g.el(x,y+36,54,38,CRM,0)
  for s in(-1,1):
    if m=='d': dizzy(g,x+s*44,y-8,29,t*s)
    else: eye(g,x+s*44,y-8,29,dx,dy,.62 if m=='c' else .3)
    for k in(0,18): g.ln([(x+s*58,y+30+k),(x+s*128,y+20+k*1.7)],BK,4,False)
  g.po([(x-13,y+20),(x+13,y+20),(x,y+34)],PK,4)
  c.new_path()
  if m=='c': c.arc(x-15,y+36,15,0,pi*.95); c.new_sub_path(); c.arc(x+15,y+36,15,.05,pi); c.set_source_rgba(*BK); c.set_line_width(6); c.stroke()
  else: g.el(x,y+55,17,20 if m=='s' else 12,hx('8E2430'),6)
def cat(g,x,y,pose,t,rot=0,sx=1,sy=1):
  c=g.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(sx,sy)
  if pose=='sit':
    w=math.sin(t*22)*9*E(t,2.6,3.9); q=math.sin(t*5)*30
    g.ln([(-90,-40),(-210,-20),(-200+q,-150),(-150+q,-190)],OR,34)
    g.el(-30+w,-95,125,105,OR); g.el(70,-22,46,24,OR); g.el(-70+w,-22,60,26,OR); g.el(20,-22,46,24,CRM)
    cathead(g,52,-235,'c',t,.6,-.9)
  elif pose=='fly':
    g.ln([(-120,0),(-190,20),(-230,-30),(-270,10)],OR,34)
    for a in(-20,25): g.ln([(-90,a),(-190,a+60)],OR,40); g.ln([(80,a),(200,a-30)],OR,40)
    g.el(0,0,150,78,OR); cathead(g,130,-50,'s',t,.7,-.3)
  elif pose=='splat':
    g.ln([(0,130),(40,200),(-30,230),(20,290)],OR,32)
    for s in(-1,1): g.ln([(s*50,-20),(s*170,-130)],OR,42); g.ln([(s*50,100),(s*160,190)],OR,42); g.el(s*170,-130,32,32,CRM); g.el(s*160,190,32,32,CRM)
    g.el(0,50,98,122,OR); g.el(0,65,56,80,CRM,0); cathead(g,0,-95,'s',t,0,0)
  else:
    k=math.sin(t*9)*10
    g.ln([(130,-50),(230,-30),(240,-110),(300,-60+k)],OR,32)
    for i,a in enumerate((-60,10,80,120)): g.ln([(a,-110),(a+(k if i%2 else -k),-215)],OR,38); g.el(a+(k if i%2 else -k),-215,25,25,CRM)
    g.el(30,-85,150,82,OR); g.el(30,-105,95,48,CRM,0); c.save(); c.translate(-165,-95); c.rotate(-.5); cathead(g,0,0,'d',t); c.restore()
  c.restore()
def fridge(g,x,y,sh):
  c=g.c; c.save(); c.translate(x,y); c.rotate(sh)
  g.el(0,2,230,24,(0,0,0,.18),0)
  g.rr(-190,-900,380,890,40,hx('8FD3D6'),10); g.rr(-168,-878,60,846,25,hx('B5E8E8'),0)
  g.ln([(-190,-600),(190,-600)],BK,9,False)
  for a,b in((-770,-660),(-540,-360)): g.ln([(-140,a),(-140,b)],WH,20)
  g.rr(10,-500,110,130,8,hx('FFF3A8'),6); g.tx('DOODH',65,-445,30,BK); g.tx('LAANA',65,-405,30,BK)
  g.el(65,-505,14,14,RED,5)
  # fish jar on top
  g.rr(-70,-1030,140,125,30,(.8,.93,1,.95),8); g.rr(-80,-1060,160,38,12,RED,8)
  g.el(-5,-960,38,20,hx('FFB02E'),5); g.po([(28,-960),(56,-982),(56,-938)],hx('FFB02E'),5); c.restore()
def room(g,wall,tile,floor):
  g.rc(0,0,W,H,wall)
  for i in range(0,7):
    for j in range(0,9): 
      if (i+j)%2: g.rc(i*180-60,j*180-60,180,180,tile)
  g.rc(0,1240,W,700,floor); g.rc(0,1225,W,22,OL)
def meter(g,x,y,lab,v,col,k):
  if k<=0: return
  c=g.c; c.save(); c.translate(x,y); c.scale(k,k)
  g.rr(-430,-75,860,150,30,WH,9); g.tx(lab,-395,-12,52,BK,'l'); g.tx(f'{int(v)}%',318,28,76,col)
  g.rr(-395,14,600,36,18,hx('DDDDDD'),5)
  if v>4: g.rr(-395,14,6*v,36,18,col,5)
  c.restore()
def s_cat(g,t):
  c=g.c; c.save()
  hit=math.exp(-cl(t-4.62,0,9)*7)*(t>4.62); th=math.exp(-cl(t-5.45,0,9)*8)*(t>5.45)
  c.translate(math.sin(t*90)*14*hit,math.sin(t*80)*20*th)
  z=1+.05*E(t,0,4); c.translate(540,900); c.scale(z,z); c.translate(-540,-900)
  room(g,hx('FFE3B8'),hx('FFD9A0'),hx('C9784A'))
  fridge(g,800,1290,.05*hit*math.sin(t*40))
  if t<3.95: 
    g.el(280,1292,190,22,(0,0,0,.18),0); d=E(t,2.4,3.8); cat(g,280,1290,'sit',t,0,1+.1*d,1-.16*d)
    # dream bubble
    k=back(t,.9,1.2)
    if t>.9 and k>0:
      for a,b,r in((370,900,14),(385,850,24)): g.el(a,b,r*k,r*k,WH,6)
      g.el(330,690,200*k,120*k,WH); 
      if k>.8: g.el(320,690,70,38,hx('FFB02E'),7); g.po([(385,690),(440,650),(440,730)],hx('FFB02E'),7); g.el(285,682,8,8,BK,0)
  elif t<4.62:
    k=(t-3.95)/.67; cat(g,L(300,650,k),1120-560*math.sin(k*pi*.62),'fly',t,L(-1.05,-.05,k),1.05,.95)
  elif t<5.45:
    k=(t-4.85)/.6; y=L(640,1130,cl(k)**2.2); q=.75+.25*out(t,4.62,4.8); cat(g,720,y,'splat',t,.03*math.sin(t*30),2-q-.1,q)
    for i in range(7): a=i*.9; r=150+260*(t-4.62); g.ln([(720+r*math.cos(a),640+r*math.sin(a)),(720+(r+50)*math.cos(a),640+(r+50)*math.sin(a))],YE,14) if t<4.95 else 0
  else:
    q=1-.3*th; g.el(430,1292,240,24,(0,0,0,.18),0); cat(g,420,1290,'flop',t,0,1+.25*th,q)
    for i in range(4): a=t*4+i*pi/2; X=250+130*math.cos(a);Y=1045+32*math.sin(a); g.tx('★',X,Y,56,YE,font='DejaVu Sans',ow=10)
  c.restore()
  meter(g,540,430,'AATMAVISHWAS',100*out(t,5.95,6.7),hx('19A65A'),back(t,5.6,5.85) if t>5.6 else 0)
  meter(g,540,610,'TAIYAARI',0,RED,back(t,7.45,7.7) if t>7.45 else 0)
def doghead(g,x,y,s,t,roti=False,lx=0,ly=0,tilt=0,chew=0):
  c=g.c; c.save(); c.translate(x,y); c.rotate(tilt); c.scale(s,s)
  g.el(0,0,150,140,DOG)
  for q in(-1,1): g.el(q*150,10,46,112,BR,8,-q*.22)
  g.el(55,-28,52,58,BR,0)
  g.el(0,62,92,68,CRM,7)
  for q in(-1,1): eye(g,q*55,-28,34,lx,ly,.6)
  bl=(-75,-88),( -30,-72+0); g.ln([(-85,-80),(-35,-98)],BK,10,False); g.ln([(85,-80),(35,-98)],BK,10,False)
  g.el(0,30,32,23,BK,0); g.el(-9,23,9,6,(1,1,1,.7),0)
  if roti:
    k=1+.03*chew; g.el(0,135,150*k,66/k,hx('F2D9A2'),8); 
    for a,b,r in((-90,125,13),(-40,155,17),(20,140,12),(75,158,15),(105,120,10),(50,112,8)): g.el(a,b,r,r*.6,hx('B87A35'),0)
    g.ln([(-60,88),(0,100),(60,88)],BK,8,False)
  else: g.ln([(0,54),(0,78)],BK,6,False); c.new_path(); c.arc(-20,76,20,0,pi); c.new_sub_path(); c.arc(20,76,20,0,pi); c.set_source_rgba(*BK); c.set_line_width(7); c.stroke()
  c.restore()
def s_dog(g,t):
  c=g.c
  if t<13.7:
    c.save(); z=1.02; c.translate(540,800); c.rotate(-.035); c.scale(1.1,1.1); c.translate(-540,-800)
    room(g,hx('B9C9C4'),hx('AFC1BB'),hx('7F8F8A'))
    g.rr(120,440,300,230,14,hx('DDEBE6'),9); g.ln([(270,440),(270,670)],BK,8,False)
    g.rr(620,560,300,40,8,hx('6F7E79'),8)
    for i,h in enumerate((90,120,75)): g.rr(650+i*88,560-h,66,h,12,hx('9FB0AA'),7)
    # dog
    inn=back(t,10.7,11.2); up=E(t,11.5,12.0); grab=t>12.35; gone=E(t,12.75,13.15)
    dx=-gone*900; dy=L(330,40,cl(inn) if t>10.7 else 0)-up*70
    if t>10.7: 
      if gone>0:
        for i in range(3): g.ln([(420+dx+260,980+i*70),(700+dx+260,980+i*70)],WH,10,False)
      for q in(-1,1): g.el(400+dx+q*95,1010,44,30,DOG) if gone==0 else 0
      doghead(g,400+dx,L(1200,850,cl(inn))-up*20-10*math.sin(t*6),1.05,t,grab,.0 if not(up and not grab) else .9,.3 if not grab else 0,-.08*gone+.12*up*(not grab),0)
    # table over dog
    g.rr(60,1010,960,60,14,hx('A98F6C'),9); 
    for a in(130,900): g.rr(a,1070,50,300,6,hx('8E7655'),9)
    g.el(730,1000,190,34,WH,8); 
    n=2 if grab else 3
    for i in range(n): g.el(730,985-i*22,150,30,hx('F2D9A2'),7); g.el(690+i*30,982-i*22,18,7,hx('B87A35'),0)
    if t<12.3:
      for i in range(2):
        c.new_path(); X=700+i*70
        for k in range(20): c.line_to(X+12*math.sin(k*.5+t*5),900-k*7)
        c.set_source_rgba(1,1,1,.6); c.set_line_width(9); c.stroke()
    c.restore()
    g.rc(0,0,W,H,(.02,.16,.1,.2))
    for y in range(0,H,8): g.rc(0,y,W,2,(0,0,0,.13))
    if int(t*2)%2==0: g.el(85,318,17,17,RED,0)
    g.tx('REC  CAM 02 KITCHEN',120,335,48,WH,'l'); s=int((t-9)*1); g.tx(f'02:47:{11+s:02d}',W-250,335,48,WH,'l')
    if t>12.35:
      k=back(t,12.35,12.6); c.save(); c.translate(560,560); c.rotate(-.1); c.scale(k,k); g.tx('CHORI!',0,60,240,YE,ow=34); c.restore()
  else:
    g.rc(0,0,W,H,hx('27477A'))
    for i in range(12): g.rc(0,i*110+230,W,8,(1,1,1,.16)); g.tx(f"{6-i*.5:.1f}'",50,i*110+225,38,(1,1,1,.5),'l','Poppins')
    z=1+.12*E(t,13.7,17.2); c.save(); c.translate(540,760); c.scale(z,z); c.translate(-540,-760)
    g.el(540,1330,330,330,DOG); g.el(540,1330,190,260,CRM,0)
    g.ln([(400,1110),(540,1150),(680,1110)],RED,34)
    lk=-1 if (t-13.7)%1.7<.85 else 1
    doghead(g,540,770,1.75,t,True,lk*.95,-.1,.03*math.sin(t*3),math.sin(t*16))
    # placard
    g.rr(300,1130,480,150,12,BK,8); g.tx('AAROPI NO. 420',540,1228,58,WH)
    g.el(285,1210,50,48,DOG); g.el(795,1210,50,48,DOG); c.restore()
    fl=1-E(t,13.7,13.95); g.rc(0,0,W,H,(1,1,1,fl))
def specs(g,x,y,s,r=0):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
  for q in(-1,1): g.el(q*52,0,44,40,(.05,.05,.1,.92),10); g.ln([(q*52-18,-12),(q*52-2,-22)],(1,1,1,.8),8,False)
  g.ln([(-10,-4),(10,-4)],BK,11,False); c.restore()
def banana(g,x,y,s,r):
  c=g.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.new_path(); c.move_to(-95,-38); c.curve_to(-60,55,60,55,98,-42); c.curve_to(110,-50,118,-28,108,-14); c.curve_to(70,110,-70,110,-112,-22); c.close_path(); g.fs(YE,8); g.ln([(100,-44),(108,-62)],hx('7A5A1E'),14,False); c.restore()
def monkey(g,x,y,s,t,hl,hr,mood='n',sp=False,look=(0,0),tail=True):
  c=g.c; c.save(); c.translate(x,y); c.scale(s,s)
  if tail: g.ln([(90,120),(260,160),(290+20*math.sin(t*3),0),(210+20*math.sin(t*3),-30)],BR,28)
  g.el(0,110,112,130,BR); g.el(0,130,70,88,TAN,0)
  for q in(-1,1): g.el(q*92,225,62,34,TAN)
  for q in(-1,1): g.el(q*135,-85,42,46,BR); g.el(q*135,-85,22,26,TAN,0)
  g.el(0,-90,132,122,BR); g.el(-42,-105,58,60,TAN,0); g.el(42,-105,58,60,TAN,0); g.el(0,-42,96,62,TAN,0)
  if sp: specs(g,0,-105,1.15,.03*math.sin(t*4))
  else:
    for q in(-1,1): eye(g,q*42,-108,29,*look,.55)
  g.el(-10,-58,6,5,BK,0); g.el(10,-58,6,5,BK,0)
  if mood=='g':
    c.new_path(); c.arc(0,-40,58,.1,pi-.1); c.close_path(); g.fs(WH,7); g.ln([(-46,-14),(46,-14)],BK,4,False)
    for k in(-24,0,24): g.ln([(k,-32),(k,8)],BK,4,False)
  elif mood=='o': g.el(0,-22,20,18,hx('8E2430'),6)
  else: c.new_path(); c.arc(8,-46,34,.4,pi-.6); c.set_source_rgba(*BK); c.set_line_width(7); c.stroke()
  for q,h in((-1,hl),(1,hr)):
    sh=(q*95,50); m=((sh[0]+h[0])/2+q*34,(sh[1]+h[1])/2+40)
    g.ln([sh,m,m,h],BR,36); g.el(*h,31,31,TAN)
  c.restore()
def man(g,x,y,t,sp,shock):
  g.rr(x-190,y+150,380,560,120,hx('3E7CC9')); g.po([(x-60,y+152),(x+60,y+152),(x,y+240)],hx('D99A6C'))
  g.el(x-138,y+10,28,40,hx('D99A6C')); g.el(x+138,y+10,28,40,hx('D99A6C'))
  g.el(x,y,138,160,hx('E3A878')); c=g.c
  c.new_path(); c.move_to(x-142,y-20); c.curve_to(x-170,y-230,x+170,y-230,x+142,y-20); c.curve_to(x+100,y-110,x-60,y-120,x-142,y-20); g.fs(hx('2A2024'),8)
  if sp: specs(g,x,y,1.15)
  else:
    for q in(-1,1): g.el(x+q*52,y,11,11,BK,0); g.ln([(x+q*28,y-46-8*shock),(x+q*78,y-40+(-14)*shock)],BK,11,False)
  g.ln([(x-6,y+20),(x-14,y+50),(x+10,y+52)],BK,7,False)
  c.new_path(); c.move_to(x-70,y+80); c.curve_to(x-30,y+50,x+30,y+50,x+70,y+80); c.curve_to(x+30,y+76,x-30,y+76,x-70,y+80); g.fs(hx('2A2024'),6)
  if shock: g.el(x,y+108,26,24*shock+3,hx('8E2430'),6)
  else: g.ln([(x-26,y+104),(x+26,y+104)],BK,7,False)
def outdoor(g):
  g.rc(0,0,W,H,hx('8FD6F2')); g.el(890,420,90,90,hx('FFE36B'),0)
  for a,b in((200,470),(620,360)): 
    for d,r in((-70,45),(0,70),(75,50)): g.el(a+d,b,r*1.4,r,(1,1,1,.9),0)
  for x,h in((0,330),(230,420),(520,290),(760,380),(960,300)): g.rc(x,1300-h-250,220,900,hx('F0B98D') if x%20 else hx('E8A27C')); g.rc(x+50,1330-h-200,45,60,hx('B86F50')); g.rc(x+130,1330-h-200,45,60,hx('B86F50'))
def wall(g):
  g.rc(0,1060,W,900,hx('C9644A')); g.rr(-20,1030,1120,56,8,hx('E9CDA8'),9)
  for j in range(9):
    g.rc(0,1086+j*75,W,6,hx('A84C36'))
    for i in range(9): g.rc(i*150+(j%2)*75,1086+j*75,6,75,hx('A84C36'))
def s_mon(g,t):
  c=g.c; c.save(); fin=E(t,24.9,25.35); z=1+.62*fin; c.translate(540,800); c.scale(z,z); c.translate(-540+fin*-150,-800+fin*40)
  outdoor(g); wall(g)
  mx,my,s=700,800,1.12
  r=E(t,19.3,19.75); b=E(t,19.85,20.4); sn=t>19.78
  MX,MY=300,1080
  home=(-150,170); tgt=((MX-mx)/s,(MY-my)/s-4)
  hl=(L(home[0],tgt[0],r),L(home[1],tgt[1],r)) if not sn else (L(tgt[0],-150,b),L(tgt[1],-90,b))
  hr=(150,170)
  if 21.2<t<23: hr=(L(150,170,back(t,21.2,21.45)),L(170,-60+14*math.sin(t*14),E(t,21.2,21.45)))
  put=E(t,24.9,25.2)
  bn=None
  if t>=22.85:
    k=cl((t-22.85)/.55); bx,by=L(MX+100,mx+165*s,k),L(1180,my-60*s,k)-260*math.sin(k*pi); bn=(bx,by,L(-3,0,k)); hr=(165,-60)
  man(g,MX,MY+10*math.sin(t*3)*(not sn),t,not sn,out(t,19.8,19.95))
  if t>=24.9: hl=(L(-150,-170,put),L(-90,60,put))
  monkey(g,mx,my+(-12*abs(math.sin(t*7)) if t>20.4 else 0),s,t,hl,hr,'g' if t>20.1 else 'n',t>25.1,(-.8,.7) if t<20.4 else (-.4,.3))
  if t<=25.1:
    if sn: specs(g,mx+hl[0]*s,my+hl[1]*s,1.0,.5*b)
  if bn: banana(g,bn[0],bn[1],1.0,bn[2]-.6)
  k=back(t,21.35,21.6)
  if 21.35<t<22.85: 
    g.el(270,600,200*k,140*k,WH,9); g.el(480,690,24*k,24*k,WH,7)
    if k>.7: banana(g,215,590,.95,-.3); g.tx('x1',350,640,96,BK)
  c.restore()
  if t>25.25:
    k=back(t,25.25,25.5); c.save(); c.translate(540,400); c.rotate(-.05); c.scale(k,k); g.tx('FARAAR',0,70,250,YE,ow=36); c.restore()
def s_end(g,t):
  c=g.c; g.rc(0,0,W,H,hx('16264F'))
  c.save(); c.translate(540,760)
  for i in range(16): c.rotate(pi/8); g.po([(0,0),(1600,-120),(1600,120)],(1,1,1,.05),0)
  c.restore()
  k=back(t,27,27.35); 
  c.save(); c.translate(0,(1-k)*500)
  cat(g,190,1090,'sit',2,0,.85,.85); doghead(g,900,900,.95,t,True,-.8,0,.05*math.sin(t*5),math.sin(t*16))
  monkey(g,540,800,1.25,t,(-150,190),(150,190),'g',True,tail=False)
  g.po([(505,935),(575,935),(560,985),(520,985)],RED,7); g.po([(520,985),(560,985),(580,1080),(500,1080)],RED,7)
  g.rr(-30,1050,1140,420,30,hx('E9EEF7'),10); g.rc(0,1080,W,26,RED)
  c.restore()
  g.tx('AISA DOST HAI?',540,480,150,WH,ow=26,maxw=940)
SC=[(0,9.2,s_cat),(9.2,17.2,s_dog),(17.2,27,s_mon),(27,99,s_end)]
CAP=[(0,1.45,'BREAKING NEWS!'),(1.45,2.7,'BILLI NE FRIDGE PAR'),(2.7,5.45,'CHADHNE KA ELAAN KIYA'),(5.45,7.35,'AATMAVISHWAS: 100'),(7.35,9.2,'TAIYAARI: ZERO'),
(9.2,10.3,'NUMBER DO'),(10.3,11.45,'ROTI CHORI'),(11.45,13.7,'CCTV MEIN KAID'),(13.7,15.35,'AAROPI KA BAYAAN:'),(15.35,17.2,'"MAIN TOH BAS SOONGH RAHA THA"'),
(17.2,18.95,'NUMBER EK'),(18.95,21.15,'BANDAR NE CHASHMA CHHEENA'),(21.15,23.6,'FIRAUTI MEIN MAANGA KELA'),(23.6,25.05,'KELA DE DIYA GAYA'),(25.05,27,'CHASHMA AB BHI FARAAR'),
(27,28.55,'AISA KOI DOST HAI?'),(28.55,99,'YE USE BHEJ DO')]
NUM=[(0,3),(9.2,2),(17.2,1)]
TK='PADOSI KE KUTTE NE COMMENT KARNE SE INKAAR KIYA   •   FRIDGE KI HAALAT STHIR   •   KELE KE DAAM MEIN UCHHAAL   •   ROTI KI TALAASH JAARI   •   '
def hud(g,t):
  c=g.c
  g.rr(50,130,470,92,16,RED,0); g.tx('RANDOMLY RELEVANT',285,196,56,WH,maxw=420)
  g.rr(535,130,170,92,16,WH,0); g.tx('NEWS',620,196,56,BK)
  if t<27:
    n=[(a,b) for a,b in NUM if t>=a][-1]; k=back(t,n[0],n[0]+.3) if n[0] else 1
    c.save(); c.translate(960,190); c.scale(k,k); g.el(0,0,76,76,YE,9); g.tx(f'#{n[1]}',0,30,82,BK); c.restore()
  a,b,s=[q for q in CAP if q[0]<=t<q[1]][0]; k=out(t,a,a+.16) if a else 1
  g.rc(0,1370,W,170,WH); g.rc(0,1370,18,170,RED)
  c.save(); c.rectangle(0,1370,W,170); c.clip(); g.tx(s,540,1494+(1-k)*60,112,RED if s in('BREAKING NEWS!','NUMBER DO','NUMBER EK') else BK,maxw=960); c.restore()
  g.rc(0,1540,W,380,hx('0F1B3B')); g.rc(0,1540,W,66,hx('16264F')); x=40-t*130; w=g.tx(TK,x,1588,40,WH,'l','Poppins',True); g.tx(TK,x+w,1588,40,WH,'l','Poppins',True)
def frame(t):
  s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); g=G(c)
  [q for q in SC if q[0]<=t<q[1]][0][2](g,t); hud(g,t); s.flush(); return s
if __name__=='__main__':
  if sys.argv[1]=='s':
    import numpy as np,cv2
    ts=[float(x) for x in sys.argv[2:]]; R=[]
    for t in ts: R.append(cv2.resize(np.frombuffer(frame(t).get_data(),np.uint8).reshape(H,W,4)[:,:,:3],(432,768),interpolation=cv2.INTER_AREA))
    while len(R)%5: R.append(R[0]*0)
    cv2.imwrite('sheet.jpg',np.vstack([np.hstack(R[i:i+5]) for i in range(0,len(R),5)]))
  else:
    a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    p=subprocess.Popen(f'ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r {F} -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {o}'.replace('-nostdin ',''),shell=True,stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(bytes(frame(i/F).get_data()))
    p.stdin.close(); sys.exit(p.wait())

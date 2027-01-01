# Episode 2027-01-01 (three stories). Copy this file for a new day and redraw the scenes.
from engine import *
DATE='1 JAN 2027'
T=34.5
VOICE=[(f'../voice/2027-01-01/{f}.mp3',t) for f,t in (('h',.05),('a1',2.72),('a2',7.80),('b1',13.28),('b2',18.30),('c1',22.75),('c2',27.40),('d',31.85))]
SOURCES=['https://www.dailyprabhat.com/arunachal-pradesh-welcomes-indias-first-sunrise-of-2027/','https://english.metrovaartha.com/news/kerala/kochi-metro-logs-record-ridership-revenue-on-new-years-eve','https://www.newsbytesapp.com/news/india/kochi-metro-sets-all-time-ridership-record-on-new-years-eve/tldr','https://www.dtnext.in/news/tamilnadu/southern-railway-releases-2027-timetable-speeds-up-74-trains-including-nine-old-trains','https://www.railway.supply/southern-railway-speeds-up-74-trains/','https://www.businesstoday.in/india/story/railways-timetable-from-from-january-1-2027-100-trains-to-be-added-lower-journey-times-for-12-trains-details-here-576342-2026-12-31','https://www.thedailyjagran.com/india/news/southern-railway-update-70-express-superfast-and-passenger-trains-to-get-new-numbers-from-jan-1-check-list-10341616']
SFX=[(3.0,'slide',200,700,1.2),(4.6,'ding',79),(6.0,'ding',84),(8.4,'ding',88),(8.6,'ding',88),(8.8,'ding',88),(9.6,'win'),(11.9,'thud',80),
(14.5,'slide',400,800,1.0),(16.9,'ding',76),(17.3,'thud',90),(18.35,'win'),(20.75,'ding',84),(21.2,'thud',70),
(23.9,'slide',300,1200,.7),(25.3,'ding',79),(25.5,'ding',84),(27.5,'slide',1200,300,.8),(29.6,'win'),(30.4,'thud',80),(31.0,'ding',72)]
def hills(g,t):
  g.po([(-50,1250),(200,760),(420,1020),(640,700),(900,980),(1130,780),(1130,1400),(-50,1400)],hx('2E6B4F'),8)
  g.po([(-50,1400),(-50,1060),(300,900),(560,1120),(820,960),(1130,1100),(1130,1400)],hx('23543D'),8)
  for x in(120,260,760,980):
    g.po([(x,1150),(x-40,1250),(x+40,1250)],hx('1B4A34'),5)
def sun(g,x,y,r,t):
  c=g.c; c.save(); c.translate(x,y); c.rotate(t*.4)
  for i in range(12): c.rotate(pi/6); g.po([(r+20,-14),(r+90,0),(r+20,14)],YE,4)
  c.restore(); g.el(x,y,r,r,hx('FFC83D'),8)
  for q in(-1,1): g.el(x+q*r*.35,y-r*.1,10,10,BK,0)
  c.new_path(); c.arc(x,y+r*.1,r*.35,.2,pi-.2); c.set_source_rgba(*BK); c.set_line_width(7); c.stroke()
def wclock(g,x,y,s,t,ring):
  c=g.c; c.save(); c.translate(x+(8*math.sin(t*60) if ring else 0),y); c.scale(s,s)
  for q in(-1,1): g.el(q*80,-110,40,30,RED,7)
  g.el(0,0,130,130,WH,9); g.ln([(0,0),(0,-90)],BK,10,False); g.ln([(0,0),(70,30)],BK,10,False)
  for q in(-1,1): g.ln([(q*60,110),(q*90,160)],BK,12,False)
  c.restore()
def s_sun(g,t):
  c=g.c
  up=E(t,2.9,6.5); sky=L(0,1,up)
  g.rc(0,0,W,H,tuple(L(a,b,sky) for a,b in zip(hx('1B2350'),hx('F7A96B'))))
  sy=L(1150,560,up); sun(g,620,sy,120,t)
  hills(g,t)
  if t<7.8:
    # monkey on the peak with a flag saying FIRST
    mk=E(t,5.5,6.2); hop=abs(math.sin(t*8))*25*mk
    monkey(g,200,620-hop,.42,t,(-120,-40),(130,-160-30*mk),'g' if t>5.5 else 'n',False,(0,-.5),True)
    g.ln([(200+130*.42,620-160*.42-hop),(200+130*.42,360-hop)],hx('7A5A1E'),8,False)
    g.po([(255,360-hop),(255+190,390-hop+10*math.sin(t*9)),(255,440-hop)],RED,6)
    g.tx('PEHLA!',255+80,415-hop,40,WH)
    def ny(): g.rr(-330,-110,660,220,26,YE,10); g.tx('PEHLA SURAJ 2027',0,-5,84,BK,maxw=600); g.tx('DONG, ARUNACHAL',0,80,66,RED,maxw=600)
    pop(g,t,4.57,540,1130,ny,-.02)
  else:
    # rest of India still asleep, alarm clock rings
    g.rr(560,1020,460,190,30,hx('3E7CC9'),8)
    doghead(g,640,1010,.38,t,False,0,0,.1)
    for k in range(3):
      ph=(t*.7+k*.33)%1; g.tx('Z',760+k*40+ph*60,960-ph*200,50+k*14,WH,ow=8)
    g.rr(590,1200,400,70,16,WH,6); g.tx('BAAKI INDIA',790,1250,46,BK)
    ring=t>8.3
    wclock(g,280,1000,.9,t,ring)
    monkey(g,200,620+5*math.sin(t*5),.4,t,(-140,-140),(140,-140),'g',False,(0,0),True)
    if t>9.57:
      def tm(): g.rr(-240,-130,480,260,28,YE,10); g.tx('5:53 AM',0,40,140,BK); g.tx('LAGBHAG',0,105,44,RED)
      pop(g,t,9.57,690,520,tm,.03)
    if t>11.8:
      def an(): g.rr(-200,-50,400,100,20,WH,8); g.tx('ANJAW ZILA',0,22,56,BK)
      pop(g,t,11.8,690,760,an,-.03)
def mtrain(g,x,y,col,t,full=0):
  c=g.c
  for k in range(3):
    bx=x+k*330; g.rr(bx,y,320,170,30,col,8); g.rc(bx,y+125,320,14,WH)
    for w in range(3):
      wx=bx+24+w*100; g.rr(wx,y+24,76,74,10,hx('BFE6F5'),5)
      if full:
        for h in range(2):
          b=abs(math.sin(t*9+k+w*1.7+h))*8
          g.el(wx+20+h*36,y+70-b,18,18,(OR,DOG,BR,TAN)[(k+w+h)%4],4)
  if full and x<600:
    # cat squeezed half out of a window
    c.save(); c.translate(x+330+162,y-20+6*math.sin(t*12)); c.scale(.32,.32); cathead(g,0,0,'s',t,0,-.5); c.restore()
def s_metro(g,t):
  c=g.c; g.rc(0,0,W,H,hx('101A3E'))
  for i in range(30):
    r=random.Random(i); g.el(r.random()*W,320+r.random()*400,3,3,(1,1,1,.4+.5*abs(math.sin(t*2+i))),0)
  for x,h in((0,280),(170,420),(350,240),(520,460),(720,330),(900,400)):
    g.rc(x,980-h,170,h+400,hx('22305E'))
    for wy in range(1000-h,970,70):
      for wx in(x+30,x+100): g.rc(wx,wy,34,36,(1,.85,.4,.7) if (wx+wy)%3 else (1,1,1,.12))
  g.rc(0,1000,W,30,hx('8A8F99')); g.rc(0,1200,W,220,hx('2A2A2A'))
  for q in(120,540,960): g.rr(q-30,1200,60,220,8,hx('8A8F99'),6)
  if t<18.3:
    x=L(1150,-60,E(t,13.4,16.6)); mtrain(g,x,1030,hx('1AA6A6'),t,1)
    def km(): g.rr(-300,-100,600,200,26,YE,10); g.tx('KOCHI METRO',0,-5,96,BK,maxw=560); g.tx('31 DEC KI RAAT',0,75,60,RED,maxw=560)
    pop(g,t,14.42,540,470,km,-.02)
    if t>16.9:
      def rc(): g.rr(-220,-60,440,120,22,hx('19A65A'),10); g.tx('NAYA RECORD!',0,28,78,WH)
      pop(g,t,16.9,540,740,rc,.04)
  else:
    mtrain(g,-60+4*math.sin(t*20),1030,hx('1AA6A6'),t,1)
    def nb(): g.rr(-380,-150,760,300,30,YE,12); g.tx('1,50,988',0,40,190,BK); g.tx('METRO YATRI, EK DIN MEIN',0,120,46,RED,maxw=700)
    pop(g,t,18.3,540,560,nb,-.02)
    if t>20.71:
      # medal drops onto the train roof
      my=L(300,930,out(t,20.71,21.2))
      g.ln([(760,my-120),(800,my-40)],RED,16,False); g.ln([(840,my-120),(800,my-40)],hx('3E7CC9'),16,False)
      g.el(800,my,60,60,YE,8); g.tx('#1',800,my+22,60,BK)
      def ab(): g.rr(-250,-50,500,100,20,WH,8); g.tx('AB TAK KA SABSE ZYADA',0,22,50,BK,maxw=470)
      pop(g,t,20.71,400,840,ab,-.03)
def loco(g,x,y,col,t,n=4):
  c=g.c
  for k in range(n):
    bx=x+k*300; g.rr(bx,y,290,150,20,col if k else hx('1F4E9A'),8); g.rc(bx,y+95,290,14,YE)
    for w in range(3): g.rr(bx+24+w*90,y+24,66,52,8,hx('BFE6F5'),5)
    for q in(50,240): 
      c.save(); c.translate(bx+q,y+160); c.rotate(t*20); g.el(0,0,26,26,hx('2A2A2A'),6); g.ln([(-20,0),(20,0)],WH,5,False); c.restore()
  # cat driver with goggles in the first coach
  c.save(); c.translate(x+100,y+60); c.scale(.22,.22); cathead(g,0,0,'c',t,-.6,0); c.restore()
  g.rr(x+60,y+35,90,26,12,hx('2A2A2A'),4)
def s_rail(g,t):
  c=g.c; g.rc(0,0,W,H,hx('8FD6F2')); g.rc(0,1050,W,400,hx('7CC36A'))
  for i in range(14):
    x=(i*160-t*900)%1300-100; g.rc(x,1215,20,30,hx('7A5A1E'))
  g.rc(0,1205,W,10,hx('555555')); g.rc(0,1245,W,10,hx('555555'))
  if t<27.4:
    x=L(1200,-1400,E(t,23.6,27.2))
    for k in range(8):
      yy=930+k*30; g.ln([(x+1250+k*20,yy),(x+1250+180+k*40,yy)],(1,1,1,.8),6,False)
    loco(g,x,1040,hx('E0232E'),t,4)
    def sr(): g.rr(-330,-100,660,200,26,YE,10); g.tx('DAKSHIN RAILWAY',0,-5,90,BK,maxw=600); g.tx('AAJ SE NAYA TIMETABLE',0,75,52,RED,maxw=600)
    pop(g,t,23.82,540,440,sr,-.02)
    if t>25.2:
      def n74(): g.rr(-230,-120,460,240,26,hx('19A65A'),10); g.tx('74',0,40,150,WH); g.tx('TRAINEIN TEZ',0,100,46,WH)
      pop(g,t,25.2,540,760,n74,.04)
  else:
    # platform: monkey with welcome sign is not ready, train is already in
    g.rc(0,1100,W,100,hx('B8B0A0')); g.rc(0,1090,W,14,YE)
    g.rr(200,340,680,110,20,hx('19A65A'),8); g.tx('TIRUPATI',540,420,80,WH)
    tx=L(1100,120,out(t,27.4,28.6)); loco(g,tx,930,hx('E0232E'),t if t<28.6 else 0,3)
    shock=t>28.6
    monkey(g,860,1020+(0 if not shock else -20*abs(math.sin(t*10))),.38,t,(-120,60),(120,60),'o' if shock else 'n',False,(-.6,0),False)
    # cup of tea flies
    if shock:
      k=E(t,28.6,29.4); g.rr(900+120*k,1000-200*k,50,60,8,WH,5)
    wclock(g,200,680,.55,t,False)
    def mn(): g.rr(-260,-130,520,260,28,YE,10); g.tx('95 MIN',0,40,150,BK); g.tx('JALDI PAHUNCHEGI',0,105,44,RED)
    pop(g,t,29.56,560,660,mn,-.03)
    def rt(): g.rr(-320,-45,640,90,18,WH,8); g.tx('RAMESWARAM - TIRUPATI EXP',0,20,46,BK,maxw=610)
    pop(g,t,27.6,540,520,rt,0,29.56)
SC=[(0,2.72,lambda g,t:desk(g,t,0,['NAYE SAAL KI','3 BADI KHABREIN'])),(2.72,13.28,s_sun),(13.28,22.75,s_metro),(22.75,31.85,s_rail),(31.85,99,lambda g,t:desk(g,t,31.85,['HAPPY NEW YEAR','KAL PHIR MILTE HAIN']))]
CAP=[(0,1.45,'AAJ KI 3 BADI KHABREIN'),(1.45,2.72,'30 SECOND MEIN'),(2.72,4.57,'NAYE SAAL KA PEHLA SURAJ'),(4.57,6.0,'SABSE PEHLE ARUNACHAL'),(6.0,7.80,'DONG GHAATI MEIN'),
(7.80,9.57,'ANJAW ZILE MEIN SUBAH'),(9.57,11.8,'LAGBHAG 5:53 BAJE'),(11.8,13.28,'PEHLI KIRNEIN DIKHIN'),
(13.28,14.42,'NUMBER DO'),(14.42,15.76,'KOCHI METRO NE'),(15.76,16.9,'31 DECEMBER KO'),(16.9,18.30,'NAYA RECORD BANAYA'),(18.30,20.71,'1,50,988 YATRI'),(20.71,22.75,'AB TAK KA SABSE ZYADA'),
(22.75,23.82,'NUMBER EK'),(23.82,25.2,'AAJ SE DAKSHIN RAILWAY'),(25.2,27.40,'74 TRAINEIN TEZ'),(27.40,29.56,'RAMESWARAM-TIRUPATI EXP'),(29.56,31.85,'95 MINUTE JALDI'),
(31.85,33.13,'AISI HI KHABRON KE LIYE'),(33.13,99,'FOLLOW KAR LO')]
SRC=[(2.72,13.28,'Source: ANI via Daily Prabhat'),(13.28,22.75,'Source: Metrovaartha, NewsBytes'),(22.75,31.85,'Source: Southern Railway via DT Next, Railway Supply')]
NUM=[(2.72,13.28,3),(13.28,22.75,2),(22.75,31.85,1)]
TICKER='KOCHI WATER METRO: 31 DEC KO 14,799 YATRI   •   KOCHI METRO KI EK DIN KI KAMAI RS 50.86 LAKH, NAYA RECORD   •   DAKSHIN RAILWAY: 70 TRAINON KE NAYE NUMBER   •   4 JODI TRAINEIN AB SUPERFAST   •   '

"""Randomly Relevant News engine (1080x1920, 30 fps). See news/README.md.
  python3 engine.py episodes/<date>.py stills 0.5 4.6 9 ...  -> stills.jpg (contact sheet, 5 per row)
  python3 engine.py episodes/<date>.py render out.mp4         -> full reel with voice, music and SFX"""
import sys,os,wave,subprocess,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
sys.modules.setdefault('engine',sys.modules[__name__])
from draw import *
import numpy as np
EP=None
def pop(g,t,a,x,y,fn,r=0,end=99):
  if a<t<end:
    k=back(t,a,a+.28); g.c.save(); g.c.translate(x,y); g.c.rotate(r); g.c.scale(max(k,.01),max(k,.01)); fn(); g.c.restore()
def desk(g,t,t0,title):
  c=g.c; g.rc(0,0,W,H,hx('16264F')); c.save(); c.translate(540,760); c.rotate(t*.05)
  for i in range(16): c.rotate(pi/8); g.po([(0,0),(1700,-120),(1700,120)],(1,1,1,.05),0)
  c.restore(); k=back(t,t0,t0+.35) if t0 else 1; c.save(); c.translate(0,(1-k)*500)
  cat(g,190,1090,'sit',2+t*.3 if t<3 else 2,0,.85,.85); doghead(g,900,890,.95,t,False,-.7+.0*t,0,.05*math.sin(t*5))
  tk=abs(math.sin(t*13))
  monkey(g,540,810+5*math.sin(t*6),1.25,t,(-150,190),(150,190),'o' if tk>.45 else 'n',False,(0,.1),False)
  g.po([(505,945),(575,945),(560,995),(520,995)],RED,7); g.po([(520,995),(560,995),(580,1090),(500,1090)],RED,7)
  g.rr(-30,1050,1140,420,30,hx('E9EEF7'),10); g.rc(0,1080,W,26,RED)
  # papers
  g.po([(440,1035),(640,1035),(665,1058),(415,1058)],WH,6); c.restore()
  for i,l in enumerate(title): g.tx(l,540,410+i*150,130 if i else 110,YE if i else WH,ow=26,maxw=960)
def hud(g,t):
  c=g.c
  g.rr(50,130,470,92,16,RED,0); g.tx('RANDOMLY RELEVANT',285,196,56,WH,maxw=420); g.rr(535,130,170,92,16,WH,0); g.tx(getattr(EP,'LABEL','NEWS'),620,196,56,BK,maxw=146)
  for a,b,s in EP.SRC:
    if a<=t<b: c.select_font_face('Poppins',0,1); c.set_font_size(30); w=c.text_extents(s)[4]; g.rr(50,236,w+36,50,12,(0,0,0,.62),0); g.tx(s,68,271,30,WH,'l','Poppins',True)
  nn=[q for q in EP.NUM if q[0]<=t<q[1]]
  if nn: 
    n=nn[0]; k=back(t,n[0],n[0]+.3); c.save(); c.translate(960,190); c.scale(max(k,.01),max(k,.01)); g.el(0,0,76,76,YE,9); g.tx(f'#{n[2]}',0,30,82,BK); c.restore()
  elif EP.DATE: g.rr(745,130,285,92,16,YE,0); g.tx(EP.DATE,887,193,50,BK)
  a,b,s=[q for q in EP.CAP if q[0]<=t<q[1]][0]; k=out(t,a,a+.16) if a else 1
  g.rc(0,1370,W,170,WH); g.rc(0,1370,18,170,RED); c.save(); c.rectangle(0,1370,W,170); c.clip(); g.tx(s,540,1494+(1-k)*60,112,RED if s[:6]=='NUMBER' else BK,maxw=960); c.restore()
  g.rc(0,1540,W,380,hx('0F1B3B')); g.rc(0,1540,W,66,hx('16264F')); x=40-t*120
  for _ in range(3): x+=g.tx(EP.TICKER,x,1588,40,WH,'l','Poppins',True)
def frame(t):
  s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); g=G(c); [q for q in EP.SC if q[0]<=t<q[1]][0][2](g,t); hud(g,t); s.flush(); return s
# ---- sound ----
R=48000
nt=lambda k:440*2**((k-69)/12)
def tm(d): return np.arange(int(d*R))/R
def pl(f,d=.35): t=tm(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*12)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*20))*np.exp(-t*11)*np.minimum(1,t/.004)
def gl(a,b,d): t=tm(d); f=a*(b/a)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/R)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)
def th(f=95): t=tm(.3); return np.sin(2*np.pi*(f*t+f*.08*(1-np.exp(-t*25))))*np.exp(-t*14)
def sound(out):
  T=EP.T; N=int(T*R); v,m,x=np.zeros(N),np.zeros(N),np.zeros(N)
  def add(b,t,s,g=1): i=int(t*R); n=min(len(s),N-i); b[i:i+n]+=s[:n]*g
  for f,t in EP.VOICE:
    a=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',os.path.join(EP.DIR,f),'-f','s16le','-ac','1','-ar',str(R),'-'],capture_output=True,check=True).stdout,np.int16)/32768
    if t+len(a)/R>T: sys.exit(f'{f} runs past the end of the reel')
    add(v,t,a*.85/np.abs(a).max())
  ch=[(45,[57,60,64]),(45,[57,60,64]),(50,[57,62,65]),(52,[56,59,64])]
  mel=[69,None,72,None,71,69,None,64,69,None,72,None,76,75,74,None,74,None,77,None,76,74,None,69,71,None,68,None,64,68,71,None]
  i=0
  while i*.25<T-.5:
    t=i*.25; b,c=ch[(i//8)%4]
    if i%4==0: add(m,t,pl(nt(b),.5),.9)
    if i%4==2: [add(m,t,pl(nt(n)),.3) for n in c]
    if mel[i%32]: add(m,t,pl(nt(mel[i%32])),.32)
    i+=1
  add(m,T-.5,pl(nt(45),.5),.9)
  for k,n in enumerate((76,76,81)): add(x,.02+k*.11,pl(nt(n),.5),.35)
  for z in [q[0] for q in EP.SC[1:]]: add(x,z,pl(nt(76),.4),.4); add(x,z+.09,pl(nt(81),.5),.4)
  for q in EP.SFX:
    t,k=q[0],q[1]; a=q[2:]
    if k=='ding': add(x,t,pl(nt(a[0] if a else 79),.5),.45)
    elif k=='thud': add(x,t,th(a[0] if a else 90),.9)
    elif k=='slide': add(x,t,gl(*a),.2)
    elif k=='win': [add(x,t+j*.08,pl(nt(n),.7),.45) for j,n in enumerate((69,73,76,81))]
    else: sys.exit('unknown SFX '+k)
  e=np.convolve(np.abs(v[::480]),np.ones(25)/25,'same'); e=np.interp(np.arange(N),np.arange(len(e))*480,e)
  o=np.tanh((v+m*.17*(1-.45*np.clip(e*12,0,1))+x*.42)*1.05)*.95; o[-4800:]*=np.linspace(1,0,4800)
  w=wave.open(out,'w'); w.setparams((1,2,R,0,'NONE','')); w.writeframes((o*32000).astype(np.int16).tobytes()); w.close()
def load(p):
  global EP
  sp=importlib.util.spec_from_file_location('episode',p); EP=importlib.util.module_from_spec(sp); EP.DIR=os.path.dirname(os.path.abspath(p)); sp.loader.exec_module(EP)
def part(a,b,o):
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
  for i in range(a,b): p.stdin.write(bytes(frame(i/F).get_data()))
  p.stdin.close(); return p.wait()
if __name__=='__main__':
  ep,cmd=sys.argv[1:3]; load(ep)
  if cmd=='stills':
    import cv2
    q=[cv2.resize(np.frombuffer(frame(float(x)).get_data(),np.uint8).reshape(H,W,4)[:,:,:3],(396,704),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]
    while len(q)%5: q.append(q[0]*0)
    cv2.imwrite('stills.jpg',np.vstack([np.hstack(q[i:i+5]) for i in range(0,len(q),5)]))
  elif cmd=='part': sys.exit(part(int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]))
  else:
    o=sys.argv[3]; n=int(EP.T*F); h=n//2; tmp=o+'.work'; os.makedirs(tmp,exist_ok=True)
    ps=[subprocess.Popen([sys.executable,os.path.abspath(__file__),ep,'part',str(a),str(b),f'{tmp}/{k}.mp4']) for k,(a,b) in enumerate(((0,h),(h,n)))]
    sound(tmp+'/mix.wav')
    if any([p.wait() for p in ps]): sys.exit('render failed')
    open(tmp+'/l.txt','w').write('file 0.mp4\nfile 1.mp4\n')
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-i',tmp+'/l.txt','-i',tmp+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5,aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True)
    import shutil; shutil.rmtree(tmp); print('ok',o)

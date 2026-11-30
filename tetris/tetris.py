# TETRIS for Casio fx-CG100 (MicroPython 1.9.4, casioplot): guideline rules with SRS, hold, 5 next and real-time timing.
# LEFT/RIGHT = move, DOWN = soft drop, EXE = hard drop/start, UP = rotate right, OK = rotate left, DEL = hold, 0 = pause, AC = quit.
from casioplot import *
from random import randint
DAS=170;ARR=50;LD=500;LR=15;LC=150;GH=1;FT=30;CT=3
# DAS = ms a left/right key is held before it repeats, ARR = ms between repeats, LD = lock delay in ms,
# LR = moves that reset the lock delay, LC = line clear flash in ms, GH = 1 shows the ghost piece,
# FT/CT = estimated ms per loop and per cell drawn, only used if the calculator has no clock (see description.md)
KCW=14;KCC=24;KHO=64;KPA=91   # keys: rotate right (UP), rotate left (OK), hold (DEL), pause (0)
try:
  from time import ticks_ms as now
except Exception:now=None
W=384;H=192;CS=9;BW=10;BH=22;OX=147;OY=6   # 22 rows: the top 2 are hidden, pieces spawn there
BK=(0,0,0);WH=(255,255,255);BG=(16,16,28);GL=(32,32,50);PN=(28,28,44);TX=(170,170,200);AC=(255,210,40);GY=(110,110,120)
PC=((0,200,230),(240,210,0),(160,60,200),(60,190,60),(220,50,50),(40,90,220),(240,140,20))
SH=(((0,1),(1,1),(2,1),(3,1)),((1,0),(2,0),(1,1),(2,1)),((1,0),(0,1),(1,1),(2,1)),((1,0),(2,0),(0,1),(1,1)),
((0,0),(1,0),(1,1),(2,1)),((0,0),(0,1),(1,1),(2,1)),((2,0),(0,1),(1,1),(2,1)))   # I O T S Z J L
GV=(1000,793,618,473,355,262,190,135,94,64,43,28,18,11,7,4,3,1,1,1)   # ms per row at levels 1-20 (guideline curve)
SD=(50,40,31,24,18,13,10,7,5,3,2,1,1,1,1,1,1,1,1,1)   # soft drop: 20x faster
# SRS wall kicks for clockwise turns from rotation 0,1,2,3 (y down). Anticlockwise uses the reverse turn, negated.
JK=(((0,0),(-1,0),(-1,-1),(0,2),(-1,2)),((0,0),(1,0),(1,1),(0,-2),(1,-2)),((0,0),(1,0),(1,-1),(0,2),(1,2)),
((0,0),(-1,0),(-1,1),(0,-2),(-1,-2)))
IK=(((0,0),(-2,0),(1,0),(-2,1),(1,-2)),((0,0),(-1,0),(2,0),(-1,-2),(2,1)),((0,0),(2,0),(-1,0),(2,-1),(-1,2)),
((0,0),(1,0),(-2,0),(1,2),(-2,-1)))
LS=(0,100,300,500,800);TS=(100,800,1200,1600);MS=(100,200,400);PCB=(0,800,1200,1800,2000)   # score x level
NM=("","SINGLE","DOUBLE","TRIPLE","TETRIS")
class Z:pass
z=Z();z.hi=0;z.vt=0;z.lk=0
def rc(x,y,w,h,c):
  for j in range(y,y+h):
    for i in range(x,x+w):set_pixel(i,j,c)
def tick():   # ms from the clock, or an estimate when there is none
  return now() if now else z.vt
def wait(n):
  if now:
    t=now()
    while now()-t<n:pass
def wkey(c):   # wait for key c to be pressed and let go
  while getkey()==c:pass
  while getkey()!=c:pass
  while getkey()==c:pass
def lt(c):return (min(c[0]+80,255),min(c[1]+80,255),min(c[2]+80,255))
def dk(c):return ((c[0]*5)>>3,(c[1]*5)>>3,(c[2]*5)>>3)
RT=[];PB=[]   # RT[p][r] = the 4 cells of piece p in rotation r, PB[p] = its spawn box (x,w,y,h)
for p in range(7):
  s=SH[p];L=[s];n=3 if p>1 else 4
  for r in range(3):
    if p!=1:s=tuple((n-1-y,x) for x,y in s)
    L.append(s)
  RT.append(L);a=9;b=0;c=9;d=0
  for x,y in SH[p]:
    a=min(a,x);c=min(c,y)
    if x>b:b=x
    if y>d:d=y
  PB.append((a,b-a+1,c,d-c+1))
def pic(c,g,n=CS):
  # n x n cell picture: g 0 = empty, 1 = block, 2 = ghost outline, 3 = white flash
  P=[]
  for y in range(n):
    r=[]
    for x in range(n):
      e=x==0 or y==0;f=x==n-1 or y==n-1
      if g==0:r.append(GL if e else BG)
      elif g==1:r.append(lt(c) if e else dk(c) if f else c)
      elif g==2:r.append(dk(c) if e or f else BG)
      else:r.append(WH)
    P.append(r)
  return P
CP=[pic(0,0)]+[pic(c,1) for c in PC]+[pic(c,2) for c in PC]+[pic(0,3),pic(GY,1)]   # 16 = grey (hold used)
SP=[pic(c,1,7) for c in PC]   # smaller blocks for the queue
def blk(X,Y,P,sp=set_pixel):
  n=len(P)
  for j in range(n):
    r=P[j];v=Y+j
    for i in range(n):sp(X+i,v,r[i])
def cell(x,y,k):
  if y>1:blk(OX+x*CS,OY+(y-2)*CS,CP[k])
  if not now:z.vt+=CT
def pbox(p,cx,cy,P):   # draw piece p centred on (cx,cy)
  n=len(P);a,w,b,h=PB[p];X=cx-((w*n)>>1);Y=cy-((h*n)>>1)
  for x,y in SH[p]:blk(X+(x-a)*n,Y+(y-b)*n,P)
def fits(p,r,x,y):
  for a,b in RT[p][r]:
    X=x+a;Y=y+b
    if X<0 or X>=BW or Y>=BH:return 0
    if Y>=0 and z.b[Y*BW+X]:return 0
  return 1
def occ(x,y):return x<0 or x>=BW or y>=BH or (y>=0 and z.b[y*BW+x])
def gnd():return not fits(z.p,z.r,z.x,z.y+1)
def dropy():
  y=z.y
  while fits(z.p,z.r,z.x,y+1):y+=1
  return y
def ovl():
  # redraw only the cells of the falling piece and its ghost that changed
  n={}
  if GH:
    g=dropy()
    for a,b in RT[z.p][z.r]:n[(z.x+a,g+b)]=8+z.p
  for a,b in RT[z.p][z.r]:n[(z.x+a,z.y+b)]=1+z.p
  for q in z.o:
    if q not in n and q[1]>=0:cell(q[0],q[1],z.b[q[1]*BW+q[0]])
  for q in n:
    if z.o.get(q)!=n[q] and q[1]>=0:cell(q[0],q[1],n[q])
  z.o=n
def txt(x,y,w,s,c=WH):rc(x,y,w,16,PN);draw_string(x+2,y+1,s,c)
def stats(f=0):   # redraw only the numbers that changed (f=1 redraws all)
  v=(str(z.s),str(z.lv),str(z.ln),str(z.hi))
  for i in range(4):
    x,y,w=((14,74,110),(92,40,36),(14,108,110),(14,142,110))[i]
    if f or v[i]!=z.sc[i]:txt(x,y,w,v[i],AC if i==3 else WH)
  z.sc=v
def act(a,b):z.ac=(a,b);rc(12,162,118,24,PN);draw_string(14,163,a,AC,"small");draw_string(14,174,b,TX,"small")
def hd():   # hold box; grey while hold is used up for this piece
  rc(14,24,72,30,BG)
  if z.hp>=0:pbox(z.hp,50,39,CP[16] if z.hu else CP[1+z.hp])
def qd():   # next queue: 1 big + 4 smaller
  rc(262,24,108,126,BG);pbox(z.q[0],316,39,CP[1+z.q[0]])
  for i in range(1,5):pbox(z.q[i],316,42+24*i,SP[z.q[i]])
def nbag():
  # 7-bag: each piece once per bag, in random order
  b=[0,1,2,3,4,5,6]
  while b:
    i=randint(0,len(b)-1);z.q.append(b[i]);b=b[:i]+b[i+1:]
def spawn(p):
  z.p=p;z.r=0;z.x=3;z.y=0;z.ga=0;z.lt=0;z.mr=0;z.lr=0;z.kk=0
  if fits(p,0,3,1):z.y=1   # guideline: drop one row straight away
  z.ly=z.y;return fits(p,0,3,z.y)
def nxt():
  while len(z.q)<6:nbag()
  p=z.q[0];z.q=z.q[1:];qd();return spawn(p)
def rs():   # a move or turn on the ground resets the lock delay, LR times per row
  if z.lt>0 and z.mr<LR:z.lt=0;z.mr+=1
def sh(d):   # shift left/right
  if fits(z.p,z.r,z.x+d,z.y):z.x+=d;z.lr=0;rs();return 1
  return 0
def rot(d):   # SRS turn: d=1 clockwise, 3 anticlockwise
  if z.p==1:return 0
  r=(z.r+d)&3;T=IK if z.p==0 else JK;K=T[z.r] if d==1 else T[r];s=1 if d==1 else -1
  for i in range(5):
    x=z.x+K[i][0]*s;y=z.y+K[i][1]*s
    if fits(z.p,r,x,y):z.x=x;z.y=y;z.r=r;z.lr=1;z.kk=i;rs();return 1
  return 0
def hold():
  if z.hu:return 0
  q=z.hp;z.hp=z.p;z.hu=1
  for c in z.o:cell(c[0],c[1],z.b[c[1]*BW+c[0]]) if c[1]>=0 else 0
  z.o={};hd()
  return nxt() if q<0 else spawn(q)
def tsp():   # T-spin check (3 corners): 0 none, 1 mini, 2 full
  if z.p!=2 or not z.lr:return 0
  c=[1 if occ(z.x+a,z.y+b) else 0 for a,b in ((0,0),(2,0),(2,2),(0,2))]
  if c[0]+c[1]+c[2]+c[3]<3:return 0
  return 2 if (c[z.r] and c[(z.r+1)&3]) or z.kk==4 else 1
def lock():   # lock the piece, clear lines and score; 0 = game over
  t=tsp();hi=1
  for a,b in RT[z.p][z.r]:
    Y=z.y+b
    if Y>1:hi=0
    if Y>=0:z.b[Y*BW+z.x+a]=1+z.p
  for q in z.o:
    if q[1]>=0 and not z.b[q[1]*BW+q[0]]:cell(q[0],q[1],0)   # remove ghost cells
  z.o={};fl=[]
  for y in range(BH):
    f=1
    for x in range(BW):
      if not z.b[y*BW+x]:f=0;break
    if f:fl.append(y)
  n=len(fl);lv=z.lv
  if n:
    for k in (15,0):   # flash the full rows white, then clear them
      for y in fl:
        for x in range(BW):cell(x,y,k)
      show_screen();wait(LC)
    nb=[0]*(BW*n)
    for y in range(BH):
      if y in fl:
        for x in range(BW):z.b[y*BW+x]=0   # the screen shows these rows empty now
      else:nb=nb+z.b[y*BW:y*BW+BW]
    for y in range(BH):   # repaint only the cells that changed
      for x in range(BW):
        if nb[y*BW+x]!=z.b[y*BW+x]:cell(x,y,nb[y*BW+x])
    z.b=nb
  v=TS[min(n,3)] if t==2 else MS[min(n,2)] if t else LS[n]
  df=n==4 or (t and n)
  a="T-SPIN " if t==2 else "MINI T-SPIN " if t else ""
  a=a+NM[n] if n or t else a;b=""
  if n:
    if df and z.b2b:v=(v*3)>>1;b="B2B "
    z.b2b=1 if df else 0;z.cb+=1
    if z.cb>0:v+=50*z.cb;b=b+"COMBO "+str(z.cb)
    pc=1
    for q in z.b:
      if q:pc=0;break
    if pc:v+=PCB[n];a="ALL CLEAR"
  else:z.cb=-1
  if a or b:act(a.strip(),b)
  z.s+=v*lv;z.ln+=n
  while z.ln>=z.lv*10:z.lv+=1
  if z.s>z.hi:z.hi=z.s
  stats()
  if z.hu:z.hu=0;hd()
  return 0 if hi else nxt()
def frame():
  clear_screen()
  for a,b,w,h in ((0,0,W,6),(0,186,W,6),(0,6,8,180),(134,6,10,180),(240,6,16,180),(376,6,8,180)):rc(a,b,w,h,BK)
  rc(OX-3,OY-3,BW*CS+6,186,(90,90,120));rc(OX-1,OY-1,BW*CS+2,182,BK);rc(8,6,126,180,PN);rc(256,6,120,180,PN)
  draw_string(14,10,"HOLD",TX,"small");draw_string(94,26,"LEVEL",TX,"small");rc(12,22,76,34,BK)
  for i,s in ((0,"SCORE"),(1,"LINES"),(2,"BEST")):draw_string(14,62+i*34,s,TX,"small")
  draw_string(264,10,"NEXT",TX,"small");rc(260,22,112,130,BK)
  for a,b,w,h in ((0,0,100,1),(0,23,100,1),(0,0,1,24),(99,0,1,24),(100,2,2,24),(2,24,100,2)):rc(264+a,156+b,w,h,BK)
  rc(265,157,98,22,WH);draw_string(269,159,"tobias-jermain",BK,"small");draw_string(269,169,"/ CG100-Tools",(0,102,204),"small")
def full():   # redraw everything (after the pause screen)
  frame()
  for y in range(2,BH):
    for x in range(BW):cell(x,y,z.b[y*BW+x])
  stats(1);hd();qd();act(z.ac[0],z.ac[1]);z.o={};ovl();show_screen()
def pause():   # blank white screen until the pause key is pressed again
  clear_screen();show_screen();wkey(KPA);full();z.lk=0
def msg(L):
  rc(OX+2,50,BW*CS-4,14+12*len(L),BK);rc(OX+4,52,BW*CS-8,10+12*len(L),PN)
  for i,s in enumerate(L):draw_string(OX+8,57+12*i,s,AC if i==0 else WH,"small")
  show_screen()
def newg():
  z.b=[0]*(BW*BH);z.o={};z.q=[];z.s=0;z.lv=1;z.ln=0;z.hp=-1;z.hu=0;z.b2b=0;z.cb=-1;z.dh=0;z.sc=("",)*4
  for y in range(2,BH):
    for x in range(BW):cell(x,y,0)
  stats(1);hd();act("","");return nxt()
def play():
  z.t=tick()
  while 1:
    if not now:z.vt+=FT
    t=tick();dt=t-z.t;z.t=t
    if dt<0:dt=0
    if dt>250:dt=250   # a long stall never drops a piece several rows at once
    k=getkey();nw=k!=z.lk;z.lk=k;mv=0
    if k==23 or k==25:   # move: once, then DAS wait, then ARR repeats (time-based, so it never speeds up)
      d=k-24
      if nw:mv=sh(d);z.dh=-DAS
      else:
        z.dh+=dt
        while z.dh>=0:
          if not sh(d):z.dh=0;break
          mv=1;z.dh-=ARR
          if ARR<=0:z.dh=0
    elif nw and k==KCW:mv=rot(1)
    elif nw and k==KCC:mv=rot(3)
    elif nw and k==KHO:
      if not z.hu:
        if not hold():return
        mv=1
    elif nw and k==KPA:pause();z.t=tick();continue
    elif nw and k==95:   # hard drop locks at once
      g=dropy();z.s+=2*(g-z.y);z.y=g;ovl()
      if not lock():return
      ovl();show_screen();z.t=tick();continue
    lv=min(z.lv,20)-1;sd=k==34;g=SD[lv] if sd else GV[lv]
    if sd and nw:z.ga=g   # soft drop moves straight away
    z.ga+=dt
    while z.ga>=g:
      if fits(z.p,z.r,z.x,z.y+1):z.y+=1;z.ga-=g;z.lr=0;mv=1;z.s+=1 if sd else 0
      else:z.ga=0;break
    if z.y>z.ly:z.ly=z.y;z.mr=0;z.lt=0   # a new lowest row gives the lock moves back
    if gnd():
      z.lt+=dt
      if z.lt>=LD:
        ovl()
        if not lock():return
        z.t=tick();mv=1
    else:z.lt=0
    if mv:ovl()
    show_screen()
frame();newg();msg(("TETRIS","<> MOVE","UP OK ROTATE","DOWN SOFT","EXE HARD","DEL HOLD","0 PAUSE","EXE: START"))
wkey(95);frame();newg()
while 1:
  ovl();play();ovl();show_screen()
  msg(("GAME OVER","EXE: AGAIN"));wkey(95);newg()

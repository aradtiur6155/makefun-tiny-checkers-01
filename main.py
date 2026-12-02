import os,json,urllib.request as R
U=os.environ['MAKEFUN_ENV_URL']
def P(p,d):
 q=R.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(R.urlopen(q,timeout=9))
SN=[chr(97+(i%4)*2+(i//4)%2)+str(i//4+1)for i in range(32)]
SI={s:i for i,s in enumerate(SN)}
def rc(i):return i//4,(i%4)*2+(i//4)%2
def ix(r,f):return r*4+f//2
def cp(B,m):
 a,b=m[0],m[1];r0,f0=rc(a);r1,f1=rc(b)
 return abs(B[ix((r0+r1)//2,(f0+f1)//2)]) if abs(r1-r0)==2 else 0
def gen(B,s):
 C=[];S=[]
 for i,p in enumerate(B):
  if p==0 or (p>0)!=(s>0):continue
  r,f=rc(i);k=abs(p)==2
  def jp(b,c,pa):
   r,f=rc(c);k=abs(b[c])==2;h=False
   for dr,df in [(1,1),(1,-1),(-1,1),(-1,-1)] if k else [(s,1),(s,-1)]:
    r1,f1=r+dr,f+df;r2,f2=r+2*dr,f+2*df
    if 0<=r2<8 and 0<=f2<8:
     j=ix(r1,f1);t=ix(r2,f2)
     if b[j] and (b[j]>0)!=(s>0) and not b[t]:
      h=True;n=b[:];n[c]=0;n[j]=0;cr=abs(b[c])==1 and ((s>0 and r2==7)or(s<0 and r2==0));n[t]=2*s if cr else b[c]
      if cr:C.append(pa+[t])
      else:jp(n,t,pa+[t])
   if not h and len(pa)>1:C.append(pa)
  jp(B[:],i,[i])
  if not C:
   for dr,df in [(1,1),(1,-1),(-1,1),(-1,-1)] if k else [(s,1),(s,-1)]:
    r1,f1=r+dr,f+df
    if 0<=r1<8 and 0<=f1<8:
     t=ix(r1,f1)
     if not B[t]:S.append([i,t])
 return C or S
def ap(B,m,s):
 n=B[:];p=n[m[0]];n[m[0]]=0
 for a,b in zip(m,m[1:]):
  r1,f1=rc(a);r2,f2=rc(b)
  if abs(r2-r1)==2:n[ix((r1+r2)//2,(f1+f2)//2)]=0
 r,f=rc(m[-1]);n[m[-1]]=2*s if abs(p)==1 and ((s>0 and r==7)or(s<0 and r==0)) else p
 return n
def ev(B,s):
 t=0
 for i,p in enumerate(B):
  if p:
   r,f=rc(i);c=4 if 2<=f<=5 else 0
   if p==1:t+=100+6*r+c
   elif p==2:t+=175+c
   elif p==-1:t-=100+6*(7-r)+c
   else:t-=175+c
 return (t+2)*s
T={};N=[0];CAP=24000
class X(Exception):pass
def qs(B,s,a,be,q):
 N[0]+=1
 if N[0]>CAP:raise X
 v=ev(B,s)
 if v>=be:return be
 if v>a:a=v
 if q<=0:return a
 ms=gen(B,s)
 if ms and cp(B,ms[0]):
  for m in ms:
   v=-qs(ap(B,m,s),-s,-be,-a,q-1)
   if v>a:a=v
   if a>=be:return be
 return a
def sr(B,s,d,a,be):
 N[0]+=1
 if N[0]>CAP:raise X
 if d<=0:return qs(B,s,a,be,12)
 k=bytes([x+3 for x in B])+(b'b' if s>0 else b'w');e=T.get(k);bm=None
 if e and e[0]>=d:
  v=e[1]
  if e[2]==0:return v
  if e[2]==1 and v>=be:return v
  if e[2]==2 and v<=a:return v
  bm=e[3]
 ms=gen(B,s)
 if not ms:return -10000-d
 ms.sort(key=lambda m:-cp(B,m))
 if bm and bm in ms:ms.remove(bm);ms.insert(0,bm)
 o=-10**9;ao=a;bm2=None
 for m in ms:
  v=-sr(ap(B,m,s),-s,d-1,-be,-a)
  if v>o:o=v;bm2=m
  if o>a:a=o
  if a>=be:break
 T[k]=(d,o,1 if o>=be else (2 if o<=ao else 0),bm2)
 return o
def rt(B,s,lg):
 ps=[[SI[lg[j][i:i+2]] for i in range(0,len(lg[j]),2)] for j in range(len(lg))]
 bm=lg[0];N[0]=0
 for d in (2,4,6,8,10):
  try:
   sc=[]
   for m in ps:
    sc.append((-sr(ap(B,m,s),-s,d-1,-10**9,10**9),m))
   sc.sort(key=lambda x:x[0])
   bm=''.join(SN[x] for x in sc[0][1]);ps=[x[1] for x in sc]
  except X:break
 return bm
def mn():
 while True:
  g=P('/game',{})
  if g.get('status')=='over' and not g.get('next_game'):break
  T.clear()
  while g.get('status')=='your_move':
   w=g['position'].split(' ');B=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in w[0]];s=1 if w[1]=='b' else -1
   g=P('/move',{'game':g['game'],'move':rt(B,s,g['legal_moves'])})
  if not g.get('next_game'):break
mn()

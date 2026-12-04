import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
DR=(1,1,-1,-1);DF=(-1,1,-1,1)
def g2(q,d,k):
 r=q//4;f=(q%4)*2+(r&1);a=r+k*DR[d];b=f+k*DF[d]
 return a*4+b//2 if 0<=a<8 and 0<=b<8 else -1
E=[g2(q//4,q%4,1) for q in range(128)]
Cr=(15<<28,15)
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
Q=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
M=100000
T={};H=[0]*2048;K=[None]*256;N=0;L=0;A=0
def J(q,k,o,t,p,c,u,f,l,s,h):
 a=0
 for d in range(f,l+1):
  m=E[q*4+d]
  if m<0 or not t>>m&1:continue
  n=E[m*4+d]
  if n<0 or o>>n&1:continue
  a=1;e=c|1<<m;v=o&~(1<<m);w=t&~(1<<m)
  if not k and Cr[s]>>n&1:u.append((p[0],n,e,1,p+(n,) if h else None))
  else:J(n,k,v,w,p+(n,) if h else p,e,u,f,l,s,h)
 if not a and c:u.append((p[0],q,c,0,p if h else None))
def n(a,b,c,d,s,h=0):
 if s==0:u,v,w=a,b,c|d
 else:u,v,w=c,d,a|b
 o=a|b|c|d;p=u|v;q=[]
 while p:
  y=p&-p;p^=y;q.append(y.bit_length()-1)
 r=[];e=[]
 for x in q:
  k=v>>x&1;f,l=(0,3) if k else ((0,1) if s==0 else (2,3))
  J(x,k,o&~(1<<x),w,(x,),0,r,f,l,s,h)
  for D in range(f,l+1):
   t=E[x*4+D]
   if t>=0 and not o>>t&1:e.append((x,t,0,not k and Cr[s]>>t&1==1,(x,t) if h else None))
 if r:
  z={}
  for m in r:z[m[0]|m[1]<<5|m[3]<<10|m[2]<<11]=m
  return list(z.values())
 return e
def y(a,b,c,d,e,f,g,h,i):
 if e==0:m,n,o,p=a,b,c,d
 else:m,n,o,p=c,d,a,b
 o&=~h;p&=~h
 if n>>f&1:n^=1<<f|1<<g
 elif i:m&=~(1<<f);n|=1<<g
 else:m^=1<<f|1<<g
 return (m,n,o,p) if e==0 else (o,p,m,n)
def v(a,b,c,d,s):
 m=0;p=0;w=a|b
 while w:
  x=(w&-w).bit_length()-1;w&=w-1
  if b>>x&1:m+=130;p+=Q[x]
  else:m+=100;p+=P[x]
 w=c|d
 while w:
  x=(w&-w).bit_length()-1;w&=w-1
  if d>>x&1:m-=130;p-=Q[31-x]
  else:m-=100;p-=P[31-x]
 u=(a|b|c|d).bit_count();t=int(m*(24-u)/96);z=m+p+t
 return z if s==0 else -z
def s(a,b,c,d,e,f,g,h,i,j,k):
 global N,A
 N+=1
 if L and N>=L:A=1;return 0
 if f>=40:return 0
 mv=n(a,b,c,d,e)
 if not mv:return -M+g
 if i<=0 and mv[0][2]==0:return v(a,b,c,d,e)
 ky=(a,b,c,d,e,f,g)
 en=T.get(ky);tm=None
 if en is not None:
  d1,s1,f1,m1=en
  if d1>=i:
   z=s1
   if z>M-400:z-=g
   elif z<-M+400:z+=g
   if f1==0 or f1==1 and z>=k or f1==2 and z<=j:return z
  tm=m1
 sc=[]
 for R in mv:
  fr,to,cp,cr,_=R
  if R==tm:z1=1<<30
  elif cp:z1=1<<24|cp.bit_count()*16|(cp&(b|d)).bit_count()*8|(1 if cr else 0)
  elif cr:z1=1<<23
  elif h<128 and (R==K[h*2] or R==K[h*2+1]):z1=1<<22
  else:z1=H[e*1024+fr+to*32]
  sc.append((-z1,R))
 sc.sort();mv=[R for _,R in sc]
 a0=j;bs=-M-1;bw=mv[0]
 for I,R in enumerate(mv):
  fr,to,cp,cr,_=R
  a2,b2,c2,d2=y(a,b,c,d,e,fr,to,cp,cr)
  q=0 if cp else f+1
  Z=lambda u,v:-s(a2,b2,c2,d2,e^1,q,g+1,h+1,i-1,u,v)
  if I==0:z1=Z(-k,-j)
  else:
   z1=Z(-j-1,-j)
   if j<z1<k:z1=Z(-k,-j)
  if A:return 0
  if z1>bs:bs=z1;bw=R
  if z1>j:j=z1
  if j>=k:
   if not cp and not cr:
    if h<128:
     if K[h*2]!=R:K[h*2+1]=K[h*2];K[h*2]=R
    H[e*1024+fr+to*32]+=i*i+1
   break
 if len(T)>300000:T.clear()
 fl=2 if bs<=a0 else 1 if bs>=k else 0
 z=bs;z+=g if z>M-400 else -g if z<-M+400 else 0
 T[ky]=(i,z,fl,bw)
 return bs
def C(a,b,c,d,e,f,g):
 global N,L,A
 mv=n(a,b,c,d,e,1)
 if len(mv)==1:return mv[0]
 o=[(0,R) for R in mv];N=0
 for d1 in range(1,64):
  L=0 if d1==1 else 16000;A=0;j=-M-1
  for I,(_,R) in enumerate(o):
   fr,to,cp,cr,_=R
   a2,b2,c2,d2=y(a,b,c,d,e,fr,to,cp,cr)
   q=0 if cp else f+1
   z1=-s(a2,b2,c2,d2,e^1,q,g+1,1,d1-1,-M-1,-j)
   if A:break
   o[I]=(-z1,R)
   if z1>j:j=z1
  if A:break
  o.sort(key=lambda t:t[0]);bw=o[0][1]
  if -o[0][0]>=M-400:break
 return bw
def t(p,b):
 return json.load(u.urlopen(u.Request(U+p,json.dumps(b).encode())))
def r(x):
 p=x.split();z=[0,0,0,0]
 for i,ch in enumerate(p[0]):
  k="bBwW".find(ch)
  if k>=0:z[k]|=1<<i
 return z+[p[1]!="b",int(p[2])]
while 1:
 G=t("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  a1,b1,c1,d1,e1,f1=r(G["position"])
  R=C(a1,b1,c1,d1,e1,f1,G["plies"])
  X="".join(chr(97+(z%4)*2+(z//4&1))+str(z//4+1) for z in R[4])
  if X not in G["legal_moves"]:X=G["legal_moves"][0]
  G=t("/move",{"game":G["game"],"move":X})

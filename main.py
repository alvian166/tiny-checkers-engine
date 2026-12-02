import json as j,os,random,http.client as H
F=lambda f,r:-1 if not(0<=f<8 and 0<=r<8)else 4*r+(f-r%2)//2
FR=[(2*(i%4)+(i//4&1),i//4)for i in range(32)]
E=[(F(f+1,r+1),F(f-1,r+1),F(f+1,r-1),F(f-1,r-1))for f,r in FR]
S=[chr(97+f)+str(r+1)for f,r in FR]
D={x:i for i,x in enumerate(S)}
MP=dict(zip(".bBwW",[0,1,2,-1,-2]))
W=lambda f,r:2<=f<=5 and 2<=r<=5
P=[r*6+(6 if W(f,r)else 0)+(5 if r==0 else 0)for f,r in FR]
K=[8 if W(f,r)else 3 if 1<=f<=6 and 1<=r<=6 else 0 for f,r in FR]
Pm=P[::-1];Km=K[::-1]
V=[[[-(300+Km[i]),-(100+Pm[i]),0,100+P[i],300+K[i]][q]for i in range(32)]for q in range(5)]
r=random.Random(20261202)
Z=[[r.getrandbits(64)for _ in range(32)]for _ in range(5)]
Y=r.getrandbits(64)
G=lambda p:(0,1,2,3)if abs(p)==2 else(0,1)if p>0 else(2,3)
I=10**9
J=lambda a,c:next((m for m in E[a] if m>=0 and c in E[m]),-1)
def c(b,q,p,o):
 for d in G(p):
  m=E[q][d]
  if m<0:continue
  v=b[m]
  if not v or v*p>0:continue
  l=E[m][d]
  if l<0 or b[l]!=0:continue
  b[q]=0;b[m]=0
  k=abs(p)==1 and l//4==(7 if p>0 else 0)
  b[l]=p*2 if k else p
  if k:o.append((q,l))
  else:n=len(o);c(b,l,p,o);o[n:]=[(q,)+z for z in o[n:]];o.append((q,l))if len(o)==n else 0
  b[q]=p;b[m]=v;b[l]=0
def w(b,s):
 o=[]
 [c(b,q,p,o)for q,p in enumerate(b) if p and p*s>0]
 if o:return o
 o.extend((q,t)for q,p in enumerate(b) if p and p*s>0 for d in G(p) if(t:=E[q][d])>=0 and not b[t])
 return o
T={};O=[0];B=[26000];M=[0]
def f(b):
 m=M[0];a=(27200,20800,15200,10400)[(m>=300)+(m>=700)+(m>=1100)]
 n=sum(map(bool,b))
 return a*9//5 if n<=8 else a*7//5 if n<=12 else a
L={};H={}
def q(b,p,t,y):
 if p==t:return 1<<30
 m=J(p[0],p[1])
 if m>=0 and b[m]:return(1<<20)+300+100*(abs(b[m])==2)+len(p)
 return 1<<15 if p in L.get(y,[]) else H.get(p,0)
def a(b,p,h,e):
 q0=p[0];z=b[q0];t=[]
 h^=Z[z+2][q0];e-=V[z+2][q0];b[q0]=0
 for u,v in zip(p,p[1:]):
  m=J(u,v)
  if m>=0 and b[m]:
   s=b[m];t.append((m,s));h^=Z[s+2][m];e-=V[s+2][m];b[m]=0
 l=p[-1];s=z*2 if abs(z)==1 and(l//4==(7 if z>0 else 0))else z
 b[l]=s;h^=Z[s+2][l];e+=V[s+2][l]
 return(t,z),h,e
def u(b,p,d):
 t,z=d;b[p[-1]],b[p[0]]=0,z
 for q,v in t:b[q]=v
def n(b,s,d,al,be,y,h,e):
 O[0]+=1
 if d<=0:
  if any(1 for q,p in enumerate(b) if p and p*s>0 for d in G(p) if(m:=E[q][d])>=0 and b[m] and b[m]*p<0 for l in[E[m][d]] if l>=0 and not b[l]):d=1
  else:return s*e,None
 k=h^Y*(s<0);en=T.get(k);tm=en[3]if en else None
 if en and en[0]>=d:
  v,g,mv=en[1:]
  if g==0:return v,mv
  if g==1:al=max(al,v)
  else:be=min(be,v)
  if al>=be:return v,mv
 mv=w(b,s)
 if not mv:return -100000+y,None
 mv.sort(key=lambda p:q(b,p,tm,y),reverse=1)
 bs=-I;bm=mv[0];A=al;fi=True
 for p in mv:
  do,h2,e2=a(b,p,h,e)
  v=-n(b,-s,d-1,-be if fi else -A-1,-A,y+1,h2,e2)[0]
  if not fi and A<v<be:v=-n(b,-s,d-1,-be,-A,y+1,h2,e2)[0]
  fi=False
  u(b,p,do)
  if v>bs:bs=v;bm=p
  if v>A:
   A=v
   if A>=be:
    m=J(p[0],p[1])
    if m<0 or b[m]==0:
     if p not in L.setdefault(y,[]):L[y].insert(0,p);del L[y][2:]
     H[p]=H.get(p,0)+d*d
    break
  if O[0]>=B[0]:break
 g=2 if bs<=al else 1 if bs>=be else 0
 if len(T)<900000:T[k]=(d,bs,g,bm)
 return bs,bm
def t(b):
 h=e=0
 for i,p in enumerate(b):
  if p:h^=Z[p+2][i];e+=V[p+2][i]
 return h,e
def m(b,s,lg):
 B[0]=f(b);O[0]=0;h,e=t(b);bs=lg[0];d=2
 while d<=40:
  al=-I;cb=bs;ex=False
  for p in[bs]+[z for z in lg if z is not bs]:
   do,h2,e2=a(b,p,h,e)
   v=-n(b,-s,d-1,-I,-al if al>-I else I,1,h2,e2)[0]
   u(b,p,do)
   if v>al:al=v;cb=p
   if O[0]>=B[0]:ex=True;break
  if ex:break
  bs=cb;d+=1
 return bs
h,p=(os.environ.get("MAKEFUN_ENV_URL")or os._exit(1))[7:].split(":")
def g(t,d):
 C=H.HTTPConnection(h,int(p))
 C.request("POST",t,j.dumps(d));r=C.getresponse();s=r.read()
 if r.status>=400:raise SystemExit(r.status)
 return j.loads(s)
def main():
 while True:
  z=g("/game",{})
  if z["status"]=="done":return
  while z["status"]=="your_move":
   ps=z["position"].split();b=[MP[ch]for ch in ps[0]];s=1 if ps[1]=="b" else -1
   lg=[tuple(D[z0[i:i+2]]for i in range(0,len(z0),2))for z0 in z["legal_moves"]]
   p=m(b,s,lg);M[0]+=1
   z=g("/move",{"game":z["game"],"move":"".join(S[i]for i in p)})
main()

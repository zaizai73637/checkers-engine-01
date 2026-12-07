import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
DR=(1,1,-1,-1);DF=(-1,1,-1,1)
ST=[[-1]*4 for _ in range(32)];JM=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+(r&1)
 for d in range(4):
  a,b=r+DR[d],f+DF[d]
  if 0<=a<8 and 0<=b<8:ST[s][d]=a*4+b//2
  a,b=a+DR[d],b+DF[d]
  if 0<=a<8 and 0<=b<8:JM[s][d]=a*4+b//2
def bt(b):
 while b:
  l=b&-b;yield l.bit_length()-1;b^=l
PM=[0]*32;PK=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+(r&1);c=3-abs(f-3.5)
 PM[s]=r*7+int(c*2);PK[s]=int(c*3)+3-abs(r-3.5)
def ev(a,b,c,d,sd):
 v=0;K=220 if (a|b|c|d).bit_count()<9 else 180
 for s in bt(a):v+=100+PM[s]
 for s in bt(b):v+=K+PK[s]
 for s in bt(c):v-=100+PM[31-s]
 for s in bt(d):v-=K+PK[31-s]
 return v if sd==0 else -v
def cp(a,b,c,d,sd,s,kg,pa,cm,out):
 oc=a|b|c|d;en=(c|d) if sd==0 else (a|b);ds=(0,1,2,3) if kg else (0,1) if sd==0 else (2,3);g=0
 for q in ds:
  m=ST[s][q];l=JM[s][q]
  if m<0 or l<0 or not (en>>m)&1 or (oc>>l)&1:continue
  g=1;na,nb,nc,nd=a,b,c,d
  if sd==0:
   if kg:nb&=~(1<<s);nb|=1<<l
   else:na&=~(1<<s);na|=1<<l
   if (c>>m)&1:nc&=~(1<<m)
   else:nd&=~(1<<m)
  else:
   if kg:nd&=~(1<<s);nd|=1<<l
   else:nc&=~(1<<s);nc|=1<<l
   if (a>>m)&1:na&=~(1<<m)
   else:nb&=~(1<<m)
  cr=(not kg) and (l>=28 if sd==0 else l<4)
  if cr:
   if sd==0:na&=~(1<<l);nb|=1<<l
   else:nc&=~(1<<l);nd|=1<<l
   out.append((pa+(l,),cm|(1<<m),kg,1))
  elif not cp(na,nb,nc,nd,sd,l,kg,pa+(l,),cm|(1<<m),out):out.append((pa+(l,),cm|(1<<m),kg,0))
 return g
def gn(a,b,c,d,sd,ocap=0):
 out=[];om,ok=(a,b) if sd==0 else (c,d)
 for s in bt(om|ok):cp(a,b,c,d,sd,s,(ok>>s)&1,(s,),0,out)
 if out or ocap:return out
 oc=a|b|c|d
 for s in bt(om):
  for q in ((0,1) if sd==0 else (2,3)):
   l=ST[s][q]
   if l>=0 and not (oc>>l)&1:out.append(((s,l),0,0,l>=28 if sd==0 else l<4))
 for s in bt(ok):
  for q in range(4):
   l=ST[s][q]
   if l>=0 and not (oc>>l)&1:out.append(((s,l),0,1,0))
 return out
def ap(a,b,c,d,sd,mv):
 pa,cm,kg,cr=mv;s=pa[0];e=pa[-1]
 if sd==0:
  if kg:b&=~(1<<s);b|=1<<e
  elif cr:a&=~(1<<s);b|=1<<e
  else:a&=~(1<<s);a|=1<<e
  c&=~cm;d&=~cm
 else:
  if kg:d&=~(1<<s);d|=1<<e
  elif cr:c&=~(1<<s);d|=1<<e
  else:c&=~(1<<s);c|=1<<e
  a&=~cm;b&=~cm
 return a,b,c,d
TT={};N=[0];BUD=60000
class Ab(Exception):pass
def qs(a,b,c,d,sd,x,y,pl):
 N[0]+=1
 if N[0]>BUD:raise Ab
 v=ev(a,b,c,d,sd)
 if v>=y:return y
 if v>x:x=v
 if pl>12:return x
 for mv in gn(a,b,c,d,sd,1):
  w=-qs(*ap(a,b,c,d,sd,mv),1-sd,-y,-x,pl+1)
  if w>=y:return y
  if w>x:x=w
 return x
def sr(a,b,c,d,sd,dep,x,y,pl):
 N[0]+=1
 if N[0]>BUD:raise Ab
 if dep<=0:return qs(a,b,c,d,sd,x,y,0)
 k=(a,b,c,d,sd,dep);t=TT.get(k)
 if t and (t[1]==0 or (t[1]==1 and t[0]>=y) or (t[1]==2 and t[0]<=x)):return t[0]
 ml=gn(a,b,c,d,sd)
 if not ml:return -99999+pl
 ml.sort(key=lambda mv:(-mv[1].bit_count(),-mv[3]))
 if t and t[2] in ml:ml.remove(t[2]);ml.insert(0,t[2])
 bs=-10**9;bm=ml[0];al=x
 for mv in ml:
  v=-sr(*ap(a,b,c,d,sd,mv),1-sd,dep-1,-y,-al,pl+1)
  if v>bs:bs=v;bm=mv
  if bs>al:al=bs
  if al>=y:break
 TT[k]=(bs,2 if bs<=x else 1 if bs>=y else 0,bm)
 return bs
def ch(a,b,c,d,sd):
 ml=gn(a,b,c,d,sd)
 if len(ml)==1:return ml[0]
 bm=ml[0];N[0]=0
 for dep in range(1,11):
  try:
   al=-10**9;bv=-10**9;lb=bm
   ml.sort(key=lambda mv:(-mv[1].bit_count(),-mv[3]))
   if bm in ml:ml.remove(bm);ml.insert(0,bm)
   for mv in ml:
    v=-sr(*ap(a,b,c,d,sd,mv),1-sd,dep-1,-10**9,-al,1)
    if v>bv:bv=v;lb=mv
    if v>al:al=v
   bm=lb
  except Ab:break
 return bm
def post(p,body):
 r=u.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except Exception as e:exit(f"{p}: {e}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  f=g["position"].split();B=[0]*4
  for i,h in enumerate(f[0]):
   j="bBwW".find(h)
   if j>=0:B[j]|=1<<i
  mv=ch(*B,0 if f[1]=='b' else 1);tx="".join(chr(97+(s%4)*2+((s//4)&1))+str(s//4+1) for s in mv[0])
  if tx not in g["legal_moves"]:tx=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":tx})

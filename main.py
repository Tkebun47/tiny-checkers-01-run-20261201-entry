import json,os,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL")or os._exit(1)
S=[];J=[];M1=[]
for q in range(32):
 r,f=q>>2,(q&3)*2+(q>>2&1);S+=[[]];J+=[[]]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;S[q]+=[a*4+b//2 if 0<=a<8 and 0<=b<8 else -1]
  a+=dr;b+=df;J[q]+=[a*4+b//2 if 0<=a<8 and 0<=b<8 else -1]
 M1+=[(0,0,2,4,7,11,16,0)[r]+3*(1<r<6 and 1<f<6)-(f in(0,7))+(r==0 and(8*(f in(2,6))+4*(f==4)))]
z=9;Z=[(z:=(z^z<<13^z>>7^z<<17)&(2**64-1))for _ in[0]*129]
T={};M=10**5;GN=0;GL=0;GA=0;GK=[];GH=[];SP=0
def V(b,w,k,s):
 t=n=0
 for u,sg in((b,1),(w,-1)):
  while u:
   l=u&-u;q=l.bit_length()-1;u^=l;i=q if sg>0 else 31-q
   if k&l:t+=sg*150;n+=sg*150
   else:t+=sg*(100+M1[i]);n+=sg*100
 t+=n*(24-b.bit_count()-w.bit_count())//96
 return t if s<1 else -t
def G(b,w,k,s,R=0):
 o=[];q2=[];u,t=(b,w)if s<1 else(w,b);v=b|w
 def j(q,v,t,c,p):
  f=0
  for x in d:
   l=J[q][x]
   if l<0 or v>>l&1:continue
   y=S[q][x]
   if not t>>y&1:continue
   f=1;e=c|1<<y;n=p+(l,)if R else p;r=not g and(l>=28 if s==0 else l<4)
   if r:o.append((a,l,e,1,n))
   else:j(l,v&~(1<<y),t&~(1<<y),e,n)
  if not f and c:o.append((a,q,c,0,p))
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l
  g=(k&l)!=0;d=range(4)if g else range(2*s,2*s+2);a=q
  j(q,v&~l,t,0,(q,))
  for x in d:
   t2=S[q][x]
   if t2>=0 and not v>>t2&1:
    r=not g and(t2>=28 if s==0 else t2<4);q2.append((q,t2,0,r,(q,t2)if R else 0))
 return o or q2
def Q(t):
 p=t.split();b=w=k=h=0
 for i,c in enumerate(p[0]):
  if c!='.':
   x=1<<i;j='bBwW'.index(c);h^=Z[j*32+i]
   if j<2:b|=x
   else:w|=x
   if c in 'BW':k|=x
 if p[1]=='w':h^=Z[128]
 return b,w,k,p[1]=='w',int(p[2]),h
def mk(b,w,k,d,h,m):
 f=m&31;t=m>>5&31;c=m>>11;g=m>>10&1;wk=k>>f&1
 h^=Z[(d*2+wk)*32+f]^Z[(d*2+(wk|g))*32+t]^Z[128]
 x=c
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;h^=Z[((1-d)*2+(k>>q&1))*32+q]
 if d==0:b^=1<<f|1<<t;w&=~c
 else:w^=1<<f|1<<t;b&=~c
 k&=~c
 if wk:k^=1<<f|1<<t
 elif g:k|=1<<t
 return b,w,k,h
def nm(b,w,k,d,q,g,h,dp,al,be,pl):
 global GN,GA
 GN+=1
 if GN>=GL:GA=1;return 0
 if q>=40 or g>=400:return 0
 vs=G(b,w,k,d)
 if not vs:return -M+pl
 cp=vs[0][2]
 if dp<=0 and not cp:return V(b,w,k,d)
 if dp<0:dp=0
 ky=h^Z[q]^Z[g%128];e=T.get(ky);tm=e[3]if e else 0
 if e and e[0]>=dp:
   c=e[1]-pl*(e[1]>M-200)+pl*(e[1]<-M+200)
   if e[2]==1 or e[2]==2 and c>=be or e[2]==3 and c<=al:return c
 ps=[]
 for v in vs:
  p=v[0]|v[1]<<5|v[3]<<10|v[2]<<11
  kk=9e6 if p==tm else 8e6+v[2].bit_count()if v[2]else 7e6 if v[3]else 6e6 if p==GK[pl]else GH[d<<10|v[0]<<5|v[1]]
  ps+=[(-kk,p,v)]
 ps.sort();a0=al;bs=-M-1;bm=0
 for i,(_,p,v)in enumerate(ps):
  nb,nw,nk,nh=mk(b,w,k,d,h,p);nq=0 if v[2] else q+1
  if i:c=-nm(nb,nw,nk,1-d,nq,g+1,nh,dp-1-(i>2 and dp>2 and not v[2]),-al-1,-al,pl+1)
  else:c=-M-1
  if not GA and (not i or c>al):c=-nm(nb,nw,nk,1-d,nq,g+1,nh,dp-1,-be,-al,pl+1)
  if GA:return 0
  if c>bs:bs=c;bm=p
  if c>al:al=c
  if al>=be:
   if v[2]==0==v[3]:GK[pl]=p;GH[d<<10|v[0]<<5|v[1]]+=dp*dp+1
   break
 ss=bs+pl*(bs>M-200)-pl*(bs<-M+200)
 T[ky]=(dp,ss,1+2*(bs<=a0)+(bs>=be),bm)
 return bs
def rt(b,w,k,d,q,g,h,bd):
 global GN,GA,GK,GH,GL,SP
 vs=G(b,w,k,d,1)
 if not vs:return None
 if not vs[1:]:return vs[0]
 GN=0;GA=0;GK=[0]*128;GH=[0]*2048;len(T)>7e5 and T.clear()
 sc=[(v,0)for v in vs]
 for dp in range(1,65):
  GL=bd;al=-M-1
  for i,(v,_)in enumerate(sc):
   p=v[0]|v[1]<<5|v[3]<<10|v[2]<<11
   nb,nw,nk,nh=mk(b,w,k,d,h,p)
   c=-nm(nb,nw,nk,1-d,0 if v[2] else q+1,g+1,nh,dp-1,-M-1,-al,1)
   if GA:break
   sc[i]=(v,c)
   if c>al:al=c
  if GA:break
  sc.sort(key=lambda t:-t[1]);bt=sc[0][0]
 SP+=GN;return bt
def P(p,d):
 try:return json.load(U.urlopen(E+p,json.dumps(d).encode()))
 except:return {}
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  lm=g['legal_moves'];b,w,k,sd,q,h=Q(g['position']);r=g['opponent_rating']
  mv=rt(b,w,k,sd,q,g['plies'],h,max(1500,min(60000,(15e6-SP)//((25-g['game'])*50)*(5,8,12)[(r>700)+(r>1100)]/10)))
  t=''.join("abcdefgh"[2*(x&3)+(x>>2&1)]+str((x>>2)+1)for x in mv[4]) if mv else lm[0]
  t=t if t in lm else lm[0]
  g=P('/move',{'game':g['game'],'move':t})

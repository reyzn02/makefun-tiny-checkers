import urllib.request as R,json as J,os
F='abcdefgh'
S=[[0]*4 for _ in range(32)]
U=[x[:]for x in S]
A=[0,0,2,4,7,11,16,0]
P=[0]*32
K=P[:]
for q in range(32):
 r,f=q>>2,(q&3)*2+(q>>2&1)
 m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 P[q]=m
 K[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   t=x*4+y//2
   S[q][d]=t,1<<t
   x+=a
   y+=b
   if 0<=x<8 and 0<=y<8:U[q][d]=1<<t,1<<(x*4+y//2),x*4+y//2
W=(15<<28,15)
B=[1<<s for s in range(32)]
T={}
H=[0]*2048
M=1e5

def j(s,t,g,o,e,a,p,z,f,l,c):
 n=0
 for d in range(f,l+1):
  v=U[s][d]
  if not v:continue
  m,b,q=v
  if o&b or not e&m:continue
  n=1
  w=a|m
  if not g and c&b:z.append((t,q,w,1,p+(q,)))
  else:j(q,t,g,o&~m,e&~m,w,p+(q,),z,f,l,c)
 if not n and a:z.append((t,s,a,0,p))
def g(b,w,k,s):
 u=b if s==0 else w
 e=w if s==0 else b
 o=b|w
 c=W[s]
 z=[]
 m=u
 while m:
  l=m&-m
  q=l.bit_length()-1
  m^=l
  y=bool(k&l)
  f,l=((0,1),(2,3))[s]if not y else(0,3)
  j(q,q,y,o,e,0,(q,),z,f,l,c)
 if z:return z
 m=u
 while m:
  l=m&-m
  q=l.bit_length()-1
  m^=l
  y=bool(k&l)
  f,l=((0,1),(2,3))[s]if not y else(0,3)
  for d in range(f,l+1):
   v=S[q][d]
   if v and not o&v[1]:z.append((q,v[0],0,bool(c&v[1])and not y,(q,v[0])))
 return z
def a(b,w,k,s,v):
 f,t,p,r,_=v
 x=[b,w]
 x[s]=(x[s]^B[f])|B[t]
 x[1-s]&=~p
 k&=~p
 if k&B[f]:k=(k^B[f])|B[t]
 elif r:k|=B[t]
 return x[0],x[1],k
def e(b,w,k,s):
 m=p=0
 for v,u in((b,1),(w,-1)):
  while v:
   l=v&-v
   q=l.bit_length()-1
   v^=l
   if k&l:m+=u*175;p+=u*K[q if u>0 else 31-q]
   else:m+=u*100;p+=u*P[q if u>0 else 31-q]
 r=m+p+m*(24-(b|w).bit_count())//96+5
 return r if s==0 else -r

def h(b,w,k,s,q):
 n=(b|w).bit_count()
 G=(10000,6000,4000)[(n>=12)+(n>=20)]
 Z=[0]*128
 D=[0,G]
 def I(b,w,k,s,q,d,A,Y,y):
  D[0]+=1
  if D[0]>D[1]:raise KeyError
  if q>=40:return 0
  I2=(b,w,k,s,q)
  t=T.get(I2)
  o=t[3]if t else None
  if t and t[0]>=d:
   r=t[1]-y if t[1]>M-200 else t[1]+y if t[1]<-M+200 else t[1]
   if t[2]==0 or r>=Y and t[2]==1 or r<=A and t[2]==2:return r
  v=g(b,w,k,s)
  if not v:return -M+y
  if d<=0 and not v[0][2]:return e(b,w,k,s)
  def O(z):
   f,t,c,r,_=z
   u=f|t<<5
   if o and u|c<<10==o[0]|o[1]<<5|o[2]<<10:return 1e6
   if c:
    x=0
    u=c
    while u:
     l=u&-u
     u^=l
     x+=175 if k&l else 100
    return 10000+x+(500 if r else 0)
   if r:return 5000
   if Z[y]==u:return 3000
   return H[s<<10|f<<5|t]
  v.sort(key=O,reverse=True)
  B=-M-1
  W2=v[0]
  A0=A
  for i,z in enumerate(v):
   b2,w2,k2=a(b,w,k,s,z)
   nq=0 if z[2] else q+1
   if i==0:r=-I(b2,w2,k2,s^1,nq,d-1,-Y,-A,y+1)
   else:
    R=0
    if d>2 and i>2 and not z[2] and not z[3]:R=1+(d>5)
    r=-I(b2,w2,k2,s^1,nq,d-1-R,-A-1,-A,y+1)
    if R and r>A:r=-I(b2,w2,k2,s^1,nq,d-1,-A-1,-A,y+1)
    if A<r<Y:r=-I(b2,w2,k2,s^1,nq,d-1,-Y,-A,y+1)
   if r>B:B=r;W2=z
   if r>A:A=r
   if A>=Y:
    if not z[2] and not z[3]:
     Z[y]=z[0]|z[1]<<5
     H[s<<10|z[0]<<5|z[1]]+=d*d
    break
  T[I2]=(d,B+y if B>M-200 else B-y if B<-M+200 else B,2 if B<=A0 else 1 if B>=Y else 0,W2)
  return B
 v=g(b,w,k,s)
 if len(v)==1:return v[0]
 R=[0]*len(v)
 B2=0
 for d in range(1,65):
  D[0]=0
  D[1]=G if d>1 else 10**9
  A=-M-1
  O=sorted(range(len(v)),key=lambda i:R[i],reverse=True)
  try:
   for i in O:
    z=v[i]
    b3,w3,k3=a(b,w,k,s,z)
    R[i]=-I(b3,w3,k3,s^1,0 if z[2] else q+1,d-1,-M-1,-A,1)
    if R[i]>A:A=R[i]
  except KeyError:break
  B2=max(O,key=lambda i:R[i])
  if R[B2]>=M-200:break
 return v[B2]

HH,PP=os.environ['MAKEFUN_ENV_URL'][7:].split(':')
Y='http://'+HH+':'+PP
def p(a,b):
 d=R.urlopen(Y+a,J.dumps(b).encode()).read()
 return J.loads(d)
while 1:
 Q=p('/game',{})
 if Q['status']=='done':break
 while Q['status']=='your_move':
  z=Q['position'].split()
  b=w=k=0
  for i,c in enumerate(z[0]):
   if c!='.':
    if c in'bB':b|=B[i]
    else:w|=B[i]
    if c.isupper():k|=B[i]
  v=h(b,w,k,0 if z[1]=='b' else 1,int(z[2]))
  Q=p('/move',{'game':Q['game'],'move':''.join(F[(x&3)*2+(x>>2&1)]+str((x>>2)+1) for x in v[4])})

import os
from math import gcd,prod
P=2,3,5,7,11,13,17,19,23,29,31,37
def q(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 return all((x:=pow(a,d,n))<2 or x==n-1 or any((x:=x*x%n)==n-1 for _ in range(s-1))for a in P)
def r(n):
 for c in range(1,64):
  y=g=k=1
  while g<2:
   x=y
   for _ in range(k):y=(y*y+c)%n
   t=0
   while t<k and g<2:
    z=y
    for _ in range(min(128,k-t)):y=(y*y+c)%n;g=g*(x-y)%n
    g=gcd(g,n);t+=128
   k*=2
  if g<n:return g
  g=1
  while g<2:z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g
def s(n):
 f=[];v=[n]
 while v:
  n=v.pop()
  if n>1:
   for p in P:
    if n%p<1:
     if n>p:v+=p,n//p
     else:f+=n,
     break
   else:
    if q(n):f+=n,
    else:d=r(n);v+=d,n//d
 return prod(sum(p**e for e in range(f.count(p)+1))for p in set(f))
def w(t):return"\n".join(str(s(int(x)))for x in t.split()[1:])
I=os.getenv("INPUT_DIR","/input");O=os.getenv("OUTPUT_DIR","/output")
try:F=[f for f in os.listdir(I)if f[-3:]==".in"]
except:F=[]
if F:os.makedirs(O,exist_ok=1)
for f in F:open(O+"/"+f[:-3]+".out","w").write(w(open(I+"/"+f).read()))
F or print(w(open(0).read()))

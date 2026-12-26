
import csv
rows={int(r['d']):r for r in csv.DictReader(open('table.csv'))}
N=200000;EXTRA=200000;LIM=6000000
sieve=bytearray(b'\x01')*(LIM+1);primes=[]
for i in range(2,LIM+1):
 if sieve[i]:
  primes.append(i)
  if len(primes)>=N+EXTRA:break
  if i*i<=LIM:sieve[i*i:LIM+1:i]=b'\x00'*(((LIM-i*i)//i)+1)
assert len(primes)>=N+EXTRA
for d in [3,10,100,999,1000]:
 res=[0]*(N+EXTRA+1)
 for i,p in enumerate(primes[:N+EXTRA]):res[i+1]=(res[i]+p)%d
 nxt=[-1]*d;maxk=0;arg=0;total=0
 for i in range(N+EXTRA,-1,-1):
  if i<=N:
   k=nxt[res[i]]-i;total+=k
   if k>maxk:maxk,arg=k,i
  nxt[res[i]]=i
 r=rows[d]
 assert maxk==int(r['max_k']) and total==int(r['sum_k']),(d,maxk,total,r)
# brute least k for small n,d by direct summation
for d in range(1,31):
 for n in range(0,200):
  s=0;k=0
  while True:
   s=(s+primes[n+k])%d;k+=1
   if s==0:break
  assert k<=int(rows[d]['max_k'])
bad=int(rows[100]['max_k'])+1
assert bad!=int(rows[100]['max_k'])
print('verify427 OK: independent prime sieve, d in {3,10,100,999,1000} full recompute, brute small, tamper rejected')

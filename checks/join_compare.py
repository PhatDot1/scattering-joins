import re,csv,json,hashlib,itertools,math,collections
from pathlib import Path
from fractions import Fraction
def parts(V,edge):
 V=set(V);out=[]
 while V:
  C={min(V)}
  while True:
   D=C|{j for j in V-C if any(edge(i,j) for i in C)}
   if D==C:break
   C=D
  V-=C;out.append(sorted(C))
 return sorted(out,key=lambda a:(len(a),a))
def audit(n):
 f='Data%d.csv'%n
 raw=(Path(__file__).parent/'data'/f).read_bytes()
 assert hashlib.md5(raw).hexdigest()==sums[f].split(':')[1]
 rows=list(csv.DictReader(raw.decode('utf-8-sig').splitlines(),delimiter=';'))
 assert len(rows)==[1,3,15,129,2328][n-4]
 for j,row in enumerate(rows,1):
  assert int(row.get('',j))==j
  txt=row['Non-edges']
  assert re.fullmatch(r'[\d, {}\s]*',txt),txt
  N=[tuple(sorted(map(int,t))) for t in re.findall(r'\d+',txt) if t]
  V=list(range(1,n+1))
  assert len(set(N))==len(N)==n*(n-1)//2-int(row['Number of edges']) and set(N)<=set(itertools.combinations(V,2)),(n,j,txt)
  N=set(N); non=lambda i,j:tuple(sorted((i,j))) in N
  edge=lambda i,j:i!=j and not non(i,j)
  C=parts(V,non)
  if len(C)==1:continue
  A=C[0];B=sorted(set(V)-set(A))
  if len(A)==1:
   assert len(parts(B,edge))==1 and len(B)>1
   case='universal'
  else:
   independent=lambda D:all(non(i,j) for i,j in itertools.combinations(D,2))
   if independent(A) and independent(B):case='singular bipartite'
   elif not independent(A) and not independent(B):case='two internal edges'
   else:
    if independent(B): A,B=B,A
    c=len(parts(B,edge))
    case='connected base' if c==1 else ('singular cone' if len(A)>=3 else 'component scaling')
  pi=[0]*(n+1)
  def visit(i,blocks):
   if i>n:pi[len(blocks)]+=1;return
   for b in blocks:
    if all(non(i,t) for t in b):
     b.append(i);visit(i+1,blocks);b.pop()
   visit(i+1,blocks+[[i]])
  visit(1,[])
  val=sum((-1)**(l-3)*math.factorial(l-3)*pi[l] for l in range(3,n+1))
  # Independent chromatic polynomial by counting proper colorings with q named colors via subset DP
  from functools import lru_cache
  independent_masks=[S for S in range(1,1<<n) if all(non(i,j) for i,j in itertools.combinations([t for t in V if S>>(t-1)&1],2))]
  @lru_cache(None)
  def color(S,q):
   if not S:return 1
   if q==0:return 0
   return color(S,q-1)+sum(color(S^T,q-1) for T in independent_masks if S&T==T)
  # quotient degree n-3, interpolate at 2 from 3..n
  F=0
  for q in range(3,n+1):
   num=color((1<<n)-1,q)-pi[2]*q*(q-1)
   F+=Fraction(num,q*(q-1)*(q-2))*(-1)**(q-3)*math.comb(n-2,q-2)
  assert F==val
  mu=int(row['ML deg'])
  applied=case in ('universal','two internal edges','connected base')
  yield [n,j,' '.join(''.join(map(str,e)) for e in sorted(N)),str(C),str(A),str(B),case,mu,val,abs(val),str(pi),('match' if mu==abs(val) else 'MISMATCH') if applied else 'excluded',mu!=abs(val)]
# MD5 checksums published with Zenodo record 17629175
sums={'Data4.csv':'md5:aed6f2bd9188a902eb5b8d437dfe7308','Data5.csv':'md5:ec7c6bea8b51f8acf9689dcccc5946c0',
 'Data6.csv':'md5:1d676dc103794d1a50ff8f2b990898fa','Data7.csv':'md5:1157f7b64dad64a64f011fadb72a1abf',
 'Data8.csv':'md5:a035c9415a708c49677daa75fddecabf'}
L=[]
for n in range(4,9):
 R=list(audit(n));L+=R
 print(n,len(R),collections.Counter(x[6] for x in R),collections.Counter(x[-2] for x in R),flush=True)
for name,rows in [('joins',L),('excluded',[x for x in L if x[-2]=='excluded']),('differences',[x for x in L if x[-1]])]:
 with open(Path(__file__).parent.parent/'verification'/(name+'.csv'),'w',newline='') as f:
  w=csv.writer(f);w.writerow(['n','data_row','nonedges','complement_components','A','B','case','reported_mu','signed_sum','absolute_sum','pi_from_0','status','raw_difference'])
  w.writerows(rows)
 print(name,len(rows))
assert len(L)==699 and sum(r[-2]=='match' for r in L)==678
assert {(x[0],x[1]) for x in L if x[-1]}=={(7,32),(8,172),(8,1431),(8,2004)}
assert len({(x[0],x[2]) for x in L})==699


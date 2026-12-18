import sympy as S
from itertools import product
from pathlib import Path
import sys
print(sys.version,S.__version__)
def ideal(m):
    z=S.symbols('z:'+str(m))
    w=(1,)+S.symbols('w1:'+str(m))
    h=S.Symbol('h')
    # h is the reciprocal of the first edge factor. Eliminate it.
    polys=[S.prod(z)-1,h*(1-z[0])-1]+[w[i]-h*(1-z[i]) for i in range(1,m)]
    # Retain derived relations from the graph to speed Buchberger.
    polys += [z[i]-1+w[i]*(1-z[0]) for i in range(1,m)]
    G=S.groebner(polys,h,*z[1:],*w[:0:-1],z[0],domain=S.QQ,order="lex")
    L=[p.as_expr() for p in G.polys if not p.as_expr().has(h)]
    (Path(__file__).parent.parent/'verification'/('ideal%d.txt'%(m+2))).write_text('\n'.join(map(str,L))+'\n')
    assert all(S.expand(z[i]-1+w[i]*(1-z[0])) in L for i in range(1,m))
    F,=[f for f in L if not f.has(*z[1:])]
    assert len(L)==m
    A,B=S.Poly(F,w[-1]).all_coeffs()
    # certify coefficient recurrence for efficient evaluation
    a,b=z[0],S.Integer(-1)
    for wi in w[1:-1]:
        a,b=S.expand(a*(1-wi*(1-z[0]))),S.expand(b-wi*a)
    scale=A.coeff(z[0],m-1).subs(dict.fromkeys(w[1:-1],1))
    assert scale in (1,-1) and S.expand(A-scale*a)==S.expand(B+scale*b)==0
    return L
def count(m,q):
    # Count by triangular substitution, w_last fixed by F.
    total=0
    for z in range(1,q):
        for v in product(range(1,q),repeat=m-2):
            a,b=z,1
            for wi in v:
                b=(b+wi*a)%q
                a=a*(1-wi*(1-z))%q
            if a and b and (a+b*(1-z))%q: total+=1
    return total
def pred(m,q):
    return ((q-2)**m+(-1)**m*(q-2))//(q-1)+((q-1)**m+(-1)**m*(q-1))//(q*(q-1))
for m in (4,5,6):
    ideal(m)
    for q in (5,7,11,13):
        N=count(m,q)
        print(m+2,q,N,pred(m,q),flush=True)
        assert N==pred(m,q)

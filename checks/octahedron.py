import itertools
for p in (5,7,11,13):
    c=0
    R=range(1,p)
    for z1,z2,z3,z4,z5,z6 in itertools.product(R,repeat=6):
        if (z1*z4*z5-z4-z5+1)%p: continue
        if (z2*z4*z6-z2*z4-z2*z6+1)%p: continue
        if (z3*z5*z6-z3*z5+z3-z6)%p: continue
        c+=1
    print(p,c,p**3-6*p**2+14*p-11)

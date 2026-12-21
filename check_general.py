"""Exact finite checks for GENERAL (5), (16), (17) and SMEAR section 4.3.
Python 3, standard library only. Tests algebra, not the compactness arguments.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def mv(a,x):
    return [dot(row,x) for row in a]


def risk(ensemble,b):
    return sum(w*sum((u*z-y)**2 for z,y in zip(v,mv(b,v))) for w,u,v in ensemble)


checked=0
for k in range(1,9):
    for j in range(k+1,15):
        if gcd(k,j)!=1:
            continue
        x,y=F(j*j-k*k,j*j+k*k), F(2*j*k,j*j+k*k)
        assert x*x+y*y==1
        for d in (1,5,7,11):
            family=[(F(1,2),r*d,(x,r*y)) for r in (-1,1)]
            t=2*d*x*y
            b=((0,t),(t,0))
            lam=(x*x,y*y)
            s1=[[sum(w*u*v[i]*v[j] for w,u,v in family) for j in range(2)]
                for i in range(2)]
            assert all(b[i][j]*(lam[i]+lam[j])==2*s1[i][j] for i in range(2) for j in range(2))
            optimum=d*d-sum(2*s1[i][j]**2/(lam[i]+lam[j]) for i in range(2) for j in range(2))
            assert optimum==risk(family,b)==d*d*dot(family[0][2],family[1][2])**2
            for h in (-3,1,2):
                c=((h,t+1),(t+1,-2*h))
                assert risk(family,c)-optimum==1+(lam[0]+4*lam[1])*h*h
            checked+=1
print("rational Bayes examples checked:",checked)

count=0
for size in range(2,8):
    for points in combinations(range(10),size):
        for D in range(1,12):
            d=max(y-x for x in points for y in points if 0<=y-x<D)
            if 2*d>=D:
                continue
            blocks=[]
            for x in points:
                if not blocks or x-blocks[-1][-1]>=D:
                    blocks.append([])
                blocks[-1].append(x)
            assert max(b[-1]-b[0] for b in blocks)==d
            assert all(min(b)-max(a)>=D for a,b in zip(blocks,blocks[1:]))
            count+=1
print("finite support and grouping scales checked:",count)

for q in range(4,70):
    # Essential supports [q**j, q**j+1], j=0,...,7.
    # The first gap gives the upper quotient in GENERAL section 5.3.
    b=[q**j for j in range(8)]
    D=q-2
    assert min(y-x-1 for x,y in combinations(b,2))==D
    for a,c in zip(b,b[1:]):
        assert F(a,c)==F(1,q)
print("geometric spacing ratios checked:",66)

p=F(1,100)
var=(1-p)/12+p*(1-p)*F(61,2)**2
assert var<16
assert F(1,10)/(F(1,10)+4)>p
assert F(1,16)-4*p/100>0
print("SMEAR 4.3 target variance:",var)
print("SMEAR 4.3 lower coefficient at r^2:",F(1,16)-4*p/100)

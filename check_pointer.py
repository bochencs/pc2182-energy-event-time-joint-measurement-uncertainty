"""Exact rational integrals for the correlated positive-recoil pointer.
Run with Python 3. No simulations, quadrature or third party imports.
"""
from fractions import Fraction as F
from math import factorial as fac, comb


def simplex(i,j,k=0):
    """Integral of y**i z**j (1-y-z)**k over y,z>=0 with y+z<=1."""
    return F(fac(i)*fac(j)*fac(k),fac(i+j+k+2))


# y=a-b, z=1-a, b=1-y-z. chi=sqrt(180) y z.
norm = 180*simplex(2,2)
mean = norm - 180*simplex(2,3)
energy2 = norm - 360*simplex(2,3) + 180*simplex(2,4)
time2 = 180*(simplex(2,0)-2*simplex(1,1)+simplex(0,2))
recoil = 180*simplex(3,2)
assert (norm,mean,energy2,time2,recoil)==(1,F(4,7),F(5,14),15,F(3,7))
print("norm, mean a, E a^2, E t^2 / hbar^2, E r:",norm,mean,energy2,time2,recoil)


def source54(x,u,v):
    """Exact integral over final particle energy w, u and v inputs."""
    if not (0<x-u<1 and 0<x-v<1):
        return F(0)
    # 0 < x-w < min(x-u,x-v), w >= max(u,v).
    lo,hi=max(u,v),x
    poly = (u*v,-(u+v),F(1))
    return 180*(1+u-x)*(1+v-x)*sum(
        p*(hi**i-lo**i)/i for i,p in enumerate(poly,1))


def reduced(a,b):
    if not (0<a<1 and 0<b<1):
        return F(0)
    m=min(a,b)
    return 180*(1-a)*(1-b)*(a*b*m - (a+b)*m**2/2 + m**3/3)


n=0
for x in [F(i,7) for i in range(-4,19)]:
    for u in [F(i,8) for i in range(17)]:
        for v in [F(i,5) for i in range(11)]:
            assert source54(x,u,v)==reduced(x-u,x-v)
            n+=1
print("agreement of source and reduced kernels, rational triples:",n)

# Autocorrelation at offset d=|delta|. Integrate
# 180 y(y+d)z(z+d) over y,z>=0 and y+z<=1-d.
p=[F(0)]*7
for i in (1,2):
    for j in (1,2):
        for h in range(i+j+3):
            p[4-i-j+h] += 180*simplex(i,j)*comb(i+j+2,h)*(-1)**h
assert p[0]==1 and p[1]==0 and -2*p[2]==time2
assert sum(p)==0
print("autocorrelation coefficients, ascending powers of abs(delta):",*p)

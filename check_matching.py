# SPDX-License-Identifier: Apache-2.0
"""Arithmetic and stress tests for Matching Bounds.
Python standard library. This is not a verification of the infinite estimates.
"""
from fractions import Fraction as F
from math import sin, cos, sqrt, pi
from random import Random
from statistics import fmean
from check_results import ehi

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def chord_ratio(j,x,d,M):
    # x and d are integers in units of 2^-M. Reduce phase exactly before
    # trigonometry and factor out the common complex terms within each scale.
    vals=[0j]*12
    for k in range(j+1):
        # exp(i pi 2^k (x+d))-exp(i pi 2^k x)
        # = 2 i sin(pi 2^k d/2) exp(i pi 2^k (2x+d)/2).
        denominator=1<<(M+1-k)
        phase=pi*((2*x+d)%(2*denominator))/denominator
        diff=d%(2*denominator)
        amp=0 if diff%denominator==0 else 2*sin(pi*diff/denominator)
        vals[k%12]+=2**((j-k)/3)/8*amp*complex(-sin(phase),cos(phase))
    t=d/(1<<(M-j))
    return sqrt(sum(abs(v)**2 for v in vals))/min(t,t**(1/3))


def chord():
    rng=Random(2424)
    ratios=[]
    for j in (0,1,2,6,11,12,13,17,23,24,25,37,49,60,80,96):
        M=j+40
        unit=1<<M
        deltas=[max(1,min(unit,(1<<p)+q)) for p in range(0,M+1,2) for q in (-1,0,1)]
        deltas+=[rng.randint(1,unit) for _ in range(200)]
        for delta in deltas:
            for start in (0,unit-delta,rng.randint(0,unit-delta)):
                ratio=chord_ratio(j,start,delta,M)
                assert 1/16-1e-11<=ratio<=5+1e-11
                ratios.append(ratio)
    print(f"Chords: {len(ratios):,} stress cases through level 96. Observed normalized range {min(ratios):.8f} to {max(ratios):.8f}")
    # Exact slack in the analytic residue-class separation and upper constants.
    assert F(22,7)/255+F(4,15)<1
    assert F(5,4)**3<2
    assert F(22,7)/(1-F(4,5)**2)+4/(F(5,4)-1)<40
    assert 3*2**8<2**12
    assert F(7,12) < F(24,5)
    assert F(287,288)*F(577,576)<1


def scales():
    H=2**200
    R=2**24
    c=F(1,16)
    lower=c*c/(61440*R**5)-F(2,H**2)-F(1,7680*H)
    upper=F(300,H)
    assert lower>upper>0
    assert 2**7<R**6 and 2**1<R**6
    assert 2**5<R**6
    assert F(5,10**9)+F(32,1000)+F(1,4)<F(1,3)
    assert F(1,3)**2<F(1,8)
    assert F(1,15360*(10**17+1))-F(2,10**34)>0
    assert F(1,7680)*F(1,2)==F(1,15360)
    print(f"Modified family: floor > {float(lower)*.999999:.6g}, ramp ceiling <= {float(upper)*1.00001:.6g}")
    print(f"Original family: positive all-measurable lower bound at H=10^17 is {float(F(1,15360*(10**17+1))-F(2,10**34)):.9g}")


def time_tests():
    # Exact projection bound on finite words, compare within-cell sum and lag sum.
    rng=Random(457)
    n=128
    for trial in range(160):
        u=[F(rng.randrange(129),128) for i in range(n)]
        m=rng.choice((2,4,8,16,32))
        delta=F(1,2**rng.randrange(7))
        left=F(0)
        for i in range(0,n,m):
            vals=u[i:i+m]
            center=sum(vals)/m
            left+=sum((x-center)**2 for x in vals)
        right=sum(min(F(1),((u[i+s]-u[i])/delta)**2)
                  for s in range(1,m+1) for i in range(n-s))/m
        assert left<=right
    print("Projection inequality: 160 finite exact-rational analogues passed")
    # Test the penalty splitting and power bounds numerically.
    def psi(t):return min(t*t,abs(t)**(2/3))
    for trial in range(8000):
        a=2**(-rng.random()*40)
        z=rng.uniform(-1,1)*2**(rng.random()*64-32)
        y=rng.uniform(-1,1)*2**(rng.random()*64-32)
        assert psi(a*z)<=a**(2/3)*psi(z)*(1+1e-12)
        assert psi(y+z)<=4*(psi(y)+psi(z))*(1+1e-12)
    print("Increment estimates: 8,000 finite scaling and splitting tests passed")


def main():
    scales()
    chord()
    time_tests()
    print("PASS. These checks do not execute the global search or certify the continuum lemmas.")


if __name__=="__main__":
    main()

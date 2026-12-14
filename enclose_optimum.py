# SPDX-License-Identifier: Apache-2.0
"""Rational arithmetic part of the PC-676 high-stiffness example.
Python 3.10+. No dependencies. Symbolically integrate a polynomial in cosines
using the zero Fourier coefficient, with an explicit tail enclosure.
Physical conclusions are conditional on the analytic proof in PC676_Value.md.
"""
from fractions import Fraction as F
from math import factorial
import argparse, json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

H=2**200
D=2**92
ORDER=83


def root_floor(n,d):
    a,b=0,1
    while b**d<=n:
        b*=2
    while a+1<b:
        t=(a+b)//2
        if t**d<=n:a=t
        else:b=t
    assert a**d<=n<(a+1)**d
    return a


def atan_1over(q,n=41):
    s=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    t=s+F((-1)**n,(2*n+1)*q**(2*n+1))
    return min(s,t),max(s,t)


def pi_bounds():
    a,b=atan_1over(5)
    c,d=atan_1over(239)
    return 16*a-4*d,16*b-4*c


def zero_coefficient(r,z):
    # r,z represent r/D, z/D. The Laurent polynomial X=B/2-1 has
    # integer coefficients over the common denominator Q=8 D^4.
    Q=8*D**4
    terms={0:-Q}
    for j in range(3):
        for k in range(j+1):
            w=r**j*z**k*D**(4-j-k)
            terms[0]+=6*w
            for h in (2**k,-2**k):
                terms[h]=terms.get(h,0)-w
    assert sum(abs(v) for v in terms.values())*2<=Q
    assert 2*sum(r**j*z**k*D**(4-j-k) for j in range(3) for k in range(j+1))<=3*D**4
    # The integral of X^n is the constant coefficient of its nth power.
    # No real quadrature or floating arithmetic is used.
    v={0:1}
    q=1
    ans=F(1)
    coeff=F(1)
    for n in range(1,ORDER+1):
        new={}
        for h,w in terms.items():
            for a,b in v.items():
                key=a+h
                new[key]=new.get(key,0)+b*w
        q*=Q
        v=new
        coeff*=F(3-2*n,2*n)
        ans+=coeff*F(v[0],q)
    return ans


def intervals():
    # r=2^-24-1/6, z=2^-2/3
    r=root_floor(D**6//2**145,6)
    z=root_floor(D**3//4,3)
    assert r**6*2**145<=D**6<(r+1)**6*2**145
    assert z**3*4<=D**3<(z+1)**3*4
    pl,ph=pi_bounds()
    assert F(314,100)<pl<ph<F(22,7)
    l=zero_coefficient(r,z)-F(1,2**ORDER)
    h=zero_coefficient(r+1,z+1)+F(1,2**ORDER)
    assert 0<l<h<2
    s0=pl**2*l*l/128
    s1=ph**2*h*h/128
    assert 0<s0<s1<1 and s1-s0<F(1,10**24)
    # Projection of the first 72 moving centers, with L=2, M=3, c=1/8.
    N=2**33
    geom=F(36,N**2)+(34*N+1)*F(3,2*2**100)
    assert geom<F(1,10**18)
    # Below: if E2 >= 1 trivial, else use S2 + sqrt(E2) < 2.
    assert 2*geom<F(2,10**18)
    # Tail after j=2. Each squared derivative block <= 2^(-137 j/6)
    # and hence the entire tail < 2^-67.
    assert 3*137>6*68
    assert F(4,2**67)<F(3,10**20)
    # Bounds in value note for normalization, escape and likelihood.
    assert 4**40*factorial(40)*300 < H**19
    assert 3*10**70 < H**4
    assert F(7680*301,H)<1
    assert H>10**60
    transfer=F(300,2**100)
    xlo=s0-2*geom-transfer
    xhi=s1+F(4,2**67)+transfer
    assert xlo>0 and xhi-xlo<F(21,10**19)
    def linear(pi0,x,y):
        return F(3,512)*pi0*pi0*(1+x*(1+y)+x*x*(1+y+y*y))
    linlo=linear(pl,F(r,D),F(z,D))-F(5,H)-transfer
    linhi=linear(ph,F(r+1,D),F(z+1,D))+F(1,2**67)+transfer
    assert linlo>xhi
    savelo=100*(1-xhi/linlo)
    savehi=100*(1-xlo/linhi)
    assert F('1.421843154124')<savelo<=savehi<F('1.421843154126')
    return (s0,s1),(xlo,xhi),(xlo/(3*H),xhi/(3*H)),(linlo/(3*H),linhi/(3*H)),(savelo,savehi)


def fmt(x,digits,up):
    # Return a directed decimal. Avoid converting the huge rational to a string.
    n=(x.numerator*10**digits+(x.denominator-1 if up else 0))//x.denominator
    a,b=divmod(n,10**digits)
    return f'{a}.{b:0{digits}d}'


def main():
    pars=argparse.ArgumentParser()
    pars.add_argument('--json',type=Path)
    args=pars.parse_args()
    s,x,w,lin,savings=intervals()
    out={}
    for key,(l,h),scale,precision in [('arc_length_squared',s,1,25),('three_H_times_work',x,1,19),
                                       ('work_times_1e62',w,10**62,17),
                                       ('linear_work_times_1e62',lin,10**62,17),
                                       ('percent_savings',savings,1,14),
                                       ('relative_width', (F(0),(w[1]-w[0])/w[0]),1,19)]:
        lo=fmt(l*scale,precision,False)
        hi=fmt(h*scale,precision,True)
        assert F(lo)<=l*scale and F(hi)>=h*scale
        print(f"{key} in [{lo}, {hi}]")
        out[key]=[lo,hi]
    out['H']=str(H)
    out['order']=ORDER
    out['status']='Rational enclosure conditional on the estimates in PC676_Value.md'
    assert (w[1]-w[0])/w[0]<F(4,10**17)
    if args.json:
        args.json.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print("PASS. The rational calculation checks the final bounds, not the stochastic reductions.")


if __name__=='__main__':
    main()

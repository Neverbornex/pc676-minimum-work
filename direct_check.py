# SPDX-License-Identifier: Apache-2.0
"""Separate numerical cross-check using the original derivative vectors.
The finite quadrature here is not used to certify an error bound.
"""
from decimal import Decimal as D, localcontext
import csv
from pathlib import Path
import argparse


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--csv',type=Path)
    out=p.parse_args()
    with localcontext() as ctx:
        ctx.prec=65
        pi=D('3.1415926535897932384626433832795028841971693993751058209749445923078')
        def sn_cs(angle):
            a=angle % (2*pi)
            if a>pi:a-=2*pi
            ss=a
            cc=D(1)
            x,y=ss,cc
            for i in range(1,44):
                y*=-a*a/(2*i*(2*i-1))
                x*=-a*a/(2*i*(2*i+1))
                ss+=x
                cc+=y
            return ss,cc
        two=D(2)
        def response(j,k):
            return D(2)**(-D(5)*j/12) * (D(2)**(D(j)/3))/8 * (D(2)**(-D(k)/3)) * pi * (2**k)
        scales={(j,k):response(j,k) for j in range(3) for k in range(j+1)}
        def speed(x):
            trig=[sn_cs(pi*x*(2**k)) for k in range(3)]
            norm=D(0)
            for (j,k),b in scales.items():
                sine,cosine=trig[k]
                m=24*j+1+2*k
                norm+= (b*sine)**2/(2**m) + (b*cosine)**2/(2**(m+1))
            return norm.sqrt()
        n=2048
        values=[speed(D(i)/n) for i in range(n+1)]
        for width in [64,128,256,512,1024,2048]:
            arc=sum(values[:n:n//width])/width
            print(f"trapezoid nodes {width:4d}, S^2 = {arc**2:.43f}")
        assert D('0.0570074704024088602717998') < arc**2 < D('0.0570074704024088602718000')
        print(f"ideal central estimate, S^2/(3 H) = {arc**2/(3*2**200):.31E}")
        print("Numerical cross-check passed. The directed enclosure is in enclose_optimum.py.")
        if out.csv is not None:
            with out.csv.open("w",newline="",encoding="utf8") as f:
                w=csv.writer(f,lineterminator="\n")
                w.writerow(['dial_setting','normalized_time_approx','speed_approx'])
                integral=D(0)
                for i in range(0,n+1,2):
                    if i: integral+=(values[i-2]+4*values[i-1]+values[i])/(3*n)
                    w.writerow([f'{D(i)/n:.12f}',f'{integral/arc:.12f}',f'{arc/values[i]:.12f}'])


if __name__=='__main__':
    main()

# SPDX-License-Identifier: Apache-2.0
"""PC-676 finite calculations. Python 3.10+, standard library.
Run with python check_results.py (also accepts --csv PATH).
Tests arithmetic, selected finite cases and independent formulas.
No stochastic theorem or infinite limiting statement is machine-certified.
"""
import argparse, csv, itertools, math, random
from fractions import Fraction as F
from collections import Counter
from decimal import Decimal as D, localcontext
from bisect import bisect_right
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def exp_bounds(x, n=128):
    """Rational enclosure of exp(x). Positive Taylor tail bounded geometrically."""
    x = F(x)
    if x < 0:
        lo, hi = exp_bounds(-x, n)
        return 1/hi, 1/lo
    assert x < n+2
    term = total = F(1)
    for i in range(1, n+1):
        term *= x/i
        total += term
    return total, total+term*x/(n+1)/(1-x/(n+2))


def elo(x):
    return exp_bounds(x)[0]


def ehi(x,n=128):
    return exp_bounds(x,n)[1]


def ramp():
    print("I. Analytic translating trap on the line")
    # 3.14 < pi < 22/7. Use sin t >= t-t^3/6 and cos t >= 1-t^2/2.
    pi_lo, pi_hi = F(314,100), F(22,7)
    for r, target in [(F(4,100),F(12,100)), (F(5,100),F(15,100))]:
        assert r*pi_lo - (r*pi_hi)**3/6 > target
    assert 1-(pi_hi/10)**2/2 > F(9,10)
    assert 100*(2*pi_lo*F(9,10)-F(1,10))*elo(15)-1 > 4000
    assert F(1,54)+ehi(-12) < F(2,100)
    exit_hi = 108*1000**2*100*ehi(-75)/(1-ehi(-25))**3
    assert exit_hi < F(1,100)
    assert elo('-0.52') > F('0.59') and ehi('-1.2') < F('.302')
    assert 1-elo('-.6') < F('.452')
    p_lo = F('.99')*F('.46')*F('.59')
    q_hi = F('.302')*F('.452')
    assert p_lo/2>F(1,8) and p_lo/q_hi > F(19,10)
    k_lo = F(1,2)*F(1,8)*F(9,19)**2
    assert k_lo == F(81,5776) > F(1,100)
    print(f"rational checks passed, exit < {float(exit_hi)*1.001:.6g}, p/q > 1.9")
    print(f"binary work >= {k_lo} = {float(k_lo):.12g}, ramp <= 1/100")
    # At fractions of a period identify pre-jump points with valley before,
    # high after, with no equality at an edge. These are examples, not a proof.
    for d in range(1,200):
        # d/200. All cases attain a point of this grid strictly inside.
        assert any((i-4*d) % 800 in range(1,200) or
                   (i-4*d) % 800 in range(601,800) for i in range(201,600))
    print("199 nonzero phase shifts passed")


def lattice(j):
    L = 2**((j+2)//3)
    # Explicitly walk the cube as in the note.
    row = range(L+1)
    layer = [(x,y) for y in row for x in (row if y%2==0 else reversed(row))]
    return list(itertools.islice(((x,y,z) for z in row for x,y in
           (layer if z%2==0 else reversed(layer))),2**j+1))


def curves():
    count=0
    for j in range(18):
        pts=lattice(j)
        assert len(pts)==len(set(pts))==2**j+1
        assert all(sum(abs(x-y) for x,y in zip(a,b))==1
                   for a,b in zip(pts,pts[1:]))
        count+=len(pts)-1
    assert (F(1,3)+F(1,4))**2<F(1,2)
    assert F(7,12) < F(3,5) and F(5,12)-F(1,3)==F(1,12)
    print(f"{count:,} unit edges validated on 18 cubes, all paths vertex-simple")


def harmonic():
    # Two separate evaluations. First compute the mean by sequential relaxation.
    # Second integrate the kernel over pairs of holds, including infinite
    # initial and final exterior half-lines, without using the jump expansion.
    rng=random.Random(676)
    with localcontext() as c:
        c.prec=65
        worst=D(0)
        for case in range(180):
            duration=[D(rng.randrange(1,30))*D(10)**(-rng.randrange(2,19))
                      for _ in range(rng.randrange(1,14))]
            vals=[D(0)]+[D(rng.randrange(-9,10))/10 for _ in duration]+[D(1)]
            k=D(2)**rng.randrange(-6,55)
            hold=[D(0)]+[(-k*t).exp() for t in duration]+[D(0)]
            m=vals[0]
            a=D(0)
            for i in range(1,len(vals)):
                a += k/2*((m-vals[i])**2-(m-vals[i-1])**2)
                m=vals[i]+(m-vals[i])*hold[i]
            b=D(0)
            for i in range(len(vals)-1):
                between = D(1)
                for l in range(i+1,len(vals)):
                    b+=k/2*(vals[i]-vals[l])**2*(1-hold[i])*(1-hold[l])*between
                    between*=hold[l]
            worst=max(worst,abs(a-b)/max(D(1),abs(a),abs(b)))
            assert a>=0 and b>=0 and worst < D('1e-56')
    print(f"180 oscillator words, forward mean vs hold-pair integration, max scaled difference {worst:.3E}")


def phi(a,d):
    return a-max(-d,min(d,a))


def signed_excess():
    # Integer scale with parent threshold 16, child 8.
    # Group all eight-tuples by (sum, sum of signed excesses) while retaining
    # the smallest squared penalty, enough to check the worst case.
    alphabet=(-64,-31,-16,-9,-8,-7,-3,-2,-1,0,1,2,3,7,8,9,16,31,64)
    data={(0,0):0}
    for _ in range(8):
        row={}
        for (s,v),cost in data.items():
            for a in alphabet:
                key=(s+a,v+phi(a,8))
                row[key]=min(row.get(key,10**9),cost+min(a*a,64))
        data=row
    for (s,v),cost in data.items():
        assert 64*abs(v-phi(s,16))<=8**3*8*cost
    print(f"signed inequality covers {len(alphabet)**8:,} increment tuples, {len(data):,} terminal states")


def time_increments():
    # Exact fixed-lag tests on a grid, with exterior extension. For constant
    # cells and integer lags the integrals are exactly sums of cell lengths.
    rng=random.Random(111)
    R=8
    n=1024
    samples=0
    for case in range(42):
        if case==0:
            u=list(range(n))
        elif case==1:
            u=[0,n]*(n//2)
        else:
            u=[rng.randrange(n+1) for _ in range(n)]
        u=[0]*n+u+[n]*n
        def inc(lag):
            a=Counter(b-c for c,b in zip(u,u[lag:]))
            assert sum(k*v for k,v in a.items())==lag*n
            return a
        for j in range(3):
            s=n//(R**j)
            ds=n//2**j
            for t in (s,s//2) if s//2>=8 else (s,):
                p,q=inc(t),inc(t//8)
                jump=lambda a,d:sum(phi(k,d)*v for k,v in a.items())
                left=abs(R*jump(q,ds//2)-jump(p,ds))
                right=R**4*sum(min(k*k,(ds//2)**2)*v for k,v in q.items())
                assert left*(ds//2)<=right
                samples+=1
    print(f"{samples} signed integral tests with arbitrary returns and exterior holds")



def gap():
    print("\nII. Finite costs on all finite protocols")
    curves()
    harmonic()
    signed_excess()
    time_increments()
    assert ehi(F(2,3))<2<elo(F(3,4))
    assert 2**3 > F(3,2)**5
    assert ehi(F(99,100))<4
    assert 4*(1+36*2)<300 and 4*(1+8*2)==68  # actual geometric sum is strictly below 2
    assert 12*F(3,2)*ehi(F(1,3))<36
    assert elo(F(-2,24))/72>F(1,200)
    assert ehi(1)<3
    assert F(1,16)/ehi(1)>F(1,48)
    assert 2*elo(F(-1,2))>1
    assert 128*F(3,2)*ehi(-256,360)<1
    assert ehi(2)<8 and 2*ehi(2)<16
    assert F(1,10**6)+F(2,196)<F(1,80)
    assert F(1,24)-F(1,80)-F(32,10**18)>F(1,40)
    assert F(5,10**9)+F(32,1000)+F(1,4)<F(1,2)
    assert F(1,2*40*16*6)==F(1,7680)
    base=400*48*9*4*8**3
    line=1920*48*9*4*8**3
    analytic=2*7680*48*9*4*8**3
    assert (base,line,analytic)==(353894400,1698693120,13589544960)
    assert F(1,base)>F('2.82e-9') and F(1,base)>9000*F(300,10**15)
    H=10**17
    lower=F(1,analytic)-F(1,7680*H)-F(2,H**2)
    upper=F(300,H)
    assert lower>F('7e-11') and upper==F('3e-15') and lower>23000*upper
    print("Denominators for the plane, smooth line and analytic line",base,line,analytic)
    print(f"Analytic trap at H=10^17, conservative lower bound {float(lower):.11g}, ramp upper bound {float(upper):.11g}")
    print("All finite-cost scale inequalities passed")


def trees():
    print("\nIII. Infinite switching")
    # Smooth-step slope. Endpoint-side bound maxima for r>=4
    # use r^2 exp(-r) and exp(-r) decreasing.
    assert (16+F(16,9))/4<5
    assert (16+F(16,9))*ehi(F(-8,3))<5
    assert F(1415,1000)**2>2
    assert 96+5*ehi(F(7075,1000))<7000
    assert elo(-7)>F(4,100000)
    e=F(1,6200)
    r=1000
    T=F(1,1000)
    assert 96*T+2*ehi(-200,250)+5*((r+8)*T+7)+F('.02')<F(1,10)*r
    assert 5*T<F(1,10)
    assert 9*(1-e)-610*(1+F(3,r))*e-F(50,r)-1-F('.02')>3
    assert F('4.3')-F('4.05')==F(1,4)
    assert F('4.3')-F('4.5')==F('-.2')
    assert (F('4.3')-6)/2==F('-.85')
    assert 12*2*F(5,4)<36
    # (2^(2-2n^2)) * (100^n+3) eventually below one, with decreasing ratio.
    for n in range(4,100):
        assert 100**n+3 < 2**(2*n*n-2)
        assert F(100,2**(4*n+2))<1
    # Explicit illustrations of interval fit and domination of the
    # Gaussian survival exponent for benchmark finite variations and lengths.
    for V,length in [(1,F(1,1000)),(10**12,F(1,10**9)),(10**80,F(1,10**80))]:
        n=4
        while 10*(1+V*9**n)>length*100**n:
            n+=1
        m=2*n
        while F(100**n,4)<100*((12*m+1)**2+(10**11+12*m+4)**2):
            n+=1
            m=2*n
        assert 100**n+3<2**(2*n*n-2)
        print(f"illustration only, V=10^{len(str(V))-1}, length=10^-{len(str(length.denominator))-1}, sufficient scale n={n} for the two displayed comparisons")
    # (15)-(19) in infinite-switching proof.
    assert ehi(10)<24000 and ehi(8)<3000 and ehi(6)<500
    assert ehi(36*T)<2 and F(22,7)*T<F('.06')**2
    assert 72**2*T<6 and 10**2*T<6
    i0=24000*(5*(2+36*3000)+10)
    assert i0<14*10**9
    k0=14*10**9
    neg=k0*2*(1+8*72*F('.06')*500)*(F('4.5')+2*F('.24'))
    assert neg<3*10**15
    f0=24000*(6+3*24000)
    extra=24000+500*(1+8*10*F('.06')*500)
    grad=700**2*T*3*(16+144000+4*16*T)
    total=k0+neg+2*f0+extra+grad+1
    assert total<10**16
    assert 10**22*T/(4*(1+T))-10**16>10**18
    print(f"Affirmative-drive allowances <= {float(total):.12g}, guarded by 10^16")
    # Exact Cantor mesh and profile checks at finite depth.
    for depth in range(1,7):
        codes=[]
        for bits in itertools.product([0,1],repeat=2*depth):
            z=1+sum(F(2*b,3**(i+1)) for i,b in enumerate(bits))
            codes.append(z)
            assert 1<=z<=2
            for n in range(1,depth+1):
                ls=bits[2*n-2::2]
                rho=sum(F(c,2**(j*j)) for j,c in enumerate(ls,start=n))
                assert (rho>0)==any(ls) and rho<=F(2,2**(n*n))
        assert min(y-x for x,y in zip(codes,codes[1:]))>=F(1,9**depth)
        assert sum(F(2,9**r) for r in range(depth+1,depth+25))<F(1,4*9**depth)
    print("All prefix patterns to depth six passed, including codes missing every later marker")
    # Endpoint harmonic identity, independently evaluate jump work vs
    # 1/2 plus exact off-center integral, using an exterior final center 1.
    with localcontext() as c:
        c.prec=58
        rgen=random.Random(676)
        for i in range(100):
            q=w=area=old=D(0)
            for _ in range(17):
                b=D(rgen.randrange(2))
                t=D(1)/D(17000)
                w+=((q-b)**2-(q-old)**2)/2
                old=b
                dec=(-t).exp()
                if not b:
                    area+=q*(1-dec)
                q=b+(q-b)*dec
            w+=((q-1)**2-(q-old)**2)/2
            assert abs(w-D('.5')-area)<D('1e-53')
    print("100 binary harmonic identities passed")




def smooth_search():
    print("\nIV. Smooth-arc search")
    p=F(73,72)
    assert F(35,36)*p==F(2555,2592)<1
    assert 33*12+2+2+1+1+2<500
    assert 1+4*ehi(1)<13
    assert 8/elo(2)<2
    # On the translating unit harmonic trap, T=1, mean equilibrium start 0.
    # Degree-1 Bernstein coefficients a and b, including both exterior jumps.
    # W = .5(1-m_T)^2 + integral(m'(t)^2).
    # m' = c + (a-c) exp(-t), c=b-a, m_T=a-(a-c)*exp(-1).
    # For this trap the log ratio has law N(W,2W), so optimizing
    # S_gamma=(1-exp(-gamma*(1-gamma)*W))/gamma is strictly order preserving.
    # Use rational intervals in r=exp(-1); the quadratic terms cancel exactly.
    rl,rh=exp_bounds(-1,22)
    rows=[]
    for i in range(61):
        for j in range(61):
            a=F(i,60)
            b=F(j,60)
            c=b-a
            def w(r):
                k=a-c
                return ((1-a+k*r)**2)/2+c*c+2*c*k*(1-r)+k*k*(1-r*r)/2
            endpoints=(w(rl),w(rh))
            rows.append((min(endpoints),max(endpoints),a,b))
    rows.sort()
    lo,hi,a,b=rows[0]
    assert lo==hi==F(1,3)
    assert (a,b)==(F(1,3),F(2,3)) and min(x[0] for x in rows[1:])>hi
    print(f"Unit harmonic benchmark: {len(rows):,} feasible lines, unique grid minimizer {a} to {b}, W={lo}")
    # Independent all-protocol lower bound from Cauchy: W >= .5(1-q)^2 + q^2
    # = 1/3 + 1.5(q-1/3)^2. Also test softened sandwich for the selected drive.
    for power in (1,2,4,8,12):
        gamma=F(1,2**power)
        l,h=exp_bounds(-gamma*(1-gamma)*lo,24)
        sl,su=(1-h)/gamma,(1-l)/gamma
        second=lo**2+2*lo
        assert 0<sl<=su<=lo<=sl+(second+2)*gamma
        print(f"gamma 1/{2**power}, softened work ~ {float(sl):.12f}, true work 1/3 in enclosure")


def uniform_rows():
    # Exactly integrate the single resolution j=log2(number of steps).
    # Each jump has size delta_j and h_j <= 1/N, so I_j = 1/2.
    # Use multiples of 6 to keep N^(1/6) rational.
    H=10**17
    for j in range(0,67,6):
        count=2**j
        Hj=F(1,H*8**(j+1))
        assert Hj<=F(1,count)
        ij=F(1,count)/Hj**2*count*Hj**2/2
        assert ij==F(1,2)
        delta=F(1,7680*H)+F(2,H*H)
        lower=ij*2**(j//6)/(2*7680*48*9)-delta
        assert lower==F(2**(j//6),13271040)-delta
        # Decimal conversion is intentionally rounded down to 15 decimal places.
        floor_val=(lower*10**15).__floor__()
        yield [j,str(count),f"{floor_val//10**15}.{floor_val%10**15:015d}",str(lower)]


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--csv',type=Path,help="Write analytic lower bounds for uniform meshes")
    params=p.parse_args()
    ramp()
    gap()
    trees()
    smooth_search()
    data=list(uniform_rows())
    if params.csv is not None:
        with params.csv.open("w",encoding="utf-8",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(["log2_holds","holds","work_floor_rounded_down","exact_rational_floor"])
            w.writerows(data)
    print("\nUniform meshes of the fixed analytic family, certified arithmetic conditional on the analytic inequalities")
    for row in data:
        print(f"2^{row[0]:2} holds, lower bound {row[2]}")
    print("\nPASS. Finite tests and arithmetic only. No stochastic proof, asymptotic result or priority claim has been verified by this script.")


if __name__=='__main__':
    main()

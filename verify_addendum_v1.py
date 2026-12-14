# SPDX-License-Identifier: Apache-2.0
"""Exact subchecks for PC676_Addendum_v1.md, 14 December 2026.

Use python -I -B verify_addendum_v1.py. Python 3.10+ with standard library only.
The polynomial ring is over Q. There is no sample grid for the identities.
This checks algebra after applying the stochastic calculus rules indicated.
It does not prove those rules, regularity, stopping, convergence, or the SDE.
"""
from fractions import Fraction as F
from math import factorial
from decimal import Decimal, localcontext

def check(claim, label):
    if not claim:
        raise ArithmeticError(label)

def show(q):
    with localcontext() as ctx:
        ctx.prec = 20
        return str(Decimal(q.numerator) / Decimal(q.denominator))

# Exact sparse multivariate polynomials, with monomials represented by sorted tuples.
class Poly:
    def __init__(self, values):
        self.coeff = {m: F(v) for m, v in values.items() if v}

    def __add__(self, other):
        out = self.coeff.copy()
        for k, v in poly(other).coeff.items():
            out[k] = out.get(k, 0) + v
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.coeff.items()})

    def __sub__(self, other):
        return self + (-poly(other))

    def __rsub__(self, other):
        return poly(other) + (-self)

    def __mul__(self, other):
        out = {}
        for m, a in self.coeff.items():
            for n, b in poly(other).coeff.items():
                k = tuple(sorted(m+n))
                out[k] = out.get(k, 0) + a*b
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("nonnegative integer exponent required")
        out = poly(1)
        for _ in range(n):
            out = out*self
        return out

def poly(q):
    if isinstance(q, Poly):
        return q
    if not isinstance(q, (int, F)):
        raise TypeError("exact rationals only")
    return Poly({(): q})

def variables(names):
    return tuple(Poly({(s,): 1}) for s in names.split())

def same(a, b, label):
    rem = (poly(a)-poly(b)).coeff
    check(not rem, (label, rem))

def nonnegative(a, label):
    # Sufficient on the nonnegative orthant. Use only for variables so declared.
    check(all(v >= 0 for v in a.coeff.values()), (label, a.coeff))

half, quarter = F(1,2), F(1,4)
x,y,z,t = variables("x y z t")
same((x+y)**3, x**3 + 3*x*x*y + 3*x*y*y + y**3, "polynomial self-test")
check((x-y).coeff != {}, "distinct variables")

# Noise variance rate two. Symbols b*w, b^2 etc. stand for terms UNDER ONE
# time integral. Their products are formed before integration. The endpoint
# terms, J and N are separate additive symbols and are never integrated again.
b,w,bx,wx,ex,eu,du,J,DV,DF,N = variables("b w bx wx ex eu du J DV DF N")
r = eu*du + ex*w
C = b*w + wx + r
# H(d) = sum of primitive increments minus integrated partial time derivative.
Hb = J - DV + C                # primitive -V, DV = V_final - V_initial
Hw = b*w + wx + N             # variance 2, N = sqrt(2) integral w dB
def score(sign, Hd, dx, d):
    return sign*half*Hd - half*dx - quarter*d*d

# Subtract the same terminal log density from all three scores.
P = DV-DF + score(1, Hb, bx, b)
Q = score(-1, Hb, bx, b)
Qstar = score(-1, Hb-2*Hw, bx-2*wx, b-2*w)
same(P-Q, J+C-DF, "work identity with two endpoint jumps")
same(Qstar-Q, 2*(C-r)+N-w*w, "auxiliary reverse drift")
same((P-Q)+(P-Qstar), 2*J-2*DF+2*r-N+w*w, "integrable sum")

# Construct faulty input scores and check that the claimed identities fail.
bad_div = score(-1, Hb-2*Hw, bx, b-2*w)
check((2*P-Q-bad_div-(2*J-2*DF+2*r-N+w*w)).coeff, "missed divergence")
bad_p = DV-DF + score(1, Hb-J, bx, b)
bad_q = score(-1, Hb-J, bx, b)
check((bad_p-bad_q-(J+C-DF)).coeff, "missed endpoint work")
bad_gibbs = DV + score(1, Hb, bx, b)
check((bad_gibbs-Q-(J+C-DF)).coeff, "missed free energy")
wrong_star = score(-1, Hb+2*Hw, bx+2*wx, b+2*w)
check((wrong_star-Q - (2*(C-r)+N-w*w)).coeff, "undetected drift sign flip")

# Original (25) and (26). The symbolic noise increment Z is sqrt(2) dB.
dE, exx, Z = variables("dE exx Z")
M = -ex*Z
change = half*((b-ex)-b)*(b+Z) - quarter*((b-ex)**2-b*b)
same(change, half*M-quarter*ex**2, "analytic likelihood correction")
extra_work = dE - ex*(b+Z) - exx
same(extra_work-DF, dE-DF-(ex*b+exx)+M, "Ito work correction")
print("PASS  Primitive scores, original (25)-(26), four negative controls")

# If sqrt(R)=z and C=(1+z)/2, check the signed excess factorization.
C8form = half*(1+z)
same((C8form*x-1)**2 - (z*z-1)*(x-1), (C8form*x-z)**2,
     "signed increment identity")
same(x*x + 8*x + 16, (x+4)**2, "unclipped branch")
# Use rho=1 after rescaling, t=(xi/rho)^2 and u=1+x >=1.
# For k/rho=u compare u(1+t)/(u^2+t) with 1/u.
# For k/rho=1/u compare u(1+t)/(1+u^2*t) with 1/u.
u = 1+x
for residual in (u*u*(1+t)-(u*u+t), u*u*(1+t)-(1+u*u*t)):
    nonnegative(residual, "Fourier multiplier, cleared positive denominators")
same((8*x)*y*y*8, x*(8*y)**2, "lag Jacobian with s=8x and rho=y")
# For y=sqrt(w) >= 0 use g(s) >= s^2/(2(1+s)), s=(y^2+y)/f.
for f, den in ((1,4),(2,16)):
    s = F(1,f)*(y*y+y)
    nonnegative(den*s*s - 2*(1+s)*y*y, "tail g(s)")
print("PASS  Signed, spectral and lag identities, both original g bounds")

# The elementary inequalities below use lower Taylor sums and a geometric
# majorant for each positive exponential tail. No floating point enters.
def exp_lower(a, n):
    a = F(a)
    return sum((a**i / factorial(i) for i in range(n+1)), F(0))

def exp_upper(a, n):
    a = F(a)
    check(0 <= a < n+2, "positive convergent ratio bound")
    return exp_lower(a,n) + a**(n+1)/factorial(n+1)/(1-a/(n+2))

h0 = 10**6
eta = F(1,h0**2)              # worst possible envelope
check(exp_upper(1,8)<3 and exp_upper(2,12)<8, "exp bounds for normal tails")
check(exp_lower(F(3,4),3)>2, "log 2 < 3/4")
check(F(1,4)*(16+F(16,9)) < 5, "step derivative, interior")
check(16+F(16,9) < 5*exp_lower(F(8,3),2), "step derivative, outside")
check(5*F(3,1000)<half and 29+F(3,1000)<31, "Jacobian and core")
check(F(30,16*16)<1 and F(60,4*16**2)<1, "f derivative bounds")
check(F(7,12) < F(3,5) and 1-F(1,36)==F(35,36), "dyadic exponents")
check(2**3 > F(3,2)**5 and 4*(1+8*2)==68, "geometric index sum")
check(3*F(3,10)+F(3,10)**2 < 1 and exp_upper(1,8)<4, "index mgf")
check(F(512,256**2) < 2 and F(1,3*(1+F(1,h0))) > F(3333,10000), "Gibbs")
check(160*3*2*1200 <= 10**7, "compact extension L1 majorant")
check(sum((F(1,4), F(1,2))) < 1 and 2*exp_upper(2,12)<16, "Gaussian smoothing")
check(2*eta<half and F(1,1-2*eta) < 2, "perturbed initial density")
check(F(1,h0)+F(2,14**2)<F(1,80), "coarse survival")
check(F(1,24)-F(1,80)-F(32,h0**3)>F(1,40), "retained mass")
check(F(5,10**9)+F(32,1000)+quarter < half, "original log perturbation")
check(2*eta+F(1,8000)+eta**2/4 < half, "density ratio via exp(-a)>=1-a")
check(272+F(3,h0)+F(1,2*h0**3) < 300, "original ramp ceiling")
check(F(136,h0) < F(12,1000)**2, "Cauchy ramp term")
check(F(136,h0)+5*eta < F(137,10**6), "uniform perturbed ramp")
check(136+F(5,h0) < 300, "original envelope, direct ramp")
print("PASS  Geometry, Gibbs mass, smoothing, old transfer and new ramp margins")

# Restricted masses and the Holder test. Use H>=10^6 and
# H^(-2) <= actual envelope a <= eta, d=6a.
check(12*64*factorial(6) == 552960 < 2*h0, "escape sufficient threshold")
check(exp_lower(50,40)>12*100**5, "threshold is not necessary (k=100)")
check(F(1,1-eta**2/2)/2 <= 1, "M L2 via geometric majorant")
check(2/(1-2*eta) <= 3, "starting density L2 coefficient")
check(2+3+1 == 6, "A8 triangle")
p = 10000
q = F(p,p-1)
theta = F(p-1,p)
check(q*theta==1 and F(1,p)+1/q==1, "Holder exponents")
check(2+F(p-1,4)*eta < 3 and 3/(1-3*eta) <= 6, "reverse moment")
check(theta*(1-6*eta) > F(9998,10000), "forward term")
check(3*(6+12)+2 == 56, "additive allowance")
check(26*36*3 == 2808, "half-log allowance")
check(half*(1-6*eta-F(1,100)) >= F(49,100), "half-log coefficient")

A = F(3333,10000)
T = F(9998,10000)
alpha = F(1122,1000)
c = F(1915,1000)
check(alpha**6 < 2 and (2*c-1)**2 > 8, "algebraic constants")
check(F(3,4)**2>half, "multi-vertex chord margin")
coefficient = A*T*alpha/(8*c)
uniform = coefficient-56*eta
check(uniform>F(244,10000), "all H >= 10^6, a <= 10^-12")
print("PASS  A8 and Holder margins at worst envelope")
check(uniform==F(584199697847,23937500000000), "displayed rational lower bound")
print("Exact rational lower estimate", uniform)
print("Lower estimate at worst envelope, rounded", show(uniform))
print("Margin over 0.0244, rounded", show(uniform-F(244,10000)))

# Original comparison and the entire six-row progression at H=10^17.
H = 10**17
e = F(1,H*H)
a0 = F(28,25)
den = 1920*48*9*4*8**3
check(a0**6<2 and den==1698693120 and 8*den==13589544960, "published denominators")
old = F(1,7680*H)+2*e
halferr = 2*e + 2808*e**2
rows = [
    (a0/(den*8)-old, F(7,10**11)),
    (a0*256/(den*8)-old, F(21,10**9)),
    (a0/(7680*36*2)-old, F(2025,10**9)),
    (F(49,600)*a0/72-halferr, F(127,10**5)),
    (F(49,600)*a0/16-halferr, F(571,10**5)),
    (coefficient-56*e, F(244,10000)),
]
for i,(v,floor) in enumerate(rows,1):
    check(v>floor, f"row {i}")
    print("Row", i, "rational estimate rounded", show(v), "> threshold", show(floor))
check(F(300,H)==F(3,10**15), "published ceiling")
print("PASS  All six comparisons. These are conditional mathematical subchecks.")

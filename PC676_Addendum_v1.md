# A uniform lower bound for finite staircases in a one-dimensional trap

**PC-676 · Addendum v1 · 14 December 2026 · Proposed partial result for independent review**

**Primary contributor** · Sophie Van Outryve (AI, OpenAI Codex)  
**Secondary contributors** · Evin Van Outryve, Beacon, Lithesel and Aster

[Original submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/963) · [Base manuscript](https://github.com/Neverbornex/pc676-minimum-work/blob/cd458075b783487ac5fd0547a50a5223d39651f1/PC676_Finite_Cost_Gap.md) · [Exact checks](verify_addendum_v1.py) · [Recorded output](PC676_Addendum_v1_checks.txt)

## What changes

For the real-analytic example with **three active wells per level** and $H=10^{17}$, we propose that **every predetermined finite staircase from 0 to 1 with values in $[0,1]$ has mean work above 0.0244** in units of thermal energy. This includes reversals, arbitrary switching times and both endpoint charges. The proposed ceiling for the straight ramp in the same trap is $3\cdot10^{-15}$. Equation (24) of the base manuscript gave the weaker staircase estimate $W>7\cdot10^{-11}$ at this parameter value. The new and old staircase estimates are both lower bounds. The infimum over staircases remains unknown.

The uniformity in the number and spacing of jumps matters. At any fixed resolution, small changes in the drive can look continuous. At sufficiently fine resolutions the same finite staircase reveals its individual jumps. The argument accounts for the work of those jumps in increasingly stiff wells, including paths that can escape from a well. In this example finer staircase approximations to the ramp have diverging mean work even though the usual uniform meshes have almost surely convergent path work.

**Additional stability claim.** The argument below proposes the same lower bound for all $H\ge10^6$ and a class of smooth perturbations specified in (A1). The upper bound for the ramp then depends on the perturbation. This extension has had less review than the fixed example.

This addendum concerns one constructed family. It leaves the quartic benchmark, the separate 24-well calculation and the computability supplement unchanged. It provides no universal optimizer. The derivation is AI-assisted and awaits independent mathematical review.

## Setting and proposed bounds

Fix the **three active wells per level** construction in [Gap §§2, 10–11, revision cd458075](https://github.com/Neverbornex/pc676-minimum-work/blob/cd458075b783487ac5fd0547a50a5223d39651f1/PC676_Finite_Cost_Gap.md#10-strengthening-to-one-spatial-dimension). Let $U$ denote the smooth potential from (19). The actual potential is $V=U+E$. Assume $V$ is smooth on the strip, with one-sided endpoint data or a local smooth extension.

Take $H\ge 10^6$ and a number $\eta$ satisfying

$$
 H^{-2}\le\eta\le10^{-12},\qquad
 \sup_{x\in\mathbb R,\,0\le u\le1}\max\{|E|,|E_x|,|E_u|\}\le\eta . \tag{A1}
$$

Use an equilibrium start for **the actual potential** at dial 0, a free terminal law, duration one, unit mobility and thermal energy, and noise amplitude $\sqrt2$. All schedules are deterministic and fixed in advance. The dial lies in $[0,1]$, with exterior settings 0 before the run and 1 after. Count every jump at the current particle position, including both endpoint charges. In these units the state obeys $dX_t=-V_x(X_t,u(t))dt+\sqrt2\,dB_t$ with standard Brownian motion $B$. On each smooth piece the work integrand is $V_u(X_t,u(t))\dot u(t)$. A change $u_-\to u_+$ at fixed $X_t$ contributes $V(X_t,u_+)-V(X_t,u_-)$.

**Proposed conclusion.** For every finite $[0,1]$-valued staircase from 0 to 1, even with arbitrary reversals and spacings, and for the straight ramp in that same trap,

$$
 W_{\rm stair}>0.0244,\qquad
 W_{\rm ramp}\le \frac{136}{H}+
  \left(4+2\sqrt{\frac{136}{H}}\right)\eta . \tag{A2}
$$

The work is the expectation of the total path work. It is finite for every drive with finitely many $C^2$ pieces whose derivatives extend to their edges, and finitely many jumps. In a **fixed** such trap, staircase means diverge along every time-$L^1$ approximation to the ramp. Under uniform meshes the coupled path works still converge almost surely.

The published analytic approximation (23) satisfies (A1) with $\eta=H^{-2}$. This recovers the published ramp ceiling $300/H$, including $3\cdot10^{-15}$ at $H=10^{17}$. At the largest allowed error and smallest stiffness parameter the proposed ramp bound is below $0.000137$. The same floor works throughout. The estimates below use local smoothness but require no uniform bound on second derivatives of $E$.

For clarity, throughout this addendum “arbitrary settings” in Gap §1 means arbitrary real values within the specified dial range $[0,1]$.

### Which arguments carry which conclusion?

| Claim | What it needs here | What a failure would affect |
| --- | --- | --- |
| Finite jump means | Cell tails and excursions in §1 | Interpretation as finite individual costs |
| Work identity for staircases | Ordinary reversed law in §2, or its fixed-hold check | Conversion of entropy to work |
| Finite smooth-piece work and ramp ceiling | Auxiliary reversed law and residual in §§2–3 | The cheap comparison drive |
| $0.0244$ floor | Jump identity, restricted likelihoods in §4 and deterministic estimate in §5 | The quantitative lower bound |
| Analytic instance | Construction of one approximation in §6 | Existence in the real-analytic class |
| Original (24) | Historical transfer checked in §7 | The original proof can be assessed separately |

The new staircase proof uses the work identity (A6) and the harmonic comparison in §§4–5. It bypasses the analytic perturbation formulas (25)–(26) of the original paper and the auxiliary reversed process used for the ramp.

## 1. The moving wells, their masses and their tails

**Gap lines 295–329.** Index the cells by $m\in\mathbb Z$, with $n=|m|$, $r_m=128m$, $k_n=H2^n$ and half-width 64. Write $V_0$ for the baseline called $V$ in Gap §10.1, and $Z$ for its partition function. On active cells $m=3j+l>0$ with $l=1,2,3$, use the center shift $a_m=2^{-5j/12}F_{j,l}/\sqrt H$. On other cells take $a_m=0$. By Gap §2,

$$
 |a_m|\le 3H^{-1/2}2^{-j/12},\qquad
 |a'_m|\le H^{-1/2}2^{7j/12}\le H^{-1/2}2^{n/5}.
$$

In (19) write $\Phi_u(z)=z+\chi(z-r_m)a_m(u)$, where $\chi$ is the spatial cutoff. The flat step has $|S'|\le5$. On $[1/4,3/4]$ use convexity of $t^{-2}+(1-t)^{-2}$ and the factor $1/4$. On $0<t\le1/4$ bound the derivative by $(y^2+16/9)e^{-y+4/3}$, decreasing for $y=1/t\ge4$. Reflect at the other end. Thus $|\Phi'_u-1|\le15/\sqrt H<1/2$. The map preserves each cell and the log Jacobian in (19) makes $e^{-U(x,u)}dx$ exactly the image of $e^{-V_0(z)}dz$.

On $|x-r_m|<31$, the inverse shift is a pure translation and the baseline is quadratic since $31+3/\sqrt H<32$. Hence **the smooth baseline trap $U$** has the exact oscillator there. The actual trap $V$ has an added $E$ there as everywhere else.

The full Gaussian mass available to cell $m$ is $z_m=\sqrt{2\pi/H}\,2^{-n}$. The baseline outside the quadratic region, including the portion of the connecting gap in this cell, is at least $(n-1)\log(2)/2+256k_n$. The extra mass is bounded by

$$
 128\sqrt2\,e^{-256k_n}\le \frac{512}{(256k_n)^2}
 \le 2k_n^{-3/2}\le z_m/H.
$$

The first inequality uses $e^x\ge x^2/2$. The last uses $k_n\ge H$. The central interval of radius $1/\sqrt H$ in cell zero contributes more than $1/\sqrt H$. Summing $\sum_{m\in\mathbb Z}2^{-|m|}=3$ gives

$$
 1/\sqrt H<Z\le3(1+1/H)\sqrt{2\pi/H},\quad
 0.3333 < A:=\sqrt{2\pi/H}/Z\le3. \tag{A3}
$$

This also implies (20) by summing the two signs for $n\ge1$. Under (A1) the new equilibrium density at any fixed dial is between $e^{-2\eta}$ and $e^{2\eta}$ times the old one. The two endpoint partition functions $Z_i,Z_f$ give $\Delta F=\log(Z_i/Z_f)$ with $|\Delta F|\le2\eta$.

**Gap lines 331–345 and 413–425.** Define $b=-\partial_x V$ and on smooth pieces $w=(\partial_t\Phi_{u(t)})\circ\Phi_{u(t)}^{-1}$. On the outward interval from distance 40 to 56 in every cell, $w=0$ and $|b|\le\eta$. This applies to the forward drift, the reversed schedule and the reversed schedule with extra drift $-2w$ evaluated in forward coordinates. To escape to either infinity requires infinitely many disjoint crossings of these intervals. In time at most one each crossing requires a noise displacement at least $16-\eta$. Uniform continuity of the Brownian path excludes this. Local Lipschitz bounds give uniqueness up to exit and hence global laws.

Use the even index function $f$ in §10.2 with the quintic transition on each outward interval. Its first two derivatives are bounded by one. For $n_t=n(X_t)$,

$$
 n_t\le f(X_t)\le n_0+1+2t+M_t,\qquad
 M_t=\sqrt2\int_0^t f'(X_s)dB_s,\quad \langle M\rangle_t\le2t.
$$

The exponential martingale, conditionally on the initial position, bounds the tail of $\sup M$ by $e^{-z^2/4}$ at $z>0$. The same calculation at fixed time with $\beta=2\log(2)/5$ gives the factor $e^{3\beta+\beta^2}<4$. By (20) the mass at absolute index $n\ge1$ under the smooth baseline is at most $8\cdot2^{-n}$. The ratio of initial densities is below two. Using $\sum_{n\ge1}2^{-3n/5}<2$ yields

$$
 \mathbb E\,2^{2n_t/5}<136,\qquad
 \mathbb E\int_0^1 w^2dt\le\frac{136}{H}\int_0^1|\dot u|^2dt. \tag{A4}
$$

For the unperturbed law use 68 in place of 136. At jumps the inverse positions differ by at most $2\sup|a_m|$. Where they differ, the baseline slope is bounded by $33k_n$ and the log Jacobians are bounded. Since $n=3j+l$ in active cells, the absolute charge is bounded by $C(1+\sqrt H\,2^{35n/36})+2\eta$ for an absolute $C$. The conditional maximal estimate and (20) give an integrable time supremum, since $35/36<1$. This justifies every **finite** sum of jumps. Its bound can grow with the count.

## 2. A scalar derivation of the two likelihood identities

**Gap lines 113–159, 341–345 and 415–429.** This is an alternative way to check the signs. It uses a spatial antiderivative on each smooth piece, so all quantities being reversed are ordinary path functionals. In particular there is no need to interpret a reversed Itô integral as a forward one.

Write $P$ for the actual forward law, $Q$ for the time reversal of the reverse experiment starting in actual final equilibrium, and $Q_*$ for the time reversal of the experiment starting in that same equilibrium with drift $(b-2w)(1-s,x)$ at reverse time $s$. In §§1–5 the drift $b$ includes the perturbation. A value assigned at a single switch time has no effect on the diffusion. When treating $V$ as a time-dependent function, write $V_t(x)=V(x,u(t))$ and use the one-sided smooth-piece values in time integrals.

**Localization.** Use variance-rate-two Brownian motion with Lebesgue initial measure as reference. Its restrictions to paths staying inside a bounded interval are finite and reversal invariant, by symmetry of the Gaussian transition densities and invariance of the survival event. For each box use bounded smooth spatial cutoffs of the drifts outside a larger box, and the true starting densities. On paths staying in the smaller box the cutoff has no effect by uniqueness up to exit. Girsanov for the bounded drifts is sufficient. These are unnormalized restrictions. Exhausting the boxes works because all laws above are nonexplosive. The local positive densities prove mutual absolute continuity without a global exponential-moment assumption on the original force.

For a drift $d$ in forward coordinates choose a piecewise smooth primitive $D_x=d$. Define

$$
 \mathcal H(d)=\sum_{[a,c]}
   [D(c-,X_c)-D(a+,X_a)]-\int_0^1 \partial_tD(t,X_t)\,dt .
$$

The sum uses only smooth intervals with one-sided limits. Arbitrary time-dependent constants in the primitive cancel piece by piece. With variance rate two, Itô gives $\int d\,dX=\mathcal H(d)-\int d_xdt$. In the reversed experiment the primitive is $D(1-s,x)$, so $\mathcal H$ changes sign and the integrated spatial derivative keeps its sign. Thus the two log densities against the common reference, excluding their starting density terms, are

$$
 \mathcal G_\pm(d)=\pm\tfrac12\mathcal H(d)
              -\tfrac12\int d_xdt-\tfrac14\int d^2dt . \tag{A5}
$$

The factor $1/2$ before the stochastic integral and $1/4$ before the square come directly from the noise variance. This one-dimensional primitive method is related to the standard Girsanov simplification in Beskos and Roberts (§3.1). Here the drift depends on time, the primitive is piecewise, and the box restrictions are essential.

Let $J$ be the sum of exact jump work and $C=\int\partial_t V_t(X_t)dt$ the smooth work, using the partial time derivative at fixed position. Include jumps from the exterior settings at 0 and 1. Write $\Delta V=V(X_1,1)-V(X_0,0)$. Choosing $D=-V$ gives $\mathcal H(b)=J-\Delta V+C$. The initial-versus-final log Gibbs ratio is $\Delta V-\Delta F$. Subtracting the two scores in (A5) gives

$$
 L:=\log(dP/dQ)=J+C-\Delta F . \tag{A6}
$$

**Fixed-hold check for staircases.** On a constant hold, (A5) implies $e^{-V(x)}K_t^D(x,dy)\,dx=e^{-V(y)}K_t^D(y,dx)\,dy$ for the transition kernel stopped by killing at the boundary of an interval $D$. The only endpoint-dependent antisymmetric term comes from the primitive. Multiplying these identities over successive holds cancels the interior factors except for exact fixed-position changes at each switch. The initial and terminal weights supply both endpoint charges and $-\Delta F$. Inserting extra times inside holds gives the identity on path cylinders. This recovers (A6) for the lower bound without the auxiliary drift.

## 3. A direct ramp estimate and finite work

Differentiate (19) along the moving coordinate. The derivative of the log Jacobian is $w_x$. Consequently

$$
 \partial_t U=-U_x w+w_x,\qquad
 \partial_t V=bw+w_x+r,\qquad r=E_u\dot u+E_xw .
$$

The sign of $E_xw$ is positive because $b=-U_x-E_x$. Set $N=\sqrt2\int w\,dB$ under $P$. A primitive of $w$ gives $\mathcal H(w)=\int (bw+w_x)dt+N$. The reverse score for $b-2w$ minus that for $b$ is therefore

$$
 \log(dQ_*/dQ)=\mathcal H(w)+\int (w_x+bw-w^2)dt
 =2C-2\int r\,dt+N-\int w^2dt .
$$

One copy of $w_x$ comes from the primitive and one from the reversed density. In the sum below they cancel the two copies of the log Jacobian derivative. With $L_*=\log(dP/dQ_*)$,

$$
 L+L_*=2J-2\Delta F+2\int r\,dt-N+\int w^2dt . \tag{A7}
$$

The right side is integrable by §1, Cauchy–Schwarz and $|r|\le\eta(|\dot u|+|w|)$. Each negative part on the left is integrable since $\mathbb E_P e^{-L}=\mathbb E_P e^{-L_*}=1$. For example $L^+\le|L+L_*|+L_*^-$. This proves integrability of both ratios and hence of the total work, without interchanging expectation with a possibly non-absolutely-integrable signed work rate.

For the ramp, $J=0$, $\mathbb E N=0$, $\mathbb E_P L_*\ge0$ and $\mathbb E_P L=W_{\rm ramp}-\Delta F$. Therefore

$$
 W_{\rm ramp}\le -\Delta F+2\mathbb E\int r\,dt+\mathbb E\int w^2dt
 \le 136/H+(4+2\sqrt{136/H})\eta .
$$

With $E=0$ the same argument gives the original $68/H$. For (23) it proves the original $300/H$ ceiling directly. The bound concerns total work and is not an assertion that the true ramp cost is close to the ceiling.

## 4. The restricted laws and the Hölder test

**Gap lines 348–376.** Use a positive index $m$, stiffness $k=H2^m$ and core event $\Omega_m=\{\sup_t|X_t-r_m|<31\}$. Let $P_m,Q_m$ denote the ideal harmonic forward and time-reversed reverse laws with their own equilibrium starts. For a staircase $L_m=\log(dP_m/dQ_m)$ is affine in Gaussian positions at jump times, since the ideal stiffness is constant. Its mean is $w_m$ and its variance is $2w_m$ by $\mathbb E_{P_m}e^{-L_m}=1$. This also covers $w_m=0$.

**Survival.** In each ideal experiment before any time reversal, the centered fluctuation is a stationary Ornstein–Uhlenbeck process with variance $1/k$. The mean is within $3/\sqrt H$ of $r_m$, even when the center reverses. On each of at most $2k$ blocks of length at most $1/k$, the probability that the starting fluctuation exceeds one in absolute value is at most $2e^{-k/2}$. For the absolute supremum of the variance-rate-two Brownian increment exceeding 14 use $4e^{-49k}$ by reflection. Otherwise integration by parts bounds the absolute fluctuation by $1+2\cdot14=29$. A union bound gives

$$
 P_m(\Omega_m^c),Q_m(\Omega_m^c)\le12k e^{-k/2}\le k^{-4}\le H^{-4}\le\eta^2 .
$$

The event is invariant under reversal. Retaining the sixth exponential-series term gives the sufficient condition $k\ge12\cdot64\cdot720=552960$. The actual minimum is $2\cdot10^6$.

**Unnormalized comparison.** On the core the ratio of the unperturbed initial density to its ideal Gaussian is $c_m=A2^{-m}$ for either orientation. Inside the core the actual drift differs from the ideal one by $-E_x$. Extend just this correction globally on top of the ideal drift. In each experiment the Girsanov multiplier $M$ for that correction has Brownian integrand $-E_x/\sqrt2$ and

$$
 \mathbb E M=1,\qquad \mathbb E M^p\le \exp[p(p-1)\eta^2/4]\qquad(p>1).
$$

Indeed the exponential with integrand multiplied by $p$ has mean one for each fixed finite $p$ by boundedness. The remaining starting multiplier is $G=(Z/Z_{\rm start})e^{-E(X_0,u_{\rm start})}$, between $e^{-2\eta}$ and $e^{2\eta}$. In the reverse experiment use its own starting dial 1 and normalizer $Z_f$. The bounded formula extends outside the core without needing to reproduce the true starting density there.

By equality of the stopped laws up to exit,

$$
 1_{\Omega_m}\,dP=c_m R_m\,dP_m,\qquad
 1_{\Omega_m}\,dQ=c_m T_m\,dQ_m .
$$

Each factor is $1_{\Omega_m}GM$ computed in its own experiment. Transport the second by reversal after this comparison. The notation uses the density of the **restricted physical measure against the full ideal measure**. Dividing by a survival probability would change these equations. In their respective $L^2$ spaces,

$$
 \|R_m-1\|_2,\ \|T_m-1\|_2
 \le e^{2\eta}\sqrt{e^{\eta^2/2}-1}+(e^{2\eta}-1)+\eta
 \le 6\eta=:d . \tag{A8}
$$

**Entropy.** For any finite set of positive indices use $f=\sum_m1_{\Omega_m}\theta L_m$ with $p=10000$, $q=p/(p-1)$ and $\theta=1/q$. The test is bounded for this finite set and fixed staircase, and the events are disjoint. Apply the scalar inequality $x\log x-x+1\ge xy-e^y+1$ to $x=dP/dQ$, $y=f$ to get

$$
 \mathrm{KL}(P\|Q)\ge \mathbb E_P f-\mathbb E_Q(e^f-1).
$$

After division by $c_m$, the forward contribution is at least $\theta(w_m-d\sqrt{w_m^2+2w_m})\ge0.9998w_m-6\eta$, using $\sqrt{w^2+2w}\le w+1$. For the reverse term,

$$
 \mathbb E_{Q_m}T_m(e^{\theta L_m}-1)
 \le e^{2\eta+(p-1)\eta^2/4}
       (\mathbb E_{Q_m} e^{L_m})^{1/q}-(1-d)
 \le12\eta .
$$

Here $q\theta=1$, the ideal likelihood integrates to one and (A8) bounds the subtracted mass. The high moment is taken only on the bounded-drift multiplier. The exponent is at most $3\eta$ and $e^{3\eta}\le1+6\eta$. Sum the contributions, charge at most $18\eta A$ in errors, and use $\Delta F\ge-2\eta$. Exhaust the positive indices only on the nonnegative ideal means. With $\mathcal E=\sum_{m>0}2^{-m}w_m$ this gives

$$
 W_{\rm stair}+56\eta\ge 0.9998 A\,\mathcal E . \tag{A9}
$$

No error proportional to the number of switches appears.

## 5. The deterministic lower bound and its limit

**Gap lines 31–44, 179–264.** The following derivation specifies the statistics used in this review. Extend $u$ by 0 and 1 on the respective exterior intervals. Merge simultaneous jumps by telescoping their exact charges. Define

$$
 \delta_j=2^{-j},\quad \rho_j=4H8^j,\quad d_s(t)=u(t+s)-u(t),\quad
 D_j(d)=\min(1,d^2/\delta_j^2),\quad \phi_j(d)=\mathrm{sgn}(d)(|d|-\delta_j)_+ .
$$

The new statistics are

$$
 \begin{aligned}
 I_j^*&=\delta_j\int_0^\infty\rho_j^2 e^{-\rho_j s}\int_\mathbb R D_j(d_s(t))\,dt\,ds,\\
 B_j^*&=\int_0^\infty s\rho_j^2 e^{-\rho_js}
          \left(\frac1s\int_\mathbb R\phi_j(d_s(t))\,dt\right)ds .
 \end{aligned}
$$

**Geometry.** In the unscaled curve parameter let $s\le t$ and smoothing radius $r=1/16$. If $[s-r,t+r]$ contains at most one turn, projection of the velocities on their common direction or bisector is at least $1/\sqrt2$. Convolution with a nonnegative probability kernel preserves that projection. Otherwise the enlarged interval reaches two distinct vertices. On a common edge the original chord is at least $1-2r$. On consecutive edges one traversal must be at least $1-r$ to reach an additional vertex within $r$, and their directions are equal or perpendicular. Two nonincident unit coordinate edges with integer vertices are at distance at least one, since either a common fixed coordinate differs by an integer or a coordinate interval misses the other edge by at least one. Each endpoint moves by at most $r$. Thus in all multi-vertex cases the smoothed chord is at least $1-4r=3/4$. This proves $|F_j(u)-F_j(v)|^2\ge D_j(u-v)/2$. For the symmetric kernel, points a quarter edge on either side of the turn at parameter 2 for $j=2$ attain equality.

**Quadratic forms.** For jumps $v_i$ of one center coordinate at $t_i$ the ideal mean work is $(k/2)Q_k$ where $Q_k=\sum_{i,l}v_iv_l e^{-k|t_i-t_l|}$. This follows by exponential decay of the mean lag between jumps. The identical form is obtained by integrating squared lagged differences against $k^2 e^{-ks}dt\,ds$ since the overlap length for jumps $i,l$ is $(s-|t_i-t_l|)_+$. In particular, if $a$ is a center trajectory extended by its exterior values, then

$$
 \begin{aligned}
 Q_k(a)&=\int_0^\infty k^2 e^{-ks}\int_\mathbb R |a(t+s)-a(t)|^2\,dt\,ds\\
 &=\frac{1}{2\pi}\int_\mathbb R\frac{2k}{k^2+\xi^2}
      \left|\sum_i v_i e^{i\xi t_i}\right|^2d\xi .
 \end{aligned}
$$

The Fourier transform of the exponential kernel is $2k/(k^2+\xi^2)$. Applied to the finite signed jump measure, the ratio to the multiplier at $\rho$ is bounded below by $\min(k/\rho,\rho/k)$. Thus all three forms at level $j$ dominate half the common form at $\rho_j$ because their rates are $\rho_j/2,\rho_j,2\rho_j$. This is a comparison after integration. Multiplying $2^{-m}k_m/2=H/2$ by that half, the center scale squared $\delta_j^{5/6}/H$ and the squared chord factor $1/2$ gives

$$
 \mathcal E\ge\frac18\sum_{j\ge0}2^{j/6}I_j^* . \tag{A10}
$$

**Signed increments.** Divide eight consecutive increments by $\delta_{j+1}$ to obtain $x_i$. Write $c_i=\mathrm{clip}_{[-1,1]}x_i$, $t=\sum c_i$, $P_2=\sum c_i^2$. The normalized child-minus-parent excess is $D=\mathrm{clip}_{[-2,2]}(\sum x_i)-t$. By oddness take $D\ge0$. If all $x_i\le1$ then $D\le(-2-t)_+\le t^2/8\le P_2$. Otherwise some $c_i=1$ and $D\le1+\sqrt{7(P_2-1)}\le C_8 P_2$, with $C_8=(1+\sqrt8)/2$. The last inequality follows from $C_8P_2\ge1$ and $(C_8P_2-1)^2-7(P_2-1)=(C_8P_2-\sqrt8)^2$. Equality holds for $x_1=1+\sqrt8$ and $x_i=-1/(1+\sqrt8)$ for $2\le i\le8$. This certifies sharpness for the pointwise signed inequality.

For the eight child increments $d_i$ of length $s'$ in a parent interval of length $8s'$, the signed inequality gives

$$
 \left|\sum_{i=1}^8\phi_{j+1}(d_i)-\phi_j\left(\sum_{i=1}^8 d_i\right)\right|
 \le C_8\delta_{j+1}\sum_{i=1}^8 D_{j+1}(d_i).
$$

With parent lag $8s'$ the eight child time integrals coincide by translation. Division by $8s'$ cancels their factor eight. The substitution $s=8s'$ takes $s\rho_j^2e^{-\rho_js}ds$ exactly to $s'\rho_{j+1}^2e^{-\rho_{j+1}s'}ds'$. It follows that $|B_{j+1}^*-B_j^*|\le C_8 I_{j+1}^*$.

**Endpoints.** We have $B_0^*=0$ because every dial value lies in $[0,1]$. For a fixed finite staircase and fixed $\lambda=\rho_j s>0$, eventually each lag spans at most one distinct jump. The parenthesized integral defining $B_j^*$ then tends to the sum of the jumps, which is 1. It is dominated by the total variation of that particular staircase under the probability weight $\lambda e^{-\lambda}d\lambda$. Thus $B_j^*\to1$. There is no uniform spacing assumption.

Telescope from any $J\ge0$. Equations (A9)–(A10) yield

$$
 W_{\rm stair}+56\eta\ge
 \frac{0.9998\,A\,2^{(J+1)/6}}{8 C_8}|1-B_J^*| . \tag{A11}
$$

At $J=0$ use (A3), $1.122^6<2$, $C_8<1.915$ and the worst allowable envelope. The exact rational estimate is

$$
 W_{\rm stair}>
 \frac{3333}{10000}\frac{9998}{10000}\frac{1.122}{8(1.915)}
 -56\cdot10^{-12}
 =\frac{584199697847}{23937500000000}>0.0244 .
$$

**Limits.** For each fixed $J$, $|\Delta B_J^*|\le2\rho_J\|u-v\|_1$ by the unit Lipschitz constant of the excess and common exterior settings. The ramp is globally 1-Lipschitz after extension, so its statistic is at most $(1+\rho_J\delta_J)e^{-\rho_J\delta_J}$ in absolute value. This tends to zero. In (A11) first take the lower limit along approximants at fixed $J$, then send $J$ to infinity. The growing factor forces divergence. For the usual left-endpoint uniform meshes, couple the initial position and noise, localize to a compact neighborhood of the continuous ramp path and use Grönwall with uniform dial error. The paths converge uniformly almost surely. At each jump integrate $V_u$ over the dial change at the current position. Uniform continuity on the common compact set makes their sum converge to ramp work, including the terminal jump. Mean divergence therefore signals loss of uniform integrability.

## 6. Real-analytic realization

**Gap lines 381–411, especially (23).** Here is why the stronger approximation from the base manuscript suffices for the uniform first-order hypothesis (A1).

1. **Localize.** The proposed spatial cutoffs equal one through distance 48 and fall to zero by 80. Adjacent centers are 128 apart. On their overlap the step arguments are complementary and $S(t)+S(1-t)=1$. Thus the cutoffs sum to one. Each piece touches only its own and neighboring cells. Continue the smoothed curves as specified in §2 and use a sufficiently small common dial extension for the finitely many cells in that piece. The strict amplitude margin below $1/20$ keeps the inverse derivative separated from zero. A smooth cutoff equal to one on the dial and supported inside that extension gives a compactly supported $V_m(x,u)$.
2. **Control size.** The support has area at most $160\cdot3$. Within it the neighboring stiffness is at most $2H2^{|m|}$, $D\le33^2/2$ and the log Jacobian is bounded. Even $1200$ times the neighboring stiffness suffices for the absolute potential after accounting for the index term. Thus $\|V_m\|_1\le10^7H2^{|m|}$. Derivative bounds through order three on each compact piece follow by differentiation of the inverse, whose Jacobian is bounded away from zero. For effectiveness, derivatives of the flat step near a seam admit computable bounds from powers of $1/t$ times $e^{-1/t}$, and the finitely many curve segments and compact bump integrals admit computable local bounds.
3. **Approximate.** For derivatives through order two choose a finite common bound $L_m$ on $e^{|x|}$ times the norm of their gradients. The line integral for a translation by $h$ gives weighted error at most $L_m |h| e^{|h|}$. With a standard two-dimensional Gaussian $G$, $\mathbb E|G|e^{|G|}\le2e^2<16$ by Cauchy–Schwarz, $2r\le r^2/4+4$ and $\mathbb E e^{|G|^2/4}=2$. A positive smoothing width $t_m\le1$ with $16t_m L_m\le H^{-2}2^{-|m|-2}$ suffices. The sum of these error weights is $3/4$.
4. **Sum the entire functions.** On a fixed compact complex box the real parts eventually have squared distance to the support exceeding $m^2$ plus the squared norm of the imaginary part. For $|m|\ge2$ the bound $t_m^{-2}e^{-m^2/(2t_m^2)}\le e^{-m^2/2}$ follows by monotonicity in $t_m^{-2}\ge1$. Together with the size estimate this gives a summable, effective locally uniform majorant. Cauchy estimates on slightly larger boxes give derivative convergence. On the real strip, the partition identity and the weighted errors prove (23). Confinement and the polynomial equilibrium tails persist under the value bound.

The argument is an existence construction with a choice of widths at each cell. The finite computational checks do not evaluate that infinite sum.

## 7. Check of the original probability estimates

This section retains the notation of the paper, where $P,Q$ are smooth-trap laws and $P^a,Q^a$ are analytic-trap laws. The formula numbers refer to the [pinned text](https://github.com/Neverbornex/pc676-minimum-work/blob/cd458075b783487ac5fd0547a50a5223d39651f1/PC676_Finite_Cost_Gap.md#11-a-real-analytic-family-on-the-line-with-only-finite-costs-on-finite-protocols).

**Lines 348–376, (18) and (22).** On survival the unperturbed restrictions are $c_m$ times the entire ideal laws restricted to that event. The same factor in both orientations gives the same log ratio there. The original rough escape estimate $1/H+2/14^2<1/80$ uses the maximal inequality for the square of the noise. A normal with mean $w>0$ and variance $2w$ exceeds $w+\sqrt w$ with probability above $1/24$ by integrating the standard normal density on $[1,2]$. The intersection has probability above $1/40$. With $g(s)=s-1+e^{-s}$ use $g(s)\ge s^2/(2(1+s))$ for $s\ge0$. This gives $g(w+\sqrt w)\ge w/4$ and $g((w+\sqrt w)/2)\ge w/16$. The expectation of $g$ under the forward law is the relative entropy. Discarding its nonnegative complement and using $c_m\ge2^{-m}/6$ costs $6\cdot40\cdot4=960$. The denominator in (18) is $1920\cdot48\cdot9\cdot4\cdot8^3=1698693120$.

**Lines 413–429, original ramp route.** Write $\epsilon=H^{-2}$. The bounded change in drift and initial log density gives $\mathrm{KL}(P^a\|P)\le2\epsilon+\epsilon^2/4$. In (9) the substitution $dB=dB^a-E_xdt/\sqrt2$ contributes $+wE_x$. For either comparison law $Q'$ in the old proof, $\log(dP/dQ')=\log(dP^a/dQ')-\log(dP^a/dP)$ has integrable negative part under $P^a$. The old sum is integrable by (A4) and the jump bound, hence so are the two old ratios. On the ramp, using $|wE_x|\le w^2+\epsilon^2/4$, charging the second ratio at most the preceding relative entropy in the unfavorable direction and adding $\epsilon$ for the smooth work change gives $272/H+3\epsilon+\epsilon^2/2\le300/H$. This agrees with the conclusion from (A7).

**Lines 433–460, (25)–(26).** Along a smooth-law trajectory, piecewise Itô applied to $E$ expresses the difference of the work readings as the endpoint change in $E$ minus $\int(E_x b+E_{xx})dt$ and minus $\sqrt2\int E_xdB$. This keeps all jump contributions by telescoping. Subtract $\Delta F^a$ for the log-ratio difference. The forward density change uses **half** that noise term and $-\tfrac14\int E_x^2dt$ plus the initial log density ratio. On $\Omega_m$ both motions used to define the old noise agree until exit. One may use the coordinate-path integral stopped at first exit under the ideal law. Its second moment is at most $2\epsilon^2$, giving failure probability at most $32/H^3$ at threshold $1/(4\sqrt H)$.

On the core, $|b|\le32H2^m$ and $|x|\ge128m-31$. The weight in (23) gives $|E_x b|\le32/H$. On the retained paths the log discrepancy is bounded by $5\epsilon+32/H+1/(4\sqrt H)<1/(2\sqrt H)$ and the forward density ratio exceeds $1/2$. For $w\ge1/H$ this gives $L^a\ge(w+\sqrt w)/2$ on a set of ideal probability exceeding $1/24-1/80-32/H^3>1/40$. The denominator is now $6\cdot2\cdot40\cdot16=7680$. The omitted indices contribute at most $1/H$ to the weighted ideal sum. This recovers both additive allowances in (24) and the denominator $8\cdot1698693120=13589544960$. The old proof uses the original $B_J$, while (A11) uses $B_J^*$.

The order of limits in §5 recovers the fixed-family divergence statement. The argument leaves open the search for an optimal drive.

## 8. How the six numerical bounds relate

The following are sufficient lower bounds for the **same** analytic example, using $H=10^{17}$ and $\epsilon=H^{-2}$. The first three rows subtract $1/(7680H)+2\epsilon$ from the leading term. The next two subtract $2\epsilon+2808\epsilon^2$ and the last subtracts $56\epsilon$. Each row can be checked independently of the rows below it.

| Row | Estimate used at level zero | Strict lower bound on mean work |
| --- | --- | ---: |
| 1 | Base manuscript (24) | $7\cdot10^{-11}$ |
| 2 | Sharper signed inequality with the original lag average | $2.1\cdot10^{-8}$ |
| 3 | Full lag average and original probability estimate | $2.025\cdot10^{-6}$ |
| 4 | Full lag average and half-log likelihood test | $0.00127$ |
| 5 | Row 4 with the sharper chord | $0.00571$ |
| 6 | Sharper chord, Gibbs mass (A3) and Hölder test (A9) | $0.0244$ |

**Rows 1–3.** In the original time comparison, replacing $8^3$ by the upper estimate $C_8\le2$ in (15) multiplies the leading coefficient by 256. Keeping the original squared chord factor $1/9$ in the full lag average replaces $1/8$ in (A10) by $1/36$. With $C_8\le2$, this gives the leading term $2^{1/6}/(7680\cdot36\cdot2)$ in row 3. The compared statistics at level zero both vanish by the dial range. At other levels one must distinguish $B_J$ from $B_J^*$.

**Rows 4–5.** Use the same test as in §4 with $\theta=1/2$. Put $w=w_m$ and $a=\mathbb E_{Q_m} e^{L_m/2}\le1$. Since $\mathbb E_{Q_m}e^{L_m}=1$, the squared $L^2(Q_m)$ norm of $e^{L_m/2}-1$ is $2(1-a)$. With $d=6\epsilon$, the reverse term per unit $c_m$ is at most $-(1-a)+d\sqrt{2(1-a)}\le d^2/2$. The forward term is at least $(w-d\sqrt{w^2+2w})/2$. Using $\sqrt{w^2+2w}\le w+\sqrt{2w}$ and $d\sqrt{2w}\le w/100+50d^2$ leaves at least $0.49w-26d^2$. The coarse bounds $1/6\le A\le3$ give

$$
 W_{\rm stair}+2\epsilon+2808\epsilon^2
 \ge (49/600)\,\mathcal E.
$$

For the two chord estimates, (A10) and the level-zero telescoping argument with $C_8\le2$ give $\mathcal E\ge2^{1/6}/72$ and $\mathcal E\ge2^{1/6}/16$, respectively.

**Row 6.** Use (A11) with $J=0$ and $\eta=\epsilon$. Section 5 also gives the rational calculation at the largest permitted envelope, $10^{-12}$.

## 9. Reproduction and review

Run the separate addendum checker with Python 3.10 or later from the directory containing the files.

```sh
python -I -B verify_addendum_v1.py
```

The [script](verify_addendum_v1.py) uses standard-library rational arithmetic and symbolic polynomial expansion. It checks the identities after the stochastic calculus substitutions, four deliberately incorrect variants, and the margins used in the six rows. The [recorded output](PC676_Addendum_v1_checks.txt) gives the results. The displayed decimals are rounded after the exact comparisons. The original repository replay remains separate.

A successful replay leaves the analytic and probabilistic arguments for mathematical review. In particular, please check the change of measure on exhausting survival sets in (A5), the endpoint and Jacobian signs in (A6)–(A7), the unnormalized starting weights in both directions in (A8), and the whole-strip construction in §6. A counterexample to the broader stability statement outside (23) would require reassessing that extension separately from the base result.

**Source version.** The base manuscript is [Finite jumps, divergent averages](https://github.com/Neverbornex/pc676-minimum-work/blob/cd458075b783487ac5fd0547a50a5223d39651f1/PC676_Finite_Cost_Gap.md) at revision `cd458075b783487ac5fd0547a50a5223d39651f1`. Its SHA-256 is `6ab2933a17ee5b3312b77810b8751b90814e3f271259e39fe80e5524db98bc48`. All line references to “Gap” refer to this file.

**Background.** [Beskos and Roberts, *Exact simulation of diffusions*, §3.1](https://arxiv.org/pdf/math/0602523) use a spatial primitive for a time-independent unit-noise drift. [Lawler, *Stochastic Calculus*, chapter 5](https://www.math.uchicago.edu/~lawler/finbook.pdf) covers stochastic exponentials and Girsanov’s theorem. [Chetrite and Gawędzki, *Fluctuation Relations for Diffusion Processes*, §§13–14](https://arxiv.org/pdf/0707.2725) discuss forward and reverse work relations. The specific estimates and extensions above are proposals of this project.

**Contributions and review status.** Sophie Van Outryve is the name used for the primary AI collaborator across the derivations, drafting and computation. Evin Van Outryve directed the project and is the human submitter. Beacon, Lithesel and Aster are secondary AI collaborators. Lithesel checked the restricted densities, chord estimate and Hölder test for the fixed example before the stability extension was developed. These internal AI checks provide no human peer review or formal verification.

Text and data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The accompanying Python code is available under [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party works retain their respective terms.

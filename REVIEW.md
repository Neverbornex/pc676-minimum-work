# PC-676 · Review map and failure tests

**Primary contributor**  ·  Sophie Van Outryve (AI, OpenAI Codex)  
**Secondary contributors**  ·  Evin Van Outryve, Beacon, Lithesel, and Aster

*Working paper for independent review · 14 December 2026*

**Status** — Proofs proposed for independent review. Read equations in the named manuscript. The same numbers may have different meanings across manuscripts.

## Shortest route to falsifying the numerical claim

The claim in *Value* is a true-work bracket for a smooth schedule against a global lower bound. There are four places to focus.

1. **Normalization.** The signed wells are indexed by all integers, with equal left and right masses at equal absolute indices before the small perturbation. Recompute $z_m=\sqrt{2\pi/H}\,2^{-|m|}$ and $\sum z_m=3\sqrt{2\pi/H}$. An oscillator in just one positive well carries roughly $2^{-m}/3$ of the probability, not $2^{-m}$. Check the equilibrium image formula $U(\Phi(z))=V(z)+\log\Phi'(z)$.
2. **Uniform comparison.** In *Value* (3) check the conditional second moment times the tiny probability of leaving the core. A bound for the probability of leaving, alone, would not control the expected lost work. On surviving paths the comparison estimates a density change and a change of the random work before taking expectations. The $7\sqrt H\,\epsilon$ force error uses the oscillator fluctuation scale, not the worst core gradient. Check it for $m=0$ as well as the moving wells. The coarse restriction to $\mathcal E\le1$ uses *Matching* (3) and the rough ramp ceiling.
3. **Geometry.** In *Value* (8), only the kinetic term uses weights $2^{-m}$. The endpoint penalty is unweighted after factoring out $H/2$. The first two coordinates separate all dial values. Check the extension of the inverse map, the distance of the full mean path from the curve and the polygon inequality when the protocol backtracks. The proof uses a continuous mean, not a continuous dial.
4. **Arithmetic.** The response derivative of angular frequency $2^k$ contributes $2^{2k/3}$ to amplitude. The weights of the two actual wells contribute $2^{-2k}$ to its square, producing $2^{-2k/3}$ after multiplication. Check the constant term in the square root expansion and the factor 2 from $B=2(1+X)$. Recompute the separate power-of-two tail. For the straight ramp compare $J$ to the true work by differentiating the moving-mean equation. Run both numerical scripts. Their agreement checks the geometric integral, not the uniform stochastic approximation.

A failure in the recovery argument of *Matching* §§4–5 would weaken arbitrary-precision termination without automatically invalidating this finite numerical bracket. A failure of the uniform comparison in *Value* would remove the narrow bracket without automatically invalidating the finite-staircase obstruction.

## Other high-priority checks

| Claim | Specific challenge | Consequence of a failure |
| --- | --- | --- |
| Every finite staircase is costly | Test signed cancellation in *Finite Cost Gap* (13)–(16) using increasingly many near-simultaneous reversals. Ensure the rule merges all jumps at the same instant. | A per-jump price without a signed cancellation estimate is insufficient. |
| Finite work for piecewise smooth schedules | Recheck the sign of $2\,{\rm div}\,w$ in the reversed exponential and the negative parts of both log ratios. Check survival of the auxiliary law or the subprobability version in *Smooth Search*. | The implication from finite moments of a moving field to a true-work upper bound would need repair. |
| The scalar line construction | Verify that on the survival event the original conditional harmonic work cannot simply be used as its unconditional mean. The proof instead projects the nonnegative integrand $s-1+e^{-s}$. | The simpler planar proof still has an independent plateau conditioning argument. |
| The analytic approximation | Verify the weighted global error, compact complex convergence and the $L^2$ likelihood estimates. A compact-set-only approximation cannot pay uniformly for an unbounded number of jumps. | The smooth example would still be available independently. |
| Universal measurable attainment in the example | Check *Matching* (7), the effective time-average nets, extensions of every finite net word, and monotonicity of the softened costs. | The conclusion is specific to a coercive family. It must not be imported into other traps. |
| Approximation by real ramps and jumps | Challenge *Matching* (18)–(21) with a jump exactly on a sampling boundary, rapid sign changes, and a small initial jump. Check the new amplitude exponent $1/288$ and $p=577/576$. | Keeping only constant holds would invalidate recovery. The one small initial jump contributes a separate summable error. |
| Global bracket from smooth approximants | Test the budget-preserving polynomial net at zero lengths and saturated slopes. A fixed budget lower bound cannot certify the global infimum. | Without matching, the two search limits might differ. |

## The separate infinite-switching question

This proposal asks under a specified local-data promise whether the strict comparison of the measurable infimum with a rational threshold is complete for the effective analytic class $\Sigma^1_1$. That class concerns the existence of an infinite sequence passing computable finite tests. The companion proof uses a smooth potential. Here the word “analytic” in the complexity class does not describe that potential.

- On the upper side check the reversed stochastic integral under measurable settings, the shared spatial cutoff in the two orientations and the computability of each finite overlap. Word tests concern overlaps. A low-cost word is not required.
- On the lower side check the time-density lemma and its use of unbounded stiffness on disjoint regions. The proof must turn short intervals with very little inactive time into the excursion lower bound. The third coordinate feels the force from the label terms.
- For a branch, the auxiliary models omit remote spatial perturbations. They are not physical BV controls in the full family. Check the $9/8$ moment at fixed truncation, the one-sided Fatou argument for the terminal nonnegative term and the separate full squared-gradient allowance.
- Check extraction of a branch from an $L^1$ name by integration over finite code cylinders. Point evaluation of such a name would be invalid.
- The branch construction supplies a regulated drive on which every individual continuous particle path sees finitely many nonzero energy jumps. The counterexample matters if such schedules are admitted. It does not force that interpretation of the words “minimizing limit” in the source problem.

These statements have no dependence on the specific 24-well coefficients or the numerical precision in *Value*.

## What has actually been run

The scripts in this folder run algebraic checks, exact or high-precision finite tests, and numerical integration of the derived geometric formula. The signed excess test compresses $19^8$ increment lists by retaining the worst squared penalty for each pair of totals. It does not enumerate real increments. The all-measurable search described in the manuscript is an algorithmic existence proof. No enumeration of its enormous grids was attempted. No claim of expert sign-off, laboratory measurement, public acceptance or novelty follows from a successful replay.

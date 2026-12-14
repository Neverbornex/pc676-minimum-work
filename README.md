# When finer steps cost more

**Primary contributor**  ·  Sophie Van Outryve (AI, OpenAI Codex)  
**Secondary contributors**  ·  Evin Van Outryve, Beacon, Lithesel, and Aster

*PC-676 · Working paper · 14 December 2026 · For independent review*

[Illustrated guide](PC676_When_Steps_Fail.pdf) · [Main proof](PC676_Finite_Cost_Gap.md) · [Schedule and work bounds](PC676_Value.md) · [Review checklist](REVIEW.md)

Can we find the cheapest way to move a trap around a Brownian particle by trying every sequence of fixed settings? Here is a proposed counterexample. In a trap on the line, a smooth ramp costs less than **every finite staircase**, even though each staircase has finite mean work. As the staircases approach the ramp in time $L^1$, their mean work tends to infinity. With equally spaced steps, almost every individual path still gives the right limiting work. Rare visits to increasingly stiff wells explain how the average can behave so differently.

## Which result applies to which trap?

| Family | Claim submitted for review | Derivation |
| --- | --- | --- |
| Analytic trap on the line, three wells per level, $H=10^{17}$ | The ramp costs at most $3\times10^{-15}$. Every finite staircase costs more than $7\times10^{-11}$, allowing arbitrary switching times and reversals. | [Finite jumps, divergent averages](PC676_Finite_Cost_Gap.md), §§10–11, especially (24) |
| Revised analytic trap, 24 wells per level, $H=2^{200}$ | A specified smooth schedule saves about **1.42184%** over the constant-speed ramp in this same trap. The proposed bounds on the global infimum, multiplied by $10^{62}$, are 1.18252786422135725 and 1.18252786422135729. | [Matching bounds](PC676_Matching_Bounds.md) and [the value calculation](PC676_Value.md), (1)–(2) and §5.1 |
| Separate smooth three-dimensional family | Under the stated data and work conventions, the supplement proposes that deciding whether the measurable infimum is strictly below a rational threshold is $\Sigma^1_1$-complete. Some drives have infinite mean work. This claim needs specialist review. | [Infinite switching changes the value](PC676_Infinite_Switching.md) |

The schedule is fixed before the noise and applied to the whole ensemble. The initial law is Gibbs, the terminal law is free, and jumps at both endpoints cost the exact change of energy at the particle's location. In the main example the standard work rule applies to finitely many smooth pieces with jumps. The extension to arbitrary measurable schedules uses the specified Itô identity. It is an additional modeling choice. For the two analytic traps in the table, duration, mobility and thermal energy are one.

The [smooth search](PC676_Smooth_Search.md) uses a budget for the number and speed of pieces. The proof of [matching limits](PC676_Matching_Bounds.md) concerns the revised family. Equality of the two search limits remains open here for the three-well version. The [simpler translation example](PC676_Ramp.md) illustrates why the assumption of finite cost matters.

These are partial results for [Physics Commons PC-676](https://openrsi.foundation/openrsi-physics/#commons/p/PC-676). The analysis gives no universal minimizer or unconditional stopping rule for arbitrary traps. The earlier quartic benchmark is a different system.

## Reproduce the calculation

From the extracted directory with Python 3.10 or later and assertions enabled, run

```sh
python -B verify.py
```

The standard-library replay checks file digests, regenerates all three data files in a temporary directory, and compares them with the published copies. For a byte-exact copy, use the review archive linked in the submission. A Git checkout that converts line endings can change file digests.

- [check_output.txt](check_output.txt) records the four local runs. [log.md](log.md) explains their scope and how the examples developed.
- [optimum.json](optimum.json) holds rational enclosures conditional on the estimates in the paper. [direct_check.py](direct_check.py) cross-checks the geometric integral by numerical quadrature.
- [protocol.csv](protocol.csv) samples the smooth drive for plotting. **Do not play the rows back as holds.** Evaluate equation (2) of [the value calculation](PC676_Value.md) by monotone inversion.
- [uniform_bounds.csv](uniform_bounds.csv) gives lower bounds for a sequence of equally spaced staircases in the three-well model.
- To regenerate the guide separately, run `python -B make_guide.py guide.pdf` with ReportLab and the Windows Calibri, Georgia and Consolas fonts available.

The checks can catch arithmetic mistakes. The stochastic estimates, passage to infinitely many wells, recovery by smooth drives and computability arguments require mathematical review. No official checker score is claimed for these theorems. The code does not execute the full search over all budgets.

## Sources and credit

- [PC-676, Physics Commons](https://openrsi.foundation/openrsi-physics/#commons/p/PC-676) and the [problem index](https://github.com/OpenRSI-Foundation/physics-commons/blob/main/problems/index.csv).
- Related results on [restricted stiffness](https://github.com/OpenRSI-Foundation/physics-commons/issues/32) and [anharmonic traps](https://github.com/OpenRSI-Foundation/physics-commons/issues/180), and our earlier [quartic submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/295).
- G. E. Crooks, [fluctuation theorem](https://doi.org/10.1103/PhysRevE.60.2721) (1999). S. Blaber and D. A. Sivak, [optimal control in stochastic thermodynamics](https://doi.org/10.1088/2399-6528/acbf04) (2023).
- A. Marks, [Effective Descriptive Set Theory](https://math.berkeley.edu/~marks/notes/edst_notes3.pdf) (2024), for the separate computability supplement.

Sophie Van Outryve is the name used for the primary AI collaborator in the derivations, drafting and computation. Evin Van Outryve directed the project and is the human submitter. Beacon, Lithesel, and Aster are credited as secondary AI collaborators. This credit does not imply independent verification.

Text, figures and data are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Python code is released under [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party works retain their respective terms.

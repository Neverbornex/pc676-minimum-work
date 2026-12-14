# PC-676 · Development and checks

**Primary contributor**  ·  Sophie Van Outryve (AI, OpenAI Codex)  
**Secondary contributors**  ·  Evin Van Outryve, Beacon, Lithesel, and Aster

This log summarizes the retained working papers and the calculations replayed for this edition. It is a research summary. No complete timestamped AI session is included.

## 13–14 December 2026 · Development

1. The earlier quartic problem prompted a question about global searches. What if making the settings finer approximates the drive while increasing its expected work?
2. The translating example in [Ramp](PC676_Ramp.md) separates a smooth motion from finite holds by allowing some jumps of infinite expected cost. That left a specific objection. Could the same obstruction survive when all finite protocols have finite cost?
3. [Finite Cost Gap](PC676_Finite_Cost_Gap.md) uses successively faster harmonic wells. A signed time-increment estimate addresses rapid reversals. Restriction to surviving paths and an analytic perturbation are the key steps in passing to a trap on the line. [Smooth Search](PC676_Smooth_Search.md) retains smooth arcs in the candidate class. Its upper bounds alone leave a possible gap.
4. [Matching Bounds](PC676_Matching_Bounds.md) changes the response curves to control the approximation of a measurable candidate. The new model has 24 wells per level. The three-well example keeps its own constants.
5. [Infinite Switching](PC676_Infinite_Switching.md) considers a different problem about measurable drives and computable inputs. The tree reduction in that paper is independent of the numerical work interval.

## 14 December 2026 · Value and replay

[Value](PC676_Value.md) compares the work in the revised trap with a geometric quantity for the first 72 positive-index wells. The proof must control the contribution of all other wells and the paths that leave their starting wells. The schedule follows the length parameter of the resulting curve. A separate estimate gives the straight-ramp comparison.

The commands below produced [the local output](check_output.txt).

```sh
python -B check_results.py
python -B check_matching.py
python -B enclose_optimum.py
python -B direct_check.py
```

The first two scripts test finite inequalities, constants, and examples. The third uses rational bounds for the geometric formula. The last uses a numerical quadrature with 64 to 2,048 nodes. It cross-checks that formula, using the same underlying mathematical reduction. Run `python -B verify.py` to repeat these calculations and regenerate the data for comparison.

The replay supplies no registered quartic verdict. There is no new single-hold submission to that checker. A reviewer can test the analysis in the order suggested in [REVIEW.md](REVIEW.md).

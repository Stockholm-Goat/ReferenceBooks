# Progress on the two questions in R1

[Read the 37-page supplement](Power_Law_Progress.pdf) · [LaTeX source](Power_Law_Progress.tex) · [Finite certificate](certify_critical.py) · [Other checks](verify_progress.py)

The baseline is the 53-page *Bernoulli processes with power-law memory* and its research handoff at `origin/main`, commit `1aed434`. The section numbers below refer to the supplement. Labels such as D1 and S6 refer to the baseline. These are research proofs for review. The two programs check finite calculations.

**Status.** Theorem 1 gives a proposed full proof of convergence at the harmonic endpoint. For summable memory, the supplement proves uniqueness for several classes and restricts how distinct laws could coexist. **The general second question remains open here.** Page 37 gives a checklist for testing a specific response.

## 1. Harmonic memory, $k=1$

Under the original freshness assumption, for every Lipschitz response $h$, the state $X_n$ and ordinary success frequency converge almost surely to the same random $P$ with $h(P)=P$. This covers the one-bit start and prescribed finite seeds. The proof allows arbitrarily small positive weights, absorbing endpoints and intervals of fixed points.

Read **§1 and §3, pp. 2–3 and 4–9**, for the endpoint. The argument has two distinct parts.

1. If all cluster points are fixed, remove the linear response to the innovations using the weight estimates I2–I4. At a sufficiently late record of the corrected sums the process stays on one side of the comparison level. Two different interior levels rule out continued wandering.
2. If the drift is positive somewhere inside the cluster interval, compare the actual path to a short-memory process built from the same weights and uniforms. Their difference has small noise near a crossing. Lemma 5 controls the comparison to polynomial accuracy. Each decrease of the threshold then multiplies the length of a high excursion by a positive power of time. Finitely many decreases violate the long-interval bound. Reflection handles negative drift.

The most useful points to check are the centering of the reference in Lemma 4, the unshifted constant term in Lemma 5, and the signs at the two records in §3.4. D1 supplies the initial noise and cluster estimates.

## 2. Summable memory, $1<k\le 3/2$

Here $h$ is Lipschitz and $\delta\le h\le1-\delta$ for some $\delta>0$. A compatible law obeys the model on the whole integer time axis, including freshness. Uniqueness concerns the law of the process. It gives the convergence in distribution and empirical conclusions of S6 and S8.

| Result | Where to read |
| --- | --- |
| Every compatible law is stationary. An ergodic law is mixing of all orders. | Theorem 10, pp. 20–21 |
| For nonincreasing feedback of any steepness, forcing one bit changes the expected subsequent total including that bit by at most one. The resulting count bound gives uniqueness. | Theorem 7, pp. 13–15 |
| Uniqueness persists near these responses with a common Lipschitz bound. Separately, every response with Lipschitz constant at most $1+\eta$ works for some $\eta>0$ depending on the exponent, probability floor and weight law. | Theorems 8–9, pp. 15–20 |
| Nondecreasing responses admit a direct ratio test. Among strictly ordered vertical shifts only countably many parameters can have multiple laws, finitely many at $k=3/2$ with common bounds. | §9, pp. 23–24 |
| At $k=3/2$ distinct ergodic laws have quantitatively separated success rates. There can be only finitely many. Uniqueness is open under uniform changes of the response with bounded Lipschitz constants and weak changes of the weight law. | Theorem 6, pp. 10–12 and §8.1, pp. 21–22 |
| Below $3/2$, coexistence at equal rates requires at least one count variance to fail the bound $o(n^{2k-1})$. At borderline growth, large fluctuations must recur across scales. | Proposition 14 and §10.1, p. 25 |

### A concrete test at the critical exponent

Take $h(x)=\max(0.1,\min(0.9,2x-0.5))$. It has three fixed points. For each possible last word, enclose all predictions consistent with the omitted past. Propagate both extremes for 128 steps. The table gives upper bounds on the width of the resulting stationary success-rate interval, using outward rounding.

| Weight assumption | Remembered bits | Width bound | Separation test |
| --- | ---: | ---: | --- |
| Equal | 6 | 0.592569030642 | Inconclusive |
| Equal | 8 | 0.564276226210 | Inconclusive |
| Equal | 10 | 0.540805879354 | Unique |
| Equal | 12 | 0.521199326124 | Unique |
| Any fresh law on $[0.99,1]$ | 12 | 0.541703563084 | Unique |

Two distinct ergodic rates would have to be more than 0.554 apart for equal weights, or more than 0.548 apart under the last assumption. Thus the tighter enclosures imply uniqueness by Theorems 6 and 10. Reflection gives success rate $1/2$. An inconclusive bound leaves coexistence undecided.

For a new example, start with §14. At the critical exponent the binary calculation in §8.1 is useful when the direct oscillation bound fails. That section also describes how to refine the calculation using bins for a known weight distribution. The program implements the binary version for the displayed response.

## 3. Shorter proofs and other gains

- **D2–D2b, §2.** Two records of a transformed integral replace the regularity bootstrap and differentiated energy below $k=1$.
- **H1 and S8, §13.1.** Write decreasing sampling weights as a mixture of uniform prefixes. This removes the grid over sampling exponents and gives a tail bound $C\exp(-cN^\alpha)$ for $0<\alpha<\varepsilon<1$ at tolerance $\varepsilon$. For H1 the exponent $\alpha=\varepsilon$ also works and is optimal as a universal power. The same endpoint applies to S8 with a polynomial terminal Wasserstein rate. The supremum over deterministic injections stays outside probability.
- **H1a and H2, §13.2.** Conditioning on finite partitions constructs the limiting random law without Hilbert-space compactness.
- **S7, §13.3.** A square-root likelihood comparison and one recursion give terminal Wasserstein error $O(n^{3/2-k})$ for $k>3/2$.
- **A2–A3, §13.4.** Cancel the direct two-lag move against two successive one-lag moves at perfect reversal. This eliminates the signed martingale calculation.
- **Further consequences, §§11–12.** The notes give Hölder densities without assuming uniqueness, smooth densities across the affine range, a nonlinear moment test and a count central limit theorem under the stated sensitivity bounds.

## Reproduce the checks

Run from this directory with Python 3.9 or later. Both programs use only the standard library.

```sh
python3 verify_progress.py
python3 certify_critical.py
```

The first checks filter and prefix identities, the harmonic bound, small forced-count examples, a conditional likelihood calculation and a sinusoidal example. It also compares the rounded recursion with an independent exact rational calculation for small words. The second uses integer arithmetic to reproduce the table. Neither program formally verifies the infinite-time arguments.

To rebuild the supplement with a LaTeX installation including `latexmk`, run

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error Power_Law_Progress.tex
```

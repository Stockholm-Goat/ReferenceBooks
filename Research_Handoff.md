# Power-law Bernoulli process — research handoff

The companion **Power_Law_Bernoulli_Processes.pdf** contains the proofs. Page 3 maps earlier theorem numbers to the labels below. The project concerns what a single dependent trajectory can reveal about its limiting law.

## Model

For \(k\ge0\), let \(c_{n,i}=(n+1-i)^{-k}W_i\), \(B_n=\sum_{i=1}^n c_{n,i}\), \(X_n=\sum_{i=1}^n c_{n,i}U_i/B_n\). Given the full past \(\mathcal F_n\), \(U_{n+1}\) is Bernoulli with parameter \(h(X_n)\). Weights are i.i.d. in \((0,1]\). **Freshness** means \(W_i\) is independent of \(\mathcal F_{i-1}\vee\sigma(U_i)\). Independence across weights alone is insufficient (D1). The original start uses one bit, no pseudocounts. A prescribed mixed seed is an external finite string containing both bits. Uniform positivity means \(\delta\le h\le1-\delta\).

## What the state does

- **D1–D4, pp. 12–16.** For \(0\le k<1\), every Lipschitz \(h\) gives \(X_n\to L=h(L)\) a.s. The proof uses noise removal, log time, exponential averages and an energy argument. For \(k=1\), increments vanish and the pathwise cluster interval satisfies \(I\subseteq h(I)\) for continuous \(h\). A unique fixed point of \(h\circ h\) suffices. Constant feedback has a fluctuation threshold at \(1/2\).
- **L5–L6, pp. 21–22.** For \(k>1\), smooth feedback can force alternating limits \(2^{-k},1-2^{-k}\). Under uniform positivity no deterministic subsequence converges in probability. With continuous feedback any full probability limit must be an absorbing endpoint.
- **S6–S8, pp. 28–31.** For \(k>1\) and continuous \(h\), stationary histories exist. For uniformly positive Lipschitz \(h\) and \(k>3/2\), squared memory tails are summable. Block coupling yields uniqueness, weak convergence and complete empirical convergence without extraction.
- **A1–A7, pp. 32–38.** For \(k>1\), \(h(x)=(1-b)p+bx\), \(0<p<1\), the same three conclusions hold exactly for \(-\min(p/(1-p),(1-p)/p)\le b<1\). At \(b=-1\) use signed path cancellation. All these marginals are atomless. For \(0\le b<1\) they have smooth densities, mean \(p\) and variance strictly increasing with \(b\) at fixed \(p,k,F_W\). A7 gives equal-weight spectra and the stationary \(b\uparrow1\) threshold at \(3/2\).

## Identity feedback

**I1–I12, pp. 41–52.** If \(h(x)=x\), the original path equals \(U_1\) forever. For a mixed seed write \(\mathcal A_m=\sigma((W_i)_{i\ge1},U_1,\ldots,U_m)\) and \(P=\lim_m\lim_n E[U_n\mid\mathcal A_m]\). The proof uses decreasing ancestral hitting probabilities and orthogonal innovations.

- \(0\le k\le1\) gives \(X_n\to P\) and the success fraction tends to \(P\) a.s. At \(k=0\) with equal weights the limit is beta with parameters given by seed counts of ones and zeros.
- \(1<k<3/2\) gives stable convergence to \(\nu_P\), a stationary forest with independent Bernoulli-\(P\) colors per ancestral class. No subsequence converges in probability.
- \(k\ge3/2\) gives \(X_n,U_n\to P\) in mean square with binary \(P\). Eventual fixation is not inferred.

For \(k<3/2\), \(P\) given the weights has full support. I12 identifies every empirical kernel and proves uniform mean-square convergence over deterministic injections and \(0\le q\le1\).

## Hereditary results and inference

**H1–H4b, L1–L4.** Keep the sampling exponent \(q\) separate from \(k\). One deterministic extraction of bounded states gives a random measure \(\Pi\). Empirical weights proportional to \((N-i+1)^{-q}\) give Wasserstein complete convergence for all \(q\in[0,1]\), even with polynomial multipliers. The supremum over deterministic injections stays **outside** probability. H2 gives an asymptotic conditional product law. H3 gives fluctuation laws. L1 identifies all weak cluster laws as \(E\Pi\). H4 proves a KPR-style split for fixed \(q<1\), used for log loss and clipped inverse moments. L3 recovers continuous \(h\) on the observed support from state and next-bit pairs.

**S1–S5, A8–A9.** For \(k>1\) under uniform positivity, all limiting laws have the same support. Equal weights give full support iff \(\zeta(k)\ge2\). Endpoint mass is \(\exp[-\Theta(x^{-1/(k-1)})]\). The latter-half state minimum \(M_N\) gives \(1-\log M_N/\log\log N\to k\) a.s. For observed draws and weights use A9's conditional MLE under its interior, positive-slope and lower-weight assumptions. With constant feedback the conditional draw likelihood given the weights carries no information on \(k\).

**Unresolved here (R1).** General Lipschitz convergence at \(k=1\) and general uniformly positive nonlinear Lipschitz uniqueness for \(1<k\le3/2\). Treat these as gaps in these proofs, without claiming literature-wide open status.

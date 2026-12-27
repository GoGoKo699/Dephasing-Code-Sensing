# What an overflow light can and cannot tell us

[Science guide](README.md) · [Measurement](readout.md) · [Tightness](sharpness.md)

## Why half the fidelity can coexist with four fifths of the information

At the central offset, picture a standard normal variable $`G`$ whose mean shifts slightly when the physical flip probability changes. Its score at zero shift is $`G`$. A receiver that resolves all negative fluctuations keeps

```math
\int_{-\infty}^0 z^2\phi(z)\,dz=\frac12.
```

All positive fluctuations give the same label. Its probability is one half at zero shift but its derivative is $`\phi(0)`$. The label's contribution is $`\phi(0)^2/(1/2)=1/\pi`$. It is a common mistake to give this label score zero by treating a clipped measurement as an ordinary numerical estimate.

This normal calculation explains the constant. The [proof](readout.md) uses the finite-block likelihood identity to justify it. The code has limiting Bell acceptance probability one half. The receiver never learns the Bell test outcome.

## Why the fidelity hypothesis matters

Choose any $`K`$ computational basis vectors as codewords, with $`K`$ in the stated window. The maximally mixed code state is diagonal and phase noise leaves it unchanged. Every receiver-only outcome has zero Fisher information. Meeting the dimension formula alone cannot imply the result. By the theorem this code cannot attain the optimal limiting fidelity.

## Why the exact count can remain hidden

Start from an attaining code on $`n-k_n`$ carriers. Append $`k_n=\lfloor n^{1/4}\rfloor`$ carriers in $`|0\rangle`$ and discard them in decoding. These carriers count in the rate. They change the redundancy relative to the prescribed centering by $`o(\sqrt n)`$ and leave fidelity unchanged.

Flips on the appended sites have no physical effect. Even given the complete error record on the active sites, the receiver must still guess an independent binomial count on the appended sites. Its largest atom is $`O(k_n^{-1/2})`$ by Stirling's formula for fixed interior $`p`$. Thus the success probability for the **exact** total count tends to zero. The hidden fluctuation divided by $`\sqrt{npq}`$ vanishes in mean square after centering.

## Why the upper tail can be indistinguishable

The sharpness proof gives a stronger example than a small average score. Take two disjoint bounded intervals strictly above $`b`$ with positive limiting normal mass, separated by a fixed gap. Condition on either interval. The largest probability of any error string under each conditional law $`P_i`$ is at most $`2^{-m-\gamma\sqrt n}`$ for some common $`\gamma\gt0`$ and all sufficiently large $`n`$.

For the same random full-rank matrix as in [the construction](sharpness.md), let $`Q_{i,H}`$ be the corresponding syndrome law. Expand its collision probability using $`c_n\le 2^{-m}`$.

```math
\begin{aligned}
\mathbb E_H\sum_s(Q_{i,H}(s)-2^{-m})^2
&\le \sum_x P_i(x)^2\\
&\le 2^{-m-\gamma\sqrt n}.
\end{aligned}
```

The expected total variation from uniform is at most $`2^{-\gamma\sqrt n/2}/2`$ by Cauchy–Schwarz. Add the two total variations to the nonnegative quantities minimized by averaging in the sharpness proof. Their expectations still decay faster than any inverse polynomial. This selects a sequence satisfying all the original limits and making both conditional syndrome laws approach uniform. Any measurement of the received block is a processing of that syndrome. With equal priors it can distinguish these two bands only with probability $`1/2+o(1)`$. Recovering the uncensored standardized count in probability would distinguish them reliably.

## Resource and statistical boundaries

The code and the nominal operating point are supplied. The readout can be specified by spanning the images of the code under every error up to each cut, orthogonalizing the successive subspaces and measuring their labels. Listing all $`2^n`$ patterns and working with dense matrices is permitted. Even the linear construction may require an expensive decoder.

The statement is local in $`p`$ and uses the maximally mixed logical marginal associated with entanglement transmission. It makes no claim for correlated errors, an arbitrary mixed encoder, an unknown coherent rotation, or a receiver required to implement only local gates. The fixed-offset limit precedes any discussion of very large offsets. How much **extra** information some optimal encoders might retain above threshold is a separate question.

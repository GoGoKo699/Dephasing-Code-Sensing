# What optimal transmission tells the receiver

[Overview](../README.md) · [Proof of delocalization](delocalization.md) · [Readout](readout.md) · [Tightness](sharpness.md) · [Sources](sources.md)

A decoder is usually judged by how well it restores an unknown state. Now give the receiver a second task. From the same block, estimate how noisy the channel was. The experiment supplies no additional test qubits and the channel supplies no flags. Must an optimal code leave enough evidence to do this?

The answer depends on **how close to capacity** the code operates. The natural scale is the standard deviation of the information in the noise. At that scale we get a sharp guarantee, even for a code with no designated syndrome measurement.

## The experiment

Each of $`n`$ qubits undergoes a Pauli phase flip independently with probability $`0\lt p\lt 1/2`$. Write $`q=1-p`$, $`D=2^n`$ and $`P(x)=p^{|x|}q^{n-|x|}`$. The unobserved classical error pattern $`X`$ has law $`P`$. The channel applies the tensor product $`Z^x`$ of phase flips at the indicated sites. Equivalently, it averages these unitary conjugations. We use this particular random-error representation whenever we discuss the actual count.

A known isometry $`U:\mathbb C^K\to\mathbb C^D`$ encodes one half of a normalized maximally entangled state $`|\Omega\rangle`$ of dimension $`K`$. The other half stays in an inaccessible reference $`R`$. The received system is $`B`$. A trace-preserving quantum decoder $`\mathcal D`$ returns a logical system. Write

```math
|\psi_x\rangle=(I_R\otimes Z^x U)|\Omega\rangle,
\qquad \omega=|\Omega\rangle\langle\Omega|.
```

Entanglement fidelity $`F_n`$ is the probability that a final test of $`\omega`$ accepts after decoding, averaged over all errors. It is a squared overlap. The test defines the criterion and supplies no data to the receiver. On the receiver alone the input to the readout is

```math
\rho_p=\sum_x P(x) Z^x\frac{UU^\dagger}{K} Z^x.
```

A receiver instrument can record a classical outcome before applying the original decoder. Arbitrary joint local processing at the receiver is allowed. There is no shared entanglement, feedback, postselection, known payload, or side information about the error. All physical carriers count toward $`n`$. The instrument may depend on the code and the nominal operating point. Hold the entire design fixed when differentiating the outcome law with respect to the physical flip probability.

## The coding window

Use base-two logarithms for information in bits. Let $`h=h_2(p)=-p\log_2 p-q\log_2 q`$ and $`V=pq\log_2^2(q/p)`$. Define

```math
W=|X|,\qquad Z=\frac{W-np}{\sqrt{npq}},
\qquad J(X)=-\log_2 P(X)=nh+\sqrt{nV}\,Z.
```

The scalar $`Z`$ is the standardized count. The superscripted operator $`Z^x`$ always denotes a phase pattern. Let $`G`$ be standard normal with density $`\phi`$ and distribution function $`\Phi`$. Fix $`p`$ and a finite real $`b`$ throughout. Consider any sequence satisfying

```math
m=n-\log_2 K=nh+b\sqrt{nV}+o(\sqrt n),
\qquad F_n\longrightarrow\Phi(b).
```

This is the optimal second-order fidelity curve for dephasing. [Tomamichel, Berta and Renes](sources.md) give the coding benchmark. The proofs here also recover its limiting converse and achievability. The extra hypothesis on fidelity matters. Many codes with the same dimension perform poorly.

## The result

**Gentle count measurement.** For every such sequence there are receiver projective measurements with outcomes $`Y_n`$ from which a statistic $`\widehat Z_n`$ satisfies

```math
\widehat Z_n-\min(Z,b)\ \longrightarrow\ 0
\quad\text{in probability}.
```

Forgetting the outcome changes the joint reference and received state by vanishing trace distance, even on average over the conditional states for each pattern. The original decoder therefore retains its limiting entanglement fidelity.

**Minimum information.** The same measurements can retain at least the following fraction of the Fisher information in the complete error pattern.

```math
\liminf_{n\to\infty}\frac{I_p(Y_n)}{n/(pq)}
\ \ge\ R(b)
=\Phi(b)-b\phi(b)+\frac{\phi(b)^2}{\Phi(-b)}.
```

For each fixed pair $`(p,b)`$ a deterministic sequence of codes attains this bound. On that sequence even the best measurement of $`\rho_p`$ without any disturbance constraint has limiting fraction $`R(b)`$. Thus the guarantee is sharp across codes. We leave open whether an optimal sequence can give strictly more information at a fixed finite offset.

The count below threshold supplies a continuous range of scores. Above threshold one overflow symbol still carries information, because its frequency changes with the noise. At $`b=0`$ these two parts contribute $`1/2`$ and $`1/\pi`$. For a check on the direction of the effect, $`R(b)`$ increases from zero to one as $`b`$ runs from minus to plus infinity. Indeed the censored normal observations are nested, and revealing an additional interval strictly increases the variance of the conditional mean.

## How the proof fits together

1. [Delocalization](delocalization.md) uses the decoder's fidelity budget. Good transmission just below the threshold prevents appreciable weight on a small set of computational basis states.
2. [Receiver information](readout.md) uses this restriction to show that a span generated by light errors rejects heavier ones. Adding hypothetical independent flips carries the estimate into the region where the decoder can fail. Nested spans give the instrument.
3. [Sharpness](sharpness.md) constructs linear checks. A signed collision calculation shows that information about fluctuations within the heavy tail can disappear from the receiver's entire state.
4. [Limits and examples](limits.md) distinguish recoverable fluctuations from an exact error count. [Attribution](sources.md) separates the coding and estimation precedents from the implication proved here. [Finite tests](../verification/README.md) exercise the identities independently.

The result is about local statistical information for a maximally mixed logical marginal. It does not assert a single-block unbiased estimator at the information bound, a uniform guarantee for individual messages, or a low-cost implementation of the collective measurement.

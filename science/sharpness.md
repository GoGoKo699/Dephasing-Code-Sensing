# A code that retains exactly the guaranteed information

[Science guide](README.md) · [Receiver information](readout.md) · [Sources](sources.md)

The receiver can sometimes read an error syndrome without disturbing the data. Does a more general measurement reveal more about the noise? For the codes here, the syndrome already contains **all** the information available to the receiver on the maximally mixed logical input. We construct a sequence on which the best possible local Fisher fraction converges to

```math
R(b)=\Phi(b)-b\phi(b)+\frac{\phi(b)^2}{\Phi(-b)}.
```

The codes attain entanglement fidelity $`\Phi(b)+o(1)`$ at every fixed real offset $`b`$. We use standard random linear syndrome coding. The additional step is to track the **score** of the errors that the code fails to distinguish.

## A syndrome that exhausts the receiver's information

Fix $`0\lt p\lt 1/2`$, put $`q=1-p`$ and $`V=pq\log_2^2(q/p)`$, and round $`nh_2(p)+b\sqrt{nV}`$ to the nearest integer $`m`$. For all sufficiently large $`n`$ we have $`0\lt m\lt n`$. Choose a full-row-rank binary matrix $`H`$ with $`m`$ rows and $`n`$ columns. Write $`|\widetilde u\rangle`$ for the Hadamard basis vector with binary label $`u`$. An isometry $`U`$ maps a logical basis bijectively to the vectors with labels in $`\ker H`$. The logical dimension is $`K=2^{n-m}`$.

Addition and matrix multiplication on these labels are binary. A phase error $`Z^x`$ translates the label by $`x`$. Every vector in the translated code has the same syndrome $`s=Hx`$. Measuring the commuting Pauli $`X`$ checks specified by the rows of $`H`$ reads this syndrome while preserving the conditional joint state with any reference. To decode, choose a minimum-weight representative for each syndrome, break ties deterministically, undo that phase error and invert the isometry on the code. A wrong guess leaves a nonzero translation of the kernel basis. This permutation has zero trace, hence zero overlap amplitude with the original maximally entangled state. Entanglement fidelity is exactly the probability of guessing the physical error pattern.

Let $`X`$ denote the random phase error pattern with law $`P(x)=p^{|x|}q^{n-|x|}`$. For the maximally mixed logical input the received state is

```math
\rho_p=\sum_s \Pr_p(S=s)\frac{\Pi_s}{K},
\qquad S=HX,
```

where $`\Pi_s`$ projects onto all Hadamard labels with syndrome $`s`$. For any receiver measurement, the outcome given $`s`$ can therefore be simulated by measuring the fixed state $`\Pi_s/K`$. This includes measurements implemented jointly with a decoder and fixed ancillary systems. The receiver has no reference access.

Hold the design and measurement fixed when differentiating at $`p`$. With $`W=|X|`$ and $`Z=(W-np)/\sqrt{npq}`$, the natural-log score of the entire pattern is $`\sqrt{n/(pq)}\,Z`$. Differentiating the syndrome probabilities gives the normalized Fisher information

```math
\frac{I_p(S)}{n/(pq)}
=\left\|\mathbb E[Z\mid S]\right\|_2^2.
```

Further processing takes another conditional mean, which can only decrease this squared norm. Thus the syndrome attains the receiver optimum even among measurements allowed to destroy the data.

## Which errors can be identified?

Sample $`H`$ uniformly among full-row-rank matrices. For each nonzero vector $`v`$, symmetry and the size of the kernel give

```math
\Pr_H(Hv=0)=\frac{2^{n-m}-1}{2^n-1}
=c_n\le 2^{-m}.
```

This constant collision probability supplies both estimates below. Use the exact identity

```math
J(X)=-\log_2 P(X)=nh_2(p)+\sqrt{nV}\,Z.
```

Set $`\tau=n^{1/4}`$. Call $`L=\{J\le m-\tau\}`$ the low region and $`A=\{J\gt m+\tau\}`$ the high region. By the central limit theorem, their probabilities tend to $`\Phi(b)`$ and $`\Phi(-b)`$. The strip between them has vanishing probability.

There are at most $`2^{m-\tau}`$ patterns in $`L`$. For each fixed $`x`$, the chance that **another** low pattern has the same syndrome as $`x`$ is at most $`2^{-\tau}`$ by the union bound. Let $`e_H`$ be the probability over $`X`$ of such a collision for fixed $`H`$. Then $`\mathbb E_H e_H\le 2^{-\tau}`$. The union bound counts low partners even when the true pattern is outside $`L`$.

The decoder succeeds on every unambiguous low pattern because pattern probability decreases with weight. It can succeed on at most $`2^m`$ high patterns, each of mass below $`2^{-m-\tau}`$. Thus its fidelity obeys

```math
\Pr(L)-e_H\le F_H\le 1-\Pr(A)+2^{-\tau}.
```

## How much information remains in the high region?

Can the receiver tell **how far** the count exceeds the threshold? To isolate that information, center the score within $`A`$. Define $`g=(Z-\mathbb E[Z\mid A])\mathbf 1_A`$. Its mean is zero and $`\mathbb E g^2\le 1`$. The signed mass in bin $`s`$ is

```math
B_s=\sum_{x:Hx=s} P(x)g(x).
```

In the squared sum every unequal pair collides with probability $`c_n`$. Since the total signed mass vanishes, the expected off-diagonal contribution cancels a fraction of the diagonal contribution. On the support of the centered score, each pattern has mass at most $`2^{-m-\tau}`$.

```math
\begin{aligned}
\mathbb E_H\sum_s B_s^2
&=(1-c_n)\sum_x P(x)^2 g(x)^2\\
&\le 2^{-m-\tau}.
\end{aligned}
```

For each fixed matrix, let $`a_H=\|\mathbb E[g\mid S]\|_1=\sum_s|B_s|`$. Cauchy–Schwarz over the $`2^m`$ bins and then over the matrix draw gives $`\mathbb E_H a_H\le 2^{-\tau/2}`$.

Choose one matrix for each sufficiently large $`n`$ satisfying

```math
e_H+a_H\le 2^{-\tau}+2^{-\tau/2}.
```

Such a matrix exists by averaging. This gives a deterministic sequence with $`F_H\to\Phi(b)`$. Since $`|g|\le 2\sqrt{n/(pq)}`$, the same sequence satisfies

```math
\|\mathbb E[g\mid S]\|_2^2
\le 2\sqrt{n/(pq)}\,a_H\longrightarrow 0.
```

This step controls even rare syndrome outcomes. Small probabilities of correct decoding alone would give no such score bound.

## A single limiting score

Define $`T`$ to equal $`Z`$ on $`L`$ and the constant $`\mathbb E[Z\mid L^c]`$ elsewhere. A syndrome predictor returns the standardized weight of the unique low pattern in its bin, or this constant if the bin has no unique low pattern. It agrees with $`T`$ except on an event of probability at most $`e_H`$. The squared error is at most $`4n/(pq)`$ on that event. Optimality of conditional expectation gives $`\|\mathbb E[T\mid S]-T\|_2\to 0`$.

The standardized binomial variables have uniformly bounded fourth moments by independence and fixed $`p`$. Hence their squares are uniformly integrable. For $`G`$ standard normal, both tail means in $`T`$ and $`g`$ converge to $`\mathbb E[G\mid G\gt b]=\phi(b)/\Phi(-b)`$. The intervening strip contributes vanishing second moment. It follows that $`\|Z-g-T\|_2\to 0`$. Applying conditional expectation and the two preceding estimates yields

```math
\|\mathbb E[Z\mid S]-T\|_2\longrightarrow 0.
```

Finally,

```math
\begin{aligned}
\lim_n\frac{I_p(S)}{n/(pq)}
&=\lim_n\mathbb E[T^2]\\
&=\int_{-\infty}^b t^2\phi(t)\,dt
  +\frac{\phi(b)^2}{\Phi(-b)}\\
&=R(b).
\end{aligned}
```

The last equality uses $`\phi'(t)=-t\phi(t)`$. Together with the [receiver guarantee](readout.md), this identifies the minimum attainable limiting fraction. Other optimal codes might reveal more. The argument concerns local Fisher information at the design point and allows exhaustive decoding. It makes no assertion about efficient decoding or exact finite-block equality.

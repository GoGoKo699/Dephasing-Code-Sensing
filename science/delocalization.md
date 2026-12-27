# Why a good encoder must spread out

[Model and theorem](README.md) · [Receiver information](readout.md) · [Sources](sources.md)

A large number of physical errors need to be correctable. They could, in principle, produce overlapping states. The missing constraint is on the distribution that would be seen by measuring the encoded maximally mixed state in the computational basis. This is a property of the code. The receiver never performs that destructive measurement.

## What saturating the fidelity bound implies

Pull the final Bell test back through the decoder to a positive contraction $`M`$ on $`R B`$. Trace preservation gives

```math
M=(\mathrm{id}\otimes\mathcal D^*)(\omega),
\qquad \mathrm{Tr}_R M=I_B/K.
```

Let $`\mu_j=\langle j|UU^\dagger|j\rangle/K`$. Write $`|v_j\rangle=|u_j\rangle_R|j\rangle_B`$ with $`u_j`$ the normalized conditional reference vector. Choose any unit vector when $`\mu_j=0`$. The vectors $`v_j`$ are orthonormal, and

```math
|\psi_x\rangle=\sum_j \sqrt{\mu_j}(-1)^{j\cdot x}|v_j\rangle,
\qquad f_x=\langle\psi_x|M|\psi_x\rangle.
```

The dot product is binary. Each diagonal element $`\langle v_j|M|v_j\rangle`$ is at most $`1/K`$ by the partial trace. Orthogonality of binary characters now gives a budget for the conditional success probabilities.

```math
\sum_x f_x=D\sum_j\mu_j\langle v_j|M|v_j\rangle
\le D/K=2^m.
```

For any fixed $`\epsilon\gt0`$, the successful mass on $`Z\gt b+\epsilon`$ is at most $`2^{m-nh-(b+\epsilon)\sqrt{nV}}=o(1)`$. Below that cutoff use $`f_x\le1`$. The central limit theorem followed by $`\epsilon\downarrow0`$ gives $`\limsup F_n\le\Phi(b)`$.

Equality in the limit forces

```math
\mathbb E[(1-f_X)\mathbf 1_{\{Z\le c\}}]\to0
\qquad(c\lt b).
```

Indeed, subtract this nonnegative loss from the preceding upper bound before taking the limits. This controls an average on each fixed band. It gives no uniform promise over individual errors.

## The diagonal bound

For every fixed $`\delta\gt0`$ put $`L=2^{\delta\sqrt n}`$ and

```math
s_j=D\mu_j,\quad H=\{j:s_j\ge L\},
\qquad u=\sum_{j\in H}\mu_j.
```

**Claim.** Under the optimality hypothesis, $`u\to0`$. In particular, a set of at most $`D2^{-c\sqrt n}`$ basis states has vanishing mass for every $`c\gt0`$. Use $`\delta\lt c`$ for the second assertion. The claim allows a highly nonuniform diagonal on smaller scales.

Choose a band of errors $`Q=\{b-\epsilon\lt Z\lt b-\epsilon/2\}`$ just below the decoding boundary. Its probability tends to a strictly positive constant. Let $`P_*=\max_{x\in Q}P(x)`$ for sufficiently large $`n`$. It is at most $`2^{-nh-(b-\epsilon)\sqrt{nV}}`$.

Write $`|\psi_x^H\rangle`$ for the unnormalized sum over $`j\in H`$. We will show that its successful mass on this band vanishes. The challenge is that a bound on the number of heavy coordinates alone does not account for the coherent signs in their superposition.

## Balancing the two factors

Put $`\eta=2\sqrt{pq}\lt1`$, $`\alpha=\eta/(1+\eta)`$ and $`\kappa=1-2\alpha\gt0`$. Let $`A`$ be the compression of $`M`$ to the vectors $`v_j`$ in $`H`$. On these indices let $`B_0`$ be diagonal with entries $`s_j^{\alpha/2}`$. On the whole cube put $`g(j)=\mathbf 1_H(j)s_j^{1-\alpha}`$. Define a matrix with rows in $`H`$ and columns in $`Q`$ by

```math
C_{jx}=\sqrt{g(j)P(x)/D}\,(-1)^{j\cdot x}.
```

The columns of $`B_0 C`$ are the heavy vectors weighted by $`\sqrt{P(x)}`$. The Hilbert–Schmidt inequality gives

```math
\begin{aligned}
S_H&=\sum_{x\in Q}P(x)\langle\psi_x^H|M|\psi_x^H\rangle\\
&=\mathrm{Tr}(B_0 A B_0 C C^\dagger)\\
&\le \|B_0 A B_0\|_2\,\|C C^\dagger\|_2 .
\end{aligned}
```

Here $`\|\cdot\|_2`$ on matrices uses the ordinary trace. For the first factor, average the two squares bounding $`s_i^\alpha s_j^\alpha`$ and use $`A^2\le A`$.

```math
\begin{aligned}
\|B_0 A B_0\|_2^2
&\le \sum_{j\in H} s_j^{2\alpha}(A^2)_{jj}\\
&\le K^{-1}\sum_{j\in H}s_j^{1-\kappa}\\
&\le (D/K)L^{-\kappa}u.
\end{aligned}
```

For the other factor use the uniform Fourier coefficients $`\widehat g(z)=D^{-1}\sum_j g(j)(-1)^{j\cdot z}`$. Squaring the entries of $`C^\dagger C`$ in absolute value gives

```math
\|CC^\dagger\|_2^2
=\sum_{x,y\in Q}P(x)P(y)\widehat g(x\oplus y)^2.
```

On this band $`P(x)P(y)\le P_*\sqrt{P(x)P(y)}`$. Extend the resulting nonnegative sum to all pairs. For fixed difference $`z`$ the overlap factors over sites.

```math
\sum_x\sqrt{P(x)P(x\oplus z)}=\eta^{|z|}.
```

An unchanged bit contributes one and a changed bit contributes $`2\sqrt{pq}`$. Applying the [scalar Bonami–Beckner inequality](sources.md) to $`g`$ gives

```math
\begin{aligned}
\|CC^\dagger\|_2^2
&\le P_*\sum_z\eta^{|z|}\widehat g(z)^2\\
&\le P_*\left(D^{-1}\sum_j |g(j)|^{1+\eta}\right)^{2/(1+\eta)}\\
&=P_* u^{2/(1+\eta)} .
\end{aligned}
```

The last equality explains the split of the amplitudes. The exponent $`(1-\alpha)(1+\eta)`$ is exactly one. The overlap is strictly below one because $`p\lt1/2`$.

## Return to the full state

As $`u\le1`$, the two bounds imply

```math
S_H^2\le (D/K)P_* L^{-\kappa}
\le 2^{(\epsilon\sqrt V-\kappa\delta)\sqrt n+o(\sqrt n)}.
```

Choose $`0\lt\epsilon\lt\kappa\delta/\sqrt V`$ before taking $`n`$ large. The right side tends to zero. The remaining part of each conditional state has squared norm $`1-u`$. Apply the triangle inequality to the concatenated vectors $`\sqrt{P(x)}\sqrt M|\psi_x\rangle`$ on the band to obtain

```math
\sqrt{\mathbb E[f_X\mathbf 1_Q]}
\le \sqrt{S_H}+\sqrt{(1-u)\Pr(Q)} .
```

The left side approaches $`\sqrt{\Pr(Q)}`$ up to a vanishing difference by fidelity saturation. Thus $`u\to0`$. This argument controls interference between the two parts without assuming the decoder measures which part occurred.

The [next step](readout.md) cuts off the heavy coordinates only in a norm estimate. The actual readout will depend solely on the code and the nominal flip distribution.

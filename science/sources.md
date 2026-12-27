# What the proof uses

[Science guide](README.md) · [Bibliography](../references/README.md) · [Source bridge](../learning/BRIDGE.md)

## From communication to an experiment on the output

[Tomamichel, Berta and Renes, Result 1, equation (6)](https://arxiv.org/pdf/1504.04617#page=4) give the dephasing coding expansion through the logarithmic correction in message size. Subtract their rate from one and multiply by the block length. Infidelity $`\varepsilon`$ corresponds to $`b=-\Phi^{-1}(\varepsilon)`$. The logarithmic correction disappears after division by $`\sqrt n`$. Their rate formula fixes the attainable fidelity at our scale. A success probability alone does not exhibit a measurement of the error count.

[Polyanskiy and Verdú](https://arxiv.org/abs/1309.0141) study output distributions of good classical codes. [Aytekin and colleagues](https://arxiv.org/abs/2601.11498) study convergence for transmitting classical information through quantum channels. Here the task is entanglement transmission. We need a coupling of a receiver statistic to the underlying phase-flip weight, including on the part of the distribution where recovery fails. An averaged output entropy would not give that coupling by itself.

## Reading the noise while protecting a state

[Fujiwara](https://arxiv.org/abs/1405.6267) uses existing syndrome data for in-operation estimation and decoding. Wagner and colleagues analyze [statistical identifiability and estimation](https://arxiv.org/abs/2010.02243) and give [conditions for inferring Pauli noise](https://arxiv.org/abs/2107.14252) from stabilizer measurements. Identifiability does not specify the fraction of information retained, and a general isometry need not come with any stabilizer checks.

A related [study of finite syndrome compression](https://arxiv.org/abs/2608.02333) describes information loss when grouping supplied outcomes. Here we start without a supplied syndrome and derive a compatible observable from saturation of the coding bound. The comparison to that study is limited to its abstract.

The [phase-flag memory model](https://github.com/GoGoKo699/Quantum-Flag-Memory-Capacity/blob/0b88319a623bb2f9d6a63e81c23c926480d1dae6/science/achievability.md) also uses binary checks to decode phase patterns, with extra quantum side information. In [syndrome readout calibration](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/c21b043b7ae90470a3388212e7b64d49693cf38e/science/precision.md) the estimated parameters describe imperfect measurement devices. Our only unknown is the physical phase-flip probability.

## Two proof ingredients

- The [Bonami–Beckner inequality](https://arxiv.org/pdf/0705.3806#page=2) is used in its scalar form. On the uniform binary cube the noise operator multiplies Fourier coefficients of degree $`k`$ by $`\rho^k`$. Its norm from $`L^{1+\rho^2}`$ to $`L^2`$ is at most one. Taking $`\rho=\sqrt{\eta}`$ and squaring gives exactly the inequality in [the diagonal estimate](delocalization.md). The weight $`\eta`$ comes from the overlap of the single-bit error distributions. The choice of how to split the amplitudes lets the estimate constrain successful recovery.
- [Universal hashing](https://doi.org/10.1016/0022-0000%2879%2990044-8) motivates [the upper bound](sharpness.md). We derive the full-rank matrix collision probability explicitly. The signed tail calculation needs the **same** probability for every unequal pair. Applying a one-sided bound to terms of either sign would be unjustified.

The contribution here is the receiver-only count measurement and the sharp minimum information it implies at fixed offset. The coding expansion, estimation from an existing syndrome, hypercontractivity and linear binning are established ingredients.

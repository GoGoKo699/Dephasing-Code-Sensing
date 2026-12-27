# Checking the noise information

[Project overview](../README.md) · [Scientific account](../science/README.md) · [Test program](check.py)

Run these commands at the repository root with Python 3.10 or newer. NumPy is the only third-party dependency. Skip the first command if a compatible version is already installed.

```sh
python3 -m pip install "numpy>=1.23"
python3 verification/check.py
```

A successful run prints the following lines.

```text
210 codes: exact syndrome Fisher fraction 415/931 to 9/17
Nonuniform isometry: collision and projection checks passed
Censored normal at b=0: 0.8183098862
```

## Can a receiver learn more than the syndrome?

The first check enumerates all 210 ordered full-rank binary matrices with two rows and four columns. Some matrices describe the same code with different check generators. The flip probability is one fifth throughout. Each code transmits two logical qubits.

For each matrix, the program groups the 16 error strings by syndrome and uses exact rational arithmetic to compute the probability of the most likely representative in each group and the Fisher information of the group labels. All information fractions use the complete flip record as their denominator. Counting collisions across the ensemble also checks that any two distinct errors agree in syndrome for exactly one fifth of the matrices.

Two calculations on the full Hilbert space test this description.

- The program constructs the encoding isometry, applies the physical phase patterns and pulls the logical Bell test through the recovery channel. It checks the fidelity for **every** pattern before averaging.
- On the encoded maximally mixed state, the channel multiplies each matrix element by a power of the single-qubit coherence factor. Differentiating these entries at fixed encoding and diagonalizing the output gives its quantum Fisher information. This agrees with the exact classical syndrome calculation.

The fractions in the first output line are finite examples. The asymptotic guarantee requires a sequence attaining the prescribed fidelity curve.

## Where do the other checks enter the proof?

A separate four-qubit example uses a complex isometry and a decoder generated with NumPy seed 513. It tests the decoder's partial trace and fidelity budget. It then isolates the computational-basis probabilities above the uniform value, retaining their original mass. Direct matrix multiplication and a Walsh transform give the same weighted collision term. A second cutoff tests the weighted factorization in the [diagonal estimate](../science/delocalization.md) on the band of weights one and two. The program reconstructs the heavy amplitudes, compares their direct success with the matrix trace and checks both norm bounds. It also tests the rank estimate with the heavy amplitudes removed **before** projection onto the no-error image.

The final check integrates the Gaussian score separately on the resolved region and on the single overflow outcome for thresholds −1, 0 and 1. The overflow contributes the squared derivative of its probability divided by that probability. Dropping that outcome would lose part of the available information. Each integral uses Simpson's rule with 4,096 subintervals and an outer cutoff at 12 standard deviations.

The floating-point comparisons use an absolute tolerance of 1e−10. They check specific identities and numerical normalizations. The [proofs](../science/README.md) supply the limiting disturbance estimate, the uniform bounds across codes and the existence of a sequence attaining the information minimum.

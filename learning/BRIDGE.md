# From a Bell test to a noise measurement

[Milestones](MILESTONES.md) · [Science guide](../science/README.md) · [Overview](../README.md)

The starting point is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The links below point to the [author's PDF](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Follow the section numbers when a viewer ignores the page links.

## One transmission, two observers

Imagine sending half an entangled pair through a noisy device. Someone holding both halves after decoding can test the pair. The receiver holds only the transmitted half.

Suppose the device applies a random phase flip to one half of an unencoded Bell pair. With both halves a Bell measurement separates the two possible patterns exactly. On the receiver's half the state is maximally mixed for either pattern. No receiver measurement can tell them apart. This is why a probability of passing a reference-assisted test cannot be used as a receiver readout.

The result here finds a consequence of **saturating** the best possible Bell acceptance probability at a prescribed dimension. It needs the structure of many independently flipped qubits.

## Translate the textbook conventions

| Read in Watrous | Use in this project |
|---|---|
| [§§2.1–2.2, registers and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=66) | Keep the purifying reference R distinct from the received block B. Encoding the maximally mixed logical state gives the code projector divided by K. Each error conjugates that projector by a phase pattern. |
| [§2.3, measurements](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=108) | A positive effect predicts an outcome probability. An instrument also specifies the conditional state. Projectors onto differences of nested subspaces give both. |
| [§3.1, discrimination](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=132) | A test can separate two count bands only if the received states carry distinguishable evidence. Trace distance bounds the change in every subsequent test probability. |
| [§3.2, especially Definition 3.30](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=168) | Use the maximally mixed density operator in the mapping fidelity. Watrous uses root fidelity. Our Bell acceptance probability is its square. Theorem 3.33 relates fidelity and trace distance. |
| [§8.2.1, capacity definitions](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=520) | Distinguish entanglement transmission from sending classical labels. We fix a nonzero limiting error and track a correction of order the square root of the block length. The first-order capacity alone omits this scale. |

## The step from transmission to statistics

Suppose two errors have nearly the same weight. Confusing them can change the logical state completely, yet hardly change a noise estimate. Conversely, if many weights become indistinguishable, a receiver may still know that all of them exceeded one cutoff. The frequency of that coarse outcome depends on the physical error rate.

Read the [model](../science/README.md) and the [central example](../science/limits.md). The standardized count is the score of the hidden pattern in units of its standard deviation. Conditioning that score on a measurement outcome gives the observable score. Its second moment determines the retained information.

## Three steps supplied by the research

1. **Rule out concentration.** Expand the encoded Bell state in computational coordinates. The phase signs form binary characters. The [diagonal estimate](../science/delocalization.md) combines the decoder's trace budget with a scalar inequality for those characters. The [source note](../science/sources.md) states the inequality and normalization.
2. **Build one gentle test.** The [readout proof](../science/readout.md) shows why heavier errors rarely land in a span of light error images, even when decoding fails. Nested cuts act as one measurement.
3. **See why the bound stops there.** The [attaining codes](../science/sharpness.md) turn the receiver state into orthogonal syndrome blocks. Their collision calculation removes score fluctuations inside the upper tail. The [four-qubit checks](../verification/README.md) illustrate the exact syndrome reduction before taking any limit.

The [milestone map](MILESTONES.md) arranges these steps by dependency. The coding expansion and hypercontractive inequality have their own [primary references](../references/README.md).

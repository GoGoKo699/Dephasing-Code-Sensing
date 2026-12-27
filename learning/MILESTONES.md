# How much noise can a good quantum code reveal?

[Source bridge](BRIDGE.md) · [Science guide](../science/README.md) · [Limits and examples](../science/limits.md)

The first **11 milestones** connect two ways of judging one transmission, by the entanglement it preserves and by the information it reveals about noise. The remaining **19 milestones** follow the longer argument from optimal recovery to a gentle measurement, then construct codes that show why the guarantee is sharp. The proof pages carry the detailed estimates.

Section numbers refer to John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) (2018). The [source bridge](BRIDGE.md) translates the quantum conventions. The linked project pages supply the statistical arguments and identify the [research sources](../science/sources.md).

## Phase I · Background and preliminaries

### M01 · What does one phase flip do?

Track how the Pauli phase operator changes a superposition in the computational basis. In the Hadamard basis the same operation exchanges the two labels. These two descriptions will drive separate proofs.

**Starting point** · §§2.1–2.2 · [Experiment](../science/README.md#the-experiment) · [Hadamard labels](../science/sharpness.md#a-syndrome-that-exhausts-the-receivers-information)

### M02 · Where is the error record?

Describe a block of independent flips as a mixture of unitary operations indexed by binary patterns. The receiver sees the average state. Keeping the pattern as a mathematical variable lets us judge how much of it a measurement reveals.

**Builds on M01** · §2.2 · [Experiment](../science/README.md#the-experiment)

### M03 · Whose state is being protected?

Encode one half of a maximally entangled pair by an isometry. Trace out the inaccessible half to obtain the normalized code projector. This fixes the receiver's input even though transmission quality is judged on both halves.

**Builds on M01–M02** · §§2.1.3, 2.2 · [Experiment](../science/README.md#the-experiment)

### M04 · What does successful decoding mean?

Use the decoded Bell test to assign a success probability to each error pattern. Averaging gives entanglement fidelity in the squared-overlap convention. The receiver cannot consult the test outcome to infer which errors occurred.

**Builds on M02–M03** · §3.2, Definition 3.30 · [Fidelity criterion](../science/README.md#the-experiment)

### M05 · When is a measurement gentle?

Separate the classical measurement outcome from the quantum state left for decoding. Explain why small trace distance after forgetting the outcome bounds the change in Bell-test probability, including when the reference stays entangled.

**Builds on M03–M04** · §§2.3, 3.1–3.2, Theorem 3.33 · [Disturbance](../science/readout.md#one-compatible-measurement)

### M06 · Why count flips?

Group patterns by Hamming weight. At a fixed flip probability between zero and one half, every extra flip adds the same positive amount of self-information in bits. Centering and scaling this count produces a variable with unit variance.

**Builds on M02** · [Coding window](../science/README.md#the-coding-window)

### M07 · How informative would a complete record be?

Differentiate the natural log of a pattern probability. Its derivative, the score, is proportional to the standardized count. The score's second moment gives the full Fisher information and fixes the denominator for every receiver comparison.

**Builds on M06** · [Score identity](../science/readout.md#from-a-readable-count-to-fisher-information)

### M08 · How much of that score can a measurement retain?

Hold the encoder and measurement fixed as the physical noise rate varies. Derive the outcome score by averaging the pattern score conditional on the outcome. Least-squares prediction now provides a way to lower-bound retained information.

**Builds on M05, M07** · §2.3 · [Conditional score](../science/readout.md#from-a-readable-count-to-fisher-information)

### M09 · What sets the width of the coding transition?

Compare the redundancy in qubits with the mean self-information of the noise. A change of one standard deviation in that information costs order square root of the block length. The offset b measures redundancy in these units.

**Builds on M03, M06** · §8.2.1 · [Coding window](../science/README.md#the-coding-window) · [Coding benchmark](../science/sources.md)

### M10 · What does a single overflow symbol tell us?

Imagine observing a standard normal draw exactly up to b and receiving one common symbol above it. Use the upper tail's conditional mean to predict the missing score. Its positive value explains why the overflow symbol contributes information.

**Builds on M08–M09** · [Normal comparison](../science/readout.md#from-a-readable-count-to-fisher-information)

### M11 · What must the receiver and the code achieve together?

State the experiment from preparation to final test. At a fixed noise rate and offset, assume the code reaches the optimal limiting fidelity. Ask what noise information every such code must reveal through a measurement that preserves this limit, and what example could prove sharpness. Test the role of optimality on a computational basis code of the same dimension.

**Builds on M04–M05, M08–M10** · §8.2.1 · [The result](../science/README.md#the-result) · [Dimension counterexample](../science/limits.md#why-the-fidelity-hypothesis-matters)

## Phase II · Narrative and innovation

### M12 · How does the decoder constrain all patterns at once?

Pull the Bell test back through the decoder. Trace preservation fixes the partial trace of this positive test. Summing over phase patterns cancels unequal basis coordinates, giving a bound on the sum of the conditional success probabilities.

**Builds on M01, M04, M11** · §§2.2–2.3 · [Fidelity budget](../science/delocalization.md#what-saturating-the-fidelity-bound-implies)

### M13 · Which errors must a boundary code correct?

Use the success budget to discard successful mass a fixed distance above b. The normal limit then forces vanishing average loss on any fixed band strictly below b. Individual errors within that band can still fail.

**Builds on M06, M09, M12** · [Saturation](../science/delocalization.md#what-saturating-the-fidelity-bound-implies)

### M14 · Can an encoder concentrate on a tiny set of basis states?

Identify the diagonal weights of the maximally mixed code state. Isolate coordinates whose weights exceed the uniform value by an exponential in the square root of block length. The challenge is to bound their coherent contribution on a band where recovery succeeds.

**Builds on M03, M13** · [Diagonal bound](../science/delocalization.md#the-diagonal-bound)

### M15 · How do the decoder and the error law enter separate estimates?

Split the heavy amplitudes between a weighted compression of the Bell test and a matrix of phase signs. Use the Hilbert–Schmidt inequality and the test's partial trace to see where a penalty for concentration enters the first factor.

**Builds on M12, M14** · [Two factors](../science/delocalization.md#balancing-the-two-factors)

### M16 · Why does an imbalance between flips and nonflips matter?

Group pairs of patterns by their binary difference. Each changed bit reduces the overlap of the two shifted probability laws. Explain how the scalar Bonami–Beckner inequality turns this decay into a bound on the second factor, using the same total heavy mass as the first.

**Builds on M02, M15** · [Fourier estimate](../science/delocalization.md#balancing-the-two-factors) · [Inequality source](../science/sources.md)

### M17 · What forces the heavy mass to vanish?

Choose the successful band close enough to b for the concentration penalty to dominate. Bound the interference between heavy and remaining amplitudes by the triangle inequality. Since the full band is recovered almost perfectly on average, the remaining coordinates must carry almost all the norm.

**Builds on M13–M16** · [Return to the full state](../science/delocalization.md#return-to-the-full-state)

### M18 · What can a small receiver subspace capture?

Cut off heavy coordinates in the proof before applying an arbitrary receiver projector. Track why this order matters for noncommuting projections. The decoder test and phase cancellation now bound total projected success in terms of the projector's rank.

**Builds on M12, M17** · [Rank estimate](../science/readout.md#a-rank-bound-in-the-recoverable-region)

### M19 · How does a success bound become a bound on false positives?

Insert the decoder test and its complement into the projector probability. On a recoverable band above the proposed cut, the failure term is small and each individual pattern is too unlikely to overcome the rank bound. This estimate holds uniformly over projectors of the allowed rank.

**Builds on M13, M18** · [Recoverable bands](../science/readout.md#a-rank-bound-in-the-recoverable-region)

### M20 · How can the argument reach errors the decoder fails to correct?

Introduce hypothetical extra flips with probability proportional to the inverse square root of block length. Their signed changes shift the standardized count by an almost deterministic amount. Conjugating the receiver test by each extra pattern preserves its rank.

**Builds on M06, M19** · [Shifting the band](../science/readout.md#carrying-the-bound-past-the-threshold)

### M21 · Why does a shifted experiment constrain the original experiment?

Use the bounded second moment of the likelihood ratio to transfer a small acceptance probability back to the design law. Cover a bounded interval with finitely many shifted bands, then control the far tail by the count variance. No extra physical flips are required.

**Builds on M09, M20** · [Transfer to the original law](../science/readout.md#carrying-the-bound-past-the-threshold)

### M22 · Which projector tests a count threshold?

Span the code images of all errors at or below a cut strictly below b. Count those patterns using their minimum probability to verify the rank condition. Exact acceptance below the cut and rejection beyond a narrow strip give vanishing classification error.

**Builds on M06, M18–M21** · [Span test](../science/readout.md#one-compatible-measurement)

### M23 · How can many cuts be measured on one block?

Use the nesting of the spans to construct mutually orthogonal increments and a final complement. Bound the chance of reporting the wrong bin for a fixed grid. This turns separate threshold arguments into one physical receiver measurement.

**Builds on M05, M22** · §2.3 · [Compatible measurement](../science/readout.md#one-compatible-measurement)

### M24 · How finely can one read the count while preserving entanglement?

Relate the correct bin probability to trace distance for each conditional pure state. Average over errors, then refine the grid slowly enough to retain this bound. The recovered quantity is the standardized count capped at b, with vanishing error in probability. Use appended qubits in the ground state to explain how the exact integer count can remain hidden.

**Builds on M05, M23** · §§3.1–3.2 · [Refinement and disturbance](../science/readout.md#one-compatible-measurement) · [Hidden flips](../science/limits.md#why-the-exact-count-can-remain-hidden)

### M25 · How does gentle readout imply a Fisher guarantee?

Replace the overflow report by the normal tail mean for score prediction. Use the fourth moment to control clipping and the grid error bound to control wrong bins. Mean-square approximation now justifies taking the limit in the prediction bound.

**Builds on M08, M10, M24** · [Information lower bound](../science/readout.md#from-a-readable-count-to-fisher-information)

### M26 · Which codes give the receiver only a syndrome?

Encode into the Hadamard labels in the kernel of a full-rank binary check matrix. Show that the received state is maximally mixed inside each syndrome sector. Every receiver measurement can then be simulated from the syndrome by a noise-independent procedure.

**Builds on M01, M03, M08** · §§2.1–2.3 · [Syndrome sufficiency](../science/sharpness.md#a-syndrome-that-exhausts-the-receivers-information)

### M27 · Why do random checks attain the fidelity boundary?

Translate an incorrect guess into a traceless permutation of the logical basis. Count the collision probability of two patterns under a random full-row-rank check matrix. This recovers almost all low self-information patterns, while too few bins exist to recover much high self-information mass.

**Builds on M04, M09, M26** · [Decoding and collisions](../science/sharpness.md#which-errors-can-be-identified)

### M28 · Why can information within the upper tail disappear?

Center the score inside the high region. Equal collision probabilities cancel cross terms in the expected sum of squared signed bin masses. Use the resulting bound and the low-pattern error bound to select one deterministic sequence that satisfies both requirements. Apply the same collision argument to two disjoint high bands to explain why a receiver can lose the ability to distinguish them.

**Builds on M07–M08, M27** · [Tail cancellation](../science/sharpness.md#how-much-information-remains-in-the-high-region) · [Indistinguishable bands](../science/limits.md#why-the-upper-tail-can-be-indistinguishable)

### M29 · Why does the lower bound equal the worst attainable optimum?

Predict the standardized count from a unique low pattern or a common tail mean. Control false identifications, the thin transition strip and the unresolved score inside the tail. Compare the resulting limit for the best receiver measurement with the universal gentle guarantee.

**Builds on M25–M28** · [Matching information](../science/sharpness.md#a-single-limiting-score) · [Finite checks](../verification/README.md)

### M30 · What do 50% fidelity and 81.83% information mean together?

At zero offset, separate the information from resolved counts and from overflow. Explain why optimal transmission forces this minimum for every isometric code sequence, how one family attains it, and why the result leaves room for more informative codes. Keep the reference inaccessible, the noise parameter local and the measurement cost unrestricted when interpreting the claim.

**Builds on M11, M17, M21, M24–M25, M29** · [Theorem](../science/README.md#the-result) · [Limits and examples](../science/limits.md) · [Prior work](../science/sources.md)

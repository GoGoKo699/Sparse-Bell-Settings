# How often locality fails

[Science guide](README.md) · [Checks](../verification/README.md)

## The law

Write qₗ for the probability that the [path test](completion.md) fails on one simple cycle of length ℓ, with ℓ fresh uniform axes. Equivalently integrate its zero-one indicator against the product of ℓ normalized spherical area measures. For every fixed 0 < c ≤ 1.0001, the limiting probability that no local completion exists is

> 1 − exp(−Λ),      Λ = Σ over even ℓ ≥ 4 of c\^ℓ qₗ / ℓ.

The sum is positive and finite. Four coplanar CHSH-optimal directions violate strictly, hence so does a set of positive spherical measure. On a path, revealing directions one at a time gives independent d uniform on [0,1/2] because a fresh scalar product is uniform on [−1,1]. A violating cycle requires S < 1 regardless of its preferred parity. Ignoring its closing edge gives qₗ ≤ 2^(ℓ−1)/(ℓ−1)! by a simplex volume bound.

### Why no residual branched graph survives

First bound the number of vertices remaining after leaf removal alone. For any fixed t, expose a vertex neighborhood to depth t+1. Its limit is a Poisson(c) branching tree with alternating sides. Indeed at any bounded explored size the probability of a collision is O(1/n), while the offspring counts converge by the binomial law. Truncating the exposed size first is valid by the bounded expected size for fixed depth. Two uniform roots converge jointly to independent such trees by the same argument. Thus the empirical survival fraction after a fixed number of parallel leaf rounds converges in probability to the tree probability, by the second moment.

Starting at u₀ = 1, a neighbor sends support past its parent if at least one other branch survives, giving uₜ₊₁ = 1−exp(−cuₜ). A root needs two such branches. Its survival probability is 1−(1+cuₜ)exp(−cuₜ). The decreasing sequence converges to a fixed point u. If positive, −ln(1−u) = cu ≥ u + u²/2, hence u ≤ 2(c−1). At c ≤ 1.0001 the limiting root probability is at most (cu)²/2, below 3 × 10⁻⁸. Choose t fixed and large. Among both sides together fewer than δn vertices remain with probability tending to one, for δ = 10⁻⁶. This upper bound applies also after further deletions.

Suppose v branch vertices remain. At least h = ceil(3v/2) distinct internally disjoint paths connect them. Choose any h and orient each. Conditional on the branch axes, a candidate path with k internal vertices has at most n^k choices of internal labels, after its ordered endpoints are specified. Its probability of being present and having S < 1 is at most

> (c/n)\^(k+1) 2\^k / k!.

Ignore the last edge cost for this bound. Internal axes on distinct paths are independent and the paths use disjoint edge sets. This argument includes a path returning to its starting vertex. Count only valid simple paths or loops when applying the probability bound, then overcount their label choices. Summing over k gives K/n per ordered endpoint pair, where K = c exp(2c). Divide by h! because every unordered collection has at least that many ordered descriptions. A union bound for this v is at most

> (2en/v)\^v (e v² K/(nh))\^h  ≤  \[300 √(v/n)\]\^v

for v ≤ δn in the stated range. The bracket is at most 0.3 and tends to zero for fixed v. Summing by dominated convergence rules out every nonempty residual branched graph. The argument never assumes that the paths selected by the deletion procedure are independent.

### Counting the violations

For ℓ = 2j the number of undirected cycles on the complete setting graph is (n falling j)²/ℓ, by cyclic ordering and reversal. Each contributes probability (c/n)^ℓ qₗ. For any fixed length cutoff the total violating count tends to a Poisson law with the corresponding truncated mean. In each fixed factorial moment, disjoint cycles give the product of their limits. A connected union of distinct overlapping cycles has more edges than vertices and contributes O(1/n) in total for each fixed shape. Axis tests cannot increase the occurrence probabilities. These factorial moments determine the Poisson limit. The expected omitted count is bounded uniformly by the tail of the convergent simplex series above. Let the cutoff increase. Since a violation anywhere is conclusive and the only other obstruction has vanishing probability, this proves the law.

## A different test at high mean degree

For fixed c ≥ 1000, weight each retained edge by xᵢⱼ. The quantum score is the sum of xᵢⱼ² over retained pairs. A deterministic local table has score the sum of xᵢⱼ Aᵢ Bⱼ. Before sampling edges the mean square over the full table tends to 1/3 by convergence of the two empirical second-moment matrices. The largest classical score divided by n² is at most 1/4 + o(1) with high probability. Indeed the largest length of an average of signed aᵢ is the supremum over unit directions w of the average of |w·aᵢ|. This converges to 1/2 by a fixed fine net, the law of large numbers and the unit Lipschitz bound. The same holds for the other side.

Conditional on the directions, edge sampling multiplies expectations by c/n. For each local assignment the variance is at most cn and each centered summand has magnitude at most one. Bernstein’s upper tail bound for a deviation cn/16 is at most exp(−cn/524). Even after multiplying by 4^n assignments this vanishes. The quantum score differs from its conditional mean by o(cn) in probability by its variance bound. Since 1/4 + 1/16 < 1/3, nonlocality follows.

The weighted test uses the supplied directions to choose a separating linear functional. The cycle test needs only the exact observed correlations. Neither analysis prices finite experimental shots. The constants delimit proven regimes and carry no claim of locating a sharp collective transition.

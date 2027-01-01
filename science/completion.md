# Completing a partial Bell table

[Science guide](README.md) · [Next](probability.md)

## Locality as one joint assignment

On fresh singlets, choose independent uniform axes aᵢ and bⱼ on the ordinary two-sphere, once for each of the n settings per laboratory. Retain each cross pair independently with probability c/n independently of the axes. A retained pair has fair binary outcomes with correlation xᵢⱼ = −aᵢ·bⱼ. The data are exact. A missing entry imposes no constraint. No question is selected using the outcomes.

Locality is equivalent to a joint law of one sign per vertex giving the prescribed edge expectations. Shared randomness can include each party’s private random seeds, so local strategies give such a law. Conversely sample a sign table before the trial and report the sign of the chosen setting. A common independent fair sign restores fair marginals without affecting products. For fair binary outcomes the correlation determines the pair law.

For an edge use its preferred product sign s = sign(x), breaking a zero tie positively. The probability of the other product must be d = (1−|x|)/2. Call this event an error. On a path the endpoint product equals the product of preferred signs times the parity sign of the errors.

## An exact path test

Let S be the sum of d along a nonempty path and m their maximum. The attainable probabilities of odd parity, allowing arbitrary dependence of the errors, form the interval

> `[max(0, 2m−S), min(1,S)].`

Start with a single edge. If the previous odd probability is y, adjoining an error of probability p gives every value between |y−p| and 1−|1−y−p|, by varying the overlap of two events. The union over y is an interval by convexity. Its lower bound is the distance of p from the previous interval. Its upper bound equals 1 minus the distance of 1−p from that interval. Since p ≤ 1/2 and the previous lower endpoint is at most 1/2, substitution gives the formula. This recursion constructs a joint distribution by conditioning each new bit on the old parity.

For a cycle, consistency requires odd parity if the product of preferred signs is negative, and even otherwise. Thus a negative cycle violates locality exactly when S < 1. A positive cycle violates exactly when 2m > S. This also handles ties. In the feasible case fix the first sign fairly and propagate the sampled products. The cycle closes.

## Why a path can disappear

Delete leaves repeatedly, since any edge out to a leaf can be sampled conditionally on its neighbor. In the remaining graph, remove a path whose internal vertices have degree two whenever S ≥ 1. Its endpoints may coincide. Any assignment law on the retained vertices extends over this path. Conditional on each endpoint product, choose the corresponding fixed-parity construction above. Both constructions realize the same error probabilities d, so mixing them preserves every edge. Propagate from the first endpoint. The resulting edge expectations are correct and a final global sign flip can symmetrize every marginal.

Repeat the deletions and set aside components consisting of single cycles for the exact test. The process cannot introduce new edges. A nonlocal graph without a violating simple cycle would have to leave a graph with branch vertices of degree at least three, connected through internally disjoint paths with S < 1. Loops and parallel paths are allowed in this description. The next argument excludes this obstruction with high probability in a range extending past c = 1.

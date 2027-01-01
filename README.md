# Bell nonlocality from a sparse table of settings

Two laboratories each have n random spin settings. If they know only a random selection of setting pairs, when can they rule out every local explanation?

**Even just above the point where a giant connected component appears, a random table of singlet correlations has a positive limiting probability of admitting a local model. Violating cycles give the exact limiting law there.**

| Regime | Result |
| --- | --- |
| Mean degree c fixed, 0 < c ≤ 1.0001 | The limiting violation probability is one minus the exponential of a negative cycle sum. |
| c ≥ 1000 fixed | A weighted sum of all retained correlations detects nonlocality with probability tending to one. |

Each cross pair is retained independently with probability c/n. We study exact probability tables and independent uniform directions on the sphere. The two sufficient ranges leave the intermediate transition open.

## Reading routes

- [Scientific account](science/README.md) · [Completing a partial Bell table](science/completion.md) · [How often locality fails](science/probability.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. The check compares a recursive parity interval with the closed form on a rational grid and constructs both endpoint couplings at the deletion boundary.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

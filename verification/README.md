# Finite checks

[Scientific account](../science/README.md) · [Source](check.py)

Use Python 3.10 or newer and its standard library. From the repository root, run

> `python3 verification/check.py`

Expected output

> `Path intervals and endpoint couplings verified`

The check compares a recursive parity interval with the closed form on a rational grid and constructs both endpoint couplings at the deletion boundary. The assertions cover the examples in the code. See the linked proofs for the general statements and limits.

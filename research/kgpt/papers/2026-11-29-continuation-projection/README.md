# Continuation, Projection and Spectral Selection in KGPT

Original internal manuscript date: **29 November 2026**.
First open-source research-source release: **December 2026**.

Author: Kevin Heim (as listed in the manuscript).
Status: public research draft, **not yet independently peer reviewed**.

The source `main.tex` is transferred byte-for-byte from the specified
private Git source revision by the publication script; `test_model.py`
contains the corresponding standalone standard-library regression checks.

Reproduce checks:

```sh
python3 test_model.py
```

Build a PDF on a machine with a LaTeX distribution:

```sh
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

Paper claims are conditional on its model and assumptions. No theorem here
claims to settle RH/GRH, abc, Vojta, emergent geometry or a physical theory.
Refer to the root proof-status record and independent review request.

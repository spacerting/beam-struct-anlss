# Aerospace Beam Structural Analysis

Euler-Bernoulli beam utilities for preliminary structural calculations: simply supported
beam deflection under a central point load, maximum bending stress, and a simple section
property calculator.

```bash
python -m pip install -e .
python examples/wing_spar_idealisation.py
pytest
```

This is a teaching/preliminary tool. It does not replace FEA, detailed load derivation,
fatigue assessment, joints, buckling or certification substantiation.

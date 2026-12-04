# AeroBeam — Aerospace Beam Structural Analysis

An educational Euler–Bernoulli beam calculator with both a Python package and a browser-based interface. The web application runs entirely in the browser: no Python installation, server, build step or third-party JavaScript dependency is required.

## Run it on GitHub Pages

1. Create a GitHub repository named `aerospace-beam-structural-analysis` and upload **all files in this folder** to the repository root.
2. In the repository, open **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**.
4. Select branch `main` and folder `/ (root)`, then press **Save**.
5. After GitHub finishes deployment, the application will be available at `https://YOUR-USERNAME.github.io/aerospace-beam-structural-analysis/`.

The root `index.html` is the live application entry point. GitHub Pages serves it automatically; no GitHub Actions workflow is required.

## Browser calculator model

Simply supported, prismatic rectangular beam with a central point load:

- Second moment of area: `I = b h³ / 12`
- Section modulus: `Z = I / (h/2)`
- Maximum bending moment: `Mmax = P L / 4`
- Maximum deflection: `δmax = P L³ / (48 E I)`
- Maximum bending stress: `σmax = Mmax / Z`
- Support reaction: `R = P / 2`

The interface displays calculated outputs and schematic shear-force, bending-moment and deflection diagrams. Inputs are converted internally to SI units.

## Python package

```bash
python -m pip install -e .
python examples/wing_spar_idealisation.py
pytest
```

## Scope and limitations

Linear-elastic Euler–Bernoulli theory; small deflection; static loading; ideal simple supports; rectangular, constant cross-section. The diagrams are schematic. This is a preliminary educational tool, not a validated FEA solver or airworthiness substantiation. It does not assess shear deformation, stress concentrations, fatigue, buckling, joints, composite laminate behaviour, dynamic loads or failure criteria.

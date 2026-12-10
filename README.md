# Mathematics Learning Journey — Birth to PhD

An end-to-end, standard-library-only Python and Jupyter curriculum mapping every developmental stage and mathematical branch from [Mathematics Learning Journey.pdf](Mathematics%20Learning%20Journey.pdf), [The Mathematics Learning Path.png](The%20Mathematics%20Learning%20Path.png), and [The Mathematics Learning Path.svg](The%20Mathematics%20Learning%20Path.svg).

## Unified Top-Level Lab, Workbook & Vector Posters (Birth to PhD)

- **`mathematics_learning_journey_lab.py`** — Single-file amalgamated Python laboratory combining all 9 chronological stages (`0–3` through `24–30+`, 105 modules) with a two-tier interactive explorer, `--all` grand tour, `--stage <1..9>`, `--lesson <N>`, `--map`, and `--self-test`.
- **`mathematics_learning_journey_workbook.ipynb`** — Complete Birth-to-PhD illustrated Jupyter workbook with a panoramic SVG roadmap and inline vector SVG illustrations for every stage.
- **`The Complete Mathematics Learning Journey (All Ages).png`** — 5120×4263 (21.8 MP) stitched mega-poster combining all 9 chronological stage infographics (`0–3` through `24–30+`).
- **`The Complete Mathematics Learning Journey (All Ages).svg`** — 5120×4266 infinitely scalable pure-vector 3×3 mega-poster combining all 9 chronological stage vector posters (`0–3` through `24–30+`).
- **`The Mathematics Learning Path.svg`** — 1200×1260 pure-vector Birth-to-PhD winding-road overview poster (alongside the untouched original `The Mathematics Learning Path.png`).

```bash
python mathematics_learning_journey_lab.py              # interactive Birth-to-PhD explorer
python mathematics_learning_journey_lab.py --all        # run all 9 stages (105 modules)
python mathematics_learning_journey_lab.py --stage 5 --lesson 2
python mathematics_learning_journey_lab.py --self-test  # verify all 54 checks across Stages 1-9
```

## Stage Packs

| Stage | Age Band | Folder | Python Lab | Jupyter Workbook | Infographic (PNG) | Vector Poster (SVG) |
|---|---|---|---|---|---|---|
| Level 1 | Birth – 3 | `0 to 3` | `birth_to_3_math_play_lab.py` | `level1_birth_to_3_mathematics_workbook.ipynb` | `a_bright_colorful_infographic_poster_in_a_friendl.png` | `Level 1 Mathematics Learning Path.svg` |
| Level 2 | 3 – 6 | `3 to 6` | `level2_age3_6_math_lab.py` | `level2_age3_6_mathematics_workbook.ipynb` | `a_bright_colorful_educational_infographic_poster.png` | `Level 2 Mathematics Learning Path.svg` |
| Level 3–4 | 6 – 10 | `6 to 10` | `level4_age6_10_math_lab.py` | `level4_age6_10_mathematics_workbook.ipynb` | `level4_age6_10_infographic.png` | `Level 3-4 Mathematics Learning Path.svg` |
| Level 5 | 10 – 13 | `10 to 13` | `level5_age10_13_math_lab.py` | `level5_age10_13_mathematics_workbook.ipynb` | `Level 5 Mathematics Learning Path.png` | `Level 5 Mathematics Learning Path.svg` |
| Level 6 | 13 – 16 | `13 to 16` | `level6_age13_16_math_lab.py` | `level6_age13_16_mathematics_workbook.ipynb` | `Level 6 Mathematics Learning Path.png` | `Level 6 Mathematics Learning Path.svg` |
| Level 7 | 16 – 18 | `16 to 18` | `level7_age16_18_math_lab.py` | `level7_age16_18_mathematics_workbook.ipynb` | `Level 7 Mathematics Learning Path.png` | `Level 7 Mathematics Learning Path.svg` |
| Level 8 | 18 – 22 | `18 to 22` | `level8_age18_22_math_lab.py` | `level8_age18_22_mathematics_workbook.ipynb` | `Level 8 Mathematics Learning Path.png` | `Level 8 Mathematics Learning Path.svg` |
| Level 9 | 22 – 24 | `22 to 24` | `level9_age22_24_math_lab.py` | `level9_age22_24_mathematics_workbook.ipynb` | `Level 9 Mathematics Learning Path.png` | `Level 9 Mathematics Learning Path.svg` |
| Level 10 | 24 – 30+ | `24 to 30` | `level10_age24_30_math_lab.py` | `level10_age24_30_mathematics_workbook.ipynb` | `Level 10 Mathematics Learning Path.png` | `Level 10 Mathematics Learning Path.svg` |

## Mathematical Knowledge Map Coverage

- **Foundations:** logic, tautologies, quantifiers, sets, relations, mappings, direct/contradiction/induction proofs, number systems (`0 to 3` through `24 to 30`).
- **Algebra:** equations, quadratics, polynomials, factorisation, complex numbers, matrices, determinants, RREF, Gram-Schmidt, eigenvalues, groups, rings, ideals, Sylow theory, finite fields (`6 to 10` through `24 to 30`).
- **Analysis:** limits, derivatives, integrals, epsilon-N, Darboux/Riemann integration, measure & Lebesgue theory, Banach/Hilbert spaces, Cauchy-Riemann, complex residues, conformal maps, Fourier DFT & Parseval (`16 to 18` through `24 to 30`).
- **Geometry & Topology:** 2D/3D shapes, symmetry, compass constructions, circle theorems, coordinates, conics, 2D/3D vectors, curvature, stereographic manifolds, finite topologies, simplicial Betti numbers, discrete Gauss-Bonnet, algebraic varieties over `F_p` (`0 to 3` through `24 to 30`).
- **Discrete Mathematics:** counting, combinatorics, Binomial Theorem, inclusion-exclusion, graph BFS, bipartiteness, Kruskal MST, recurrences, primes, divisibility, CRT, Pell's equation, zeta/Euler product, elliptic curves (`6 to 10` through `24 to 30`).
- **Probability & Statistics:** data charts, mean/median/mode, quartiles/IQR, Bayes' theorem, Binomial distribution, LLN, CLT, z-tests & confidence intervals, Markov chains, random walks, GBM SDEs, Hoeffding bound, MLE & chi-square inference (`3 to 6` through `24 to 30`).
- **Applied & Computational Mathematics:** bisection, Newton-Raphson, RK4 harmonic oscillator & SIR modelling, 1D Heat PDE, convex projected gradient descent, 1D advection, viscous Burgers fluid equation, variational arc-length minimization (`16 to 18` through `24 to 30`).

## Running Any Pack

Every Python lab runs on **Python 3 standard library only** (`pip install` not required), and all 9 Jupyter workbooks include pre-rendered inline vector **SVG illustrations** alongside runnable code and worked examples:

```bash
python "<folder>/<lab_script>.py"
```

All 9 labs support `--all`, `--lesson <N>`, and `--self-test` for non-interactive demonstrations and automated checks.

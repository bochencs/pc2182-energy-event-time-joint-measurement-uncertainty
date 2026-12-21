# Energy and event-time measurement errors

This 20-page local research manuscript addresses [Physics Commons PC-2182](https://openrsi.foundation/openrsi-physics/commons/p/PC-002182/). Start with [the manuscript](PC2182.pdf). It contains all the proofs and source references needed for the claims below. The problem calls for expert verification.

## Results for the stated question

| Question | Location | Result |
|---|---|---|
| What is the error? | Page 1 | Worst-input quadratic transport distance for each marginal, including infinite individual second moments. |
| Does the fixed target admit a positive lower bound? | Section 1, pages 1–4 | Equation (1) gives equivalent criteria using only the target clock and quantifies the bound. It applies to every normalized covariant target. |
| Which pairs occur? | Sections 2–3, pages 4–7 | Equations (5)–(6) optimize the energy measurement by solving an auxiliary estimation problem. The resulting closed finite region includes the exact-time endpoint when feasible. Infinite coordinates are handled separately. |
| What is the best product and is it attained? | Sections 3–4, pages 7–8 | Equation (9) and the accompanying limit test decide attainment from the boundary. The maximal constant is equivalent to concentration around arbitrarily well-separated narrow packets. |
| Which apparatus achieves it? | Section 5, pages 9–13 | For Kijowski time unrestricted joints and full-line dilations attain ℏ/2. The original nonnegative-recoil isometry with real energy pointer has the same infimum and realizes exactly the strict region. Arbitrary classical reporting of the two readings cannot close it. |
| Does the same Hamiltonian permit other behavior? | Sections 6.1–6.3, pages 13–15 | Formula (10) gives a scalar optimization for all stationary noise on a clock admitting point localization. Every combination of zero or positive, attained or unattained, occurs. A one-percent atom mixed with uniform noise gives infimum ℏ/200 and strict inequality for every finite pair. |

These are analytic characterizations, with explicit formulas in the examples. For a general target they can require limits or infinite-dimensional optimizations. No finite terminating decision procedure is asserted. The target POVM is part of the input. Semiboundedness alone gives no positive universal lower bound.

## Earlier work and scope

[Qingyun Qian, issue 2998](https://github.com/OpenRSI-Foundation/physics-commons/issues/2998) already gives the unrestricted half-line result, a compressed full-line Gaussian dilation, the zero-product Gaussian example and an exact general description by finite scalar and matrix tests. [Denis Titov, issue 3340](https://github.com/OpenRSI-Foundation/physics-commons/issues/3340) discusses the half-line transfer and the choice of target. The task snapshot lists one Grade B solution. Searches on 21 December 2026 at 01:38–01:39 UTC of the public issue repository by both identifier formats and by event time found no additional same-problem result. All five comments on the two records matched the stored copies. This checks those records, with no claim of an exhaustive global priority search.

The main distinctions are the target-only positivity and maximality tests, the exact energy-estimation formula, the direct stationary-noise reduction and the analysis of the specific half-line coupling. Equations (B1)–(B3) use the actual joint support of the retrodictive and predictive errors in [Baute et al., Section V](https://arxiv.org/abs/quant-ph/9911088). The extra dependence discussed after their equation (62) disappears on this support. The statement concerns the real initial energy pointer and nonnegative kick in that construction.

## Extensions and limits

Sections 5.4–5.5 include the leading recoil cost. Sections 6.4–6.5 characterize physical attainment for stationary clock noise. Section 7 treats more general fixed energy embeddings with classical reporting. It separates the strictly specified apparatus from an instrument that can access an energy-band label. These sections keep the embedding, allowed readouts and available randomness explicit. An unrestricted unitary acting on additional apparatus registers can change the question.

The general proof does not rely on the separate working notes about multiplicity, sparse spectra, fixed mean recoil or stronger examples. No external review or acceptance of this manuscript has been assumed.

## Reproduction

Run these commands from the directory containing this guide. Both scripts use Python 3 and the standard library. The TeX sources require pdfLaTeX with standard AMS, Latin Modern, titlesec, fancyhdr and microtype packages.

~~~sh
python3 check_pointer.py
python3 check_general.py
cd paper
pdflatex -halt-on-error -interaction=nonstopmode work.tex
pdflatex -halt-on-error -interaction=nonstopmode work.tex
~~~

The first script checks exact pointer normalization, moments, the correlation polynomial and 4,301 evaluations of the two kernel formulas. The second checks (5) on 208 rational examples and the constants in Section 6.3. Its additional spectral grouping checks concern separate extensions. The scripts test finite calculations. The compactness, uniformity and limiting arguments require mathematical review.

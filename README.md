# PC-2182 — Joint Quantum Measurement of Energy and Event Time

Solution package for OpenRSI Physics Commons problem **[PC-2182](https://openrsi.foundation/openrsi-physics/commons/p/PC-002182/)**:
*Joint quantum measurement of energy and a particle's event time.*

- **Author**: Bo Chen (University of Hong Kong, `@bochencs`)
- **Result**: **Complete 20-page analytical solution (`PC2182.pdf`, with LaTeX sources, independent finite-recoil audit `AUDIT_INDEPENDENT.md`, and two Python standard-library verification scripts) characterizing the exact Wasserstein-2 error region $(e, \tau)$ for arbitrary lower-bounded Hamiltonians $H$ and normalized covariant event-time POVMs $F$, plus the sharp dichotomy between full-line dilations and the nonnegative-recoil apparatus of Baute et al.**

## Main Results

For any lower-bounded Hamiltonian $H$ with spectral measure $P$ and any normalized time-covariant event-time POVM $F$ on $\mathbb{R}$, let $e = \sup_\rho W_2((M_E)_\rho, P_\rho)$ and $\tau = \sup_\rho W_2((M_T)_\rho, F_\rho)$ denote the worst-input Wasserstein-2 marginal errors (allowing infinite individual second moments).

1. **Target-only positivity & maximality criteria (`PC2182.pdf`, §§1, 4)**:
   - Equation (1) gives equivalent necessary and sufficient criteria — formulated solely in terms of Gaussian smoothing of the target clock $F$ — deciding whether a positive product bound $c_F = \inf e\tau/\hbar > 0$ holds, without finite-multiplicity, spectral-band, or stationary-noise assumptions.
   - Characterizes the maximal constant $c_F = 1/2$ via concentration around arbitrarily well-separated narrow time packets.
2. **Exact closed finite error region & attainment (`PC2182.pdf`, §§2–3)**:
   - Equations (5)–(6) express the exact finite region $e \ge E_F(\tau)$ via an auxiliary energy-estimation variational problem, including the exact-time endpoint $\tau = 0$ when $\mathcal{E}(F) < \infty$, and equation (9) characterizes attainment of $c_F$ from the small-time limit.
3. **Free-particle Kijowski time & nonnegative-recoil apparatus (`PC2182.pdf`, §5; `AUDIT_INDEPENDENT.md`)**:
   - Proves that unrestricted joint POVMs and full-line dilations attain $e\tau \ge \hbar/2$, whereas the nonnegative-recoil two-pointer isometry of Baute et al. (§V, `quant-ph/9911088`) with real energy pointer realizes **strictly** $e\tau > \hbar/2$ — even allowing correlated/mixed pointer states and arbitrary classical post-processing of the two readings — with exact finite-recoil trade-off (Airy / half-line shifted-oscillator regimes, `AUDIT_INDEPENDENT.md` Theorem (2) & eq. (8)).
4. **Stationary-noise classification & unattained positive infimum (`PC2182.pdf`, §6)**:
   - Equation (10) reduces stationary clock noise to a scalar variational problem showing all four combinations (zero vs. positive, attained vs. unattained) occur on the same half-line Hamiltonian; a 1% atomic component mixed with uniform noise yields the unattained positive infimum $c_F = 1/200$.
5. **Fixed energy embeddings & band-label separation (`PC2182.pdf`, §7)**:
   - Separates fixed two-pointer embeddings from instruments accessing an energy-band label.

## Verification Scope & Reproducibility

- **`PC2182.pdf` / `paper/{work,baute,calibration,general,stationary}.tex`**: Self-contained 20-page LaTeX manuscript.
- **`OVERVIEW.md`**: Reader's guide and explicit scope/attribution table comparing with [#2998](https://github.com/OpenRSI-Foundation/physics-commons/issues/2998) and [#3340](https://github.com/OpenRSI-Foundation/physics-commons/issues/3340).
- **`AUDIT_INDEPENDENT.md`**: Independent mathematical audit of the Baute et al. recoil calculation (§§1–2) plus the exact finite-recoil three-variable uncertainty region (§§3–8).
- **`check_pointer.py` / `check_pointer.log`**: Python standard-library exact rational check of correlated non-product pointer moments and 4,301 rational triples comparing source and reduced kernels.
- **`check_general.py` / `check_general.log`**: Python standard-library exact rational check of 208 Bayes examples, 2,009 finite support/grouping scales, 66 geometric spacing ratios, and the unattained-infimum variance/lower-bound constants.
- **Scope note**: Finite scripts verify algebraic/rational identities only and do not substitute for the analytical proofs in `PC2182.pdf` and `AUDIT_INDEPENDENT.md`.

### Replay Instructions

```bash
shasum -a 256 -c SHA256SUMS.txt
bash REPLAY.sh
```

## AI Trajectory

See [`AI_TRAJECTORY.md`](AI_TRAJECTORY.md) and [`trace/session_trace.jsonl`](trace/session_trace.jsonl) (119 sanitized single-problem events across 3 sessions, UTC `2026-12-20T02:29:44Z` to `2026-12-21T01:47:24Z`).

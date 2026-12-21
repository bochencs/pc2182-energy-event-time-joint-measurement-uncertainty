# PC-2182. Independent audit and the exact cost of finite mean recoil

20 December 2026 UTC. Local research draft. Sections 1–2 audit [BAUTE](PC2182.pdf) against the source and the Commons problem. Sections 3–8 derive a stronger three-variable uncertainty region for the specified instrument.

## 1. The target and the recoil condition

The [problem record](https://openrsi.foundation/openrsi-physics/commons/p/PC-002182/) asks about arbitrary covariant time targets. It specifically asks about attainability with two pointers and identifies the free-particle instrument of Baute et al. The accepted answer [#2998](https://github.com/OpenRSI-Foundation/physics-commons/issues/2998) and [review #3340](https://github.com/OpenRSI-Foundation/physics-commons/issues/3340) establish or discuss the unrestricted half-line Gaussian construction. That construction uses a full-line auxiliary mode. Neither text shows that the positive-recoil isometry (51) of [Baute et al., §V](https://arxiv.org/abs/quant-ph/9911088) can attain the same bound. The model studied here uses the real energy pointer chosen immediately before (51), the nonnegative momentum of the time pointer, and the two readings in (53). All classical processing acts only on those two recorded numbers. The system and apparatus are initially uncorrelated.

In either momentum channel $\alpha$, the change of variables $u=p^2/(2m)$ gives $f_\alpha(u)=\sqrt{m/|p|}\,\psi(p)$ at $p=\alpha\sqrt{2mu}$. Extend by zero for $u<0$. Use the unitary transforms $\mathcal F_\pm$ with exponent $\pm i k u/\hbar$. The energy and Kijowski densities are respectively $\sum_\alpha|f_\alpha|^2$ and $\sum_\alpha|\mathcal F_-f_\alpha|^2$. The square-root Jacobian is essential here.

Let $q$ be the initial energy pointer, $r\ge0$ the momentum of the time pointer, $x$ the recorded energy and $v$ the final particle energy. Formula (51) implies
\[
  x=u+q+r/2,\quad v=u+r,\quad
  a=x-u=q+r/2,\quad b=x-v=q-r/2 .
\]
The Jacobian of $(q,r)\mapsto(a,b)$ has absolute value one. In these coordinates the normalized pointer wavefunction $\chi(a,b)$ vanishes for $a<b$. A vector-valued wavefunction accommodates purification of any mixed initial pointer state. The purifying space is unobserved.

At fixed $x,b$, the amplitude in (53) up to a phase is the negative Fourier transform in $u$ of $f_\alpha(u)\chi(x-u,b)$. The nominal upper cutoff $u\le v$ and the condition $v\ge0$ both follow on the support, since $b\le x-u\le x$. Thus one integrates the squared norm over **all** $b$, summing over $\alpha$. In particular the explicit kernel (56) on arguments $a=x-u$, $a'=x-u'$ with $u,u'\ge0$ equals the fixed partial trace over $b$, because each integrand already has $b\le\min(a,a')\le x$. This statement is restricted to the kernel arguments actually probed by (54).

Plancherel in the time reading $t$ now gives energy noise density $\int\|\chi(a,b)\|^2\,db$. For the time marginal take $\mathcal F_-$ in $x$ before squaring. At frequency $k$ the amplitude after stripping the phase is
\[
   (\mathcal F_- f_\alpha)(t+k)\,(\mathcal F_- \chi(\cdot,b))(k).
\]
Here the two Fourier normalizations are exactly the prefactor from (53) and the transform in $x$. Integrating in $k,b$ gives convolution of the ideal time law with the density $\int\|(\mathcal F_+\chi(\cdot,b))(t)\|^2\,db$. This verifies the sign as well as the normalization. The calculation extends from compactly supported smooth amplitudes by joint $L^2$ continuity and then $L^1$ continuity of densities.

The additional energy-dependent distortion asserted after (62) of the source and repeated in the card's background does not occur for these readings. The convolution statement relies on the positive recoil imposed in the paper itself. It does not require independence of the two pointers.

## 2. Calibration, boundary conditions and the unconstrained recoil limit

For either raw marginal, adding independent noise gives the root second moment as an upper bound on worst-input $W_2$ error. It is also a lower bound by weak convergence to a point and lower semicontinuity, using smooth packets narrowed around a positive energy or dilated to high energy for time localization. This covers infinite noise moments.

A fixed stochastic report based on both readings cannot beat the two noise standard deviations. Here is a check of the compactness step. Use a fixed normalized packet of positive compact energy support, and shift it in energy and modulate it for time. Both the raw pair and the two target laws translate by the shift $w$ whenever its energy component is positive. Average over $[n,2n]\times[-n,n]$ in fixed units and undo the shift of the report. Squared transport error against each original target remains within budget by convexity. At fixed original raw pair $z$, the averaged displacement kernel differs in total variation from its average at $z=0$ by at most the relative symmetric difference of the averaging box and its translate by $z$. Integrate this bound over the raw pair law. It tends to zero by dominated convergence. Thus the averaged reports converge in total variation distance to the respective laws of the raw pair plus an independent displacement with box-dependent law $\eta_n$.

Finite marginal budgets imply tightness of the averaged reports on this packet. Tightness therefore holds for those sums and for the displacements. Take a weakly converging subsequence of $\eta_n$. The same subsequence works for every fixed packet because it only involves the reporting kernel. Lower semicontinuity bounds each marginal error after addition of the limiting independent displacement. Narrowing and dilating packets once again bounds the root second moments of the two convolved noises. Such a moment is finite only if both independent summands have finite second moment, by conditioning on one summand. It is at least the standard deviation of the original noise. Centering attains both minima. This proof does not infer moment convergence from total variation convergence.

Translate $a,b$ together and multiply by a linear phase in $a$ to center both noises. These changes preserve the recoil law. Consequently for any achieved finite errors $(e,\tau)$, raw or processed, there is a centered pointer with the same recoil law and
\[
   \int a^2\|\chi\|^2\,da\,db \le e^2,\qquad
   \int \|\partial_a\chi\|^2\,da\,db\le \tau^2/\hbar^2.       \tag{1}
\]
The derivative is that of the zero extension. In particular almost every section in $r=a-b$ lies in $H^1_0(\mathbb R_+)$, by the one-dimensional trace property. Any nonzero boundary trace would give a singular derivative.

Equality in $e\tau\ge\hbar/2$ would require a Gaussian in $a$ on the full line for almost every nonzero section. This contradicts the support condition. I checked the cutoff upper construction and the ground-projection lower bound of BAUTE §4. In its (5) the residual is $g c_L'/\|g c_L\|$, and in (6) the oscillator expectation is exactly $\rho$ in the raw case. The Gaussian lower-tail inversion yields the stated leading asymptotic. The next sections refine this result at every finite recoil.

## 3. Exact finite-recoil region

Let $R>0$ be the prescribed mean energy gain of the particle, equal to $\int(a-b)\|\chi\|^2\,da\,db$. This definition uses the pointer recoil and remains meaningful when the system input has infinite mean energy. Fix $e>0$. Let $A$ be the smallest positive number with $\operatorname{Ai}(-A)=0$. On $x>0$ let $u_s$ be the positive real normalized ground state of
\[
    -d^2/dx^2+(x-s)^2,\qquad u_s(0)=0,\quad s\in\mathbb R.
\]
Write $E(s)$ for its energy, $M_s,V_s$ for the mean and variance of $x$ in $u_s^2$, and $K_s=\int |u_s'|^2$.

**Theorem.** The infimum of the time error is
\[
 \tau_*(e,R)=
 \begin{cases}
 \displaystyle \frac{\hbar}{R}\sqrt{\frac{4A^3}{27}},
       &0<R/e\le\sqrt5,\\[5pt]
 \displaystyle \frac{\hbar}{e}\sqrt{K_s V_s},
       &R/e>\sqrt5,\quad M_s/\sqrt{V_s}=R/e .
 \end{cases}                                                   \tag{2}
\]
The parameter $s$ in the second line exists and is unique. Every strictly larger finite time error is achievable. Equality is achievable precisely for $0<R/e<\sqrt5$. These statements hold even if one allows arbitrary randomized processing of the two readings. They also hold with a mean recoil upper budget $R$ in place of equality. In particular at $R/e=\sqrt5$ the first branch still gives the infimum but its endpoint cannot be attained by any normal pointer state.

## 4. The Airy bound

For a section in $r=a-b$ apply the Dirichlet half-line form inequality
\[
         L^2(-\partial_r^2)+r/L\ \ge\ A,\qquad L>0 .
\]
The normalized ground state after scaling $r=Lx$ is proportional to $\operatorname{Ai}(x-A)$ on $x>0$. It is positive and has no interior zero. For its squared density write $m_j=\int x^j u(x)^2\,dx$ and $k_j=\int x^j u'(x)^2\,dx$. Multiplying the eigenvalue equation by $x^j u$ and $x^{j+1}u'$ for $j=0,1$ and integrating by parts gives
\[
 k_j+m_{j+1}=A m_j,\qquad
 (j+1)k_j=(j+2)m_{j+1}-(j+1)A m_j .
\]
Thus $m_1=2A/3$, $m_2=8A^2/15$, $k_0=A/3$ and the variance is $m_1^2/5$.

Integrating over sections, (1) gives
$L^2\tau^2/\hbar^2+R/L\ge A$. Take $L=R/m_1$ to obtain the first lower bound in (2) for every $e$. Equality requires the full mean budget and every nonzero section to be this scaled ground state times a constant vector. Hence $r$ and $b$ are independent and the centered energy variance of $a=r+b$ is $R^2/5+\operatorname{Var}(b)$. The law of $b$ is absolutely continuous and cannot have zero variance. For $e>R/\sqrt5$, a real normalized factor $h(b)$ of mean $-R$ and variance $e^2-R^2/5$ realizes equality by the product in $(r,b)$ coordinates. For $e\le R/\sqrt5$ equality is impossible.

## 5. The shifted oscillator and a comparison uniform in the second pointer

The oscillator eigenvalue is differentiable with
\[
              E'(s)=2(s-M_s)=-u_s'(0)^2<0 .                    \tag{3}
\]
The first identity follows by differentiating the Rayleigh quotient at its simple ground state. Alternatively compare the two Rayleigh quotients at $s$ and $s+h$ using both ground states and take the limit. The second identity follows by multiplying the equation by $u_s'$ and integrating. The endpoint derivative is positive by positivity and uniqueness of the ODE. For continuity of the moments and $K_s$, on compact $s$ intervals the form domain is fixed, with norm equivalent to the sum of the $L^2$ norms of $u,u',xu$. Bounded form norm gives compactness in $L^2$ by local compactness and the tail bound. The variational principle and simplicity identify the limit under $s_n\to s$. Convergence of the energies then gives strong convergence in the form norm.

In fact $E'$ is strictly increasing. For $s_2>s_1$ set $u_j=u_{s_j}$ and $W=u_2'u_1-u_1'u_2$. Then
\[
 W'=\big[s_2^2-s_1^2-E(s_2)+E(s_1)-2(s_2-s_1)x\big]u_1u_2 .
\]
Both endpoint values of $W$ vanish. The bracket is strictly decreasing, so it must change sign once, from positive to negative. Thus $W>0$ in the interior. The ratio $u_2/u_1$ is strictly increasing and both functions have unit norm. Its limit at zero, $u_2'(0)/u_1'(0)$, must be less than one. This proves strict convexity by (3). All integrations at infinity here also follow from decay of the confining oscillator eigenfunctions.

Fix $s$ and let $k=-E'(s)>0$. For any real $\beta$ put $t=-\beta-k/2$. Completing the square gives
\[
 \begin{split}
   -\partial_x^2+(x+\beta)^2+kx
      &= -\partial_x^2+(x-t)^2+kt+k^2/4\\
      &\ge E(t)+kt+k^2/4\\
      &\ge E(s)+ks+k^2/4=K_s+V_s+kM_s .                      \tag{4}
 \end{split}
\]
All operators are half-line Dirichlet forms. Equality for a nonzero section forces $t=s$, hence $\beta=-M_s$, and the section must be proportional to $u_s$. The last identity follows by evaluating the form on that state at $\beta=-M_s$.

Apply (4) to the section at $b$ with $x=r/L$, $\beta=b/L$. This uses the centered pointer of (1), for which $x+\beta=a/L$. Integrate over $b$. One gets
\[
 L^2\tau^2/\hbar^2+e^2/L^2+k R/L\ge K_s+V_s+kM_s.             \tag{5}
\]
For a ratio $R/e=M_s/\sqrt{V_s}$ set $L=e/\sqrt{V_s}$. Then $R=L M_s$ and (5) gives the second lower bound in (2). Equality would concentrate all $b$ at $-R$, impossible for an $L^2$ pointer. This argument includes all correlations of the two pointers and arbitrary mixtures. The signs of the coefficients of the two budgets in (5) also justify the version with recoil at most $R$.

## 6. Existence and uniqueness of the parameter

As $s\to+\infty$, shift $u_s(x)$ to the coordinate $y=x-s$ and extend by zero on $y\le-s$. Its energy for the full-line oscillator is $E(s)$. This tends to one by the whole-line lower bound and compactly supported approximations of the Gaussian as upper trials. Compactness and form-norm convergence as in §5 imply $M_s=s+o(1)$ and $V_s,K_s\to1/2$.

As $s\to-\infty$ set $d=(2|s|)^{1/3}$ and $y=dx$. Subtract $s^2$ and divide the operator by $d^2$. The scaled ground state solves the Dirichlet problem for
\[
           -\partial_y^2+y+d^{-4}y^2 .
\]
Its energy lies in $[A,A+d^{-4}m_2]$ by comparison with the Airy trial. Its second moment is at most $m_2$ since its Airy-form energy is at least $A$. Compactness for the Airy form and simplicity give $L^2$ convergence to the Airy ground state. Lower semicontinuity of the second moment now forces convergence to $m_2$. The first moment converges by the uniform second-moment bound, and the kinetic energy follows from the energy identity. Thus $M_s/\sqrt{V_s}\to\sqrt5$ and $K_s V_s\to (A/3)(m_1^2/5)$.

To check injectivity without assuming monotonicity, consider just one normalized real Dirichlet wavefunction of $r$ with prescribed mean $R$ and variance at most $e^2$. In (4) fix $\beta=-R/L$. For $R/e=M_s/\sqrt{V_s}$ the rescaled $u_s$ uniquely minimizes the derivative norm among nonnegative such wavefunctions, since it attains equality. If the ratio were at most $\sqrt5$, the Airy profile scaled to mean $R$ would be feasible. The Airy inequality would then force equality of the two profiles. This cannot occur, since one solves a linear-potential equation and the other a genuinely quadratic one on the entire open half-line. Subtraction after division by the strictly positive profile excludes equality. Similarly two finite parameters with the same ratio would give the same normalized rescaled minimizer at fixed $R,e$. Its two equations have potentials $r^2/L^4-2sr/L^3$ up to additive constants. Comparing coefficients forces both scales and both $s$ values to agree. Continuity and the two limits therefore give a strictly increasing bijection onto $(\sqrt5,\infty)$.

## 7. Sharp upper construction and a check

In the two cases where the lower bound is strict, let $g(r)$ be the Airy profile of mean $R$ at $R/e=\sqrt5$ or the scaled $u_s$ of mean $R$ above it. Extend by zero to negative $r$. These profiles have variance $e^2$ and derivative norm $\tau_*/\hbar$. For $0<\theta<1$ put
\[
 g_\theta(r)=\theta^{-1/2}g\!\left(\frac{r-(1-\theta)R}{\theta}\right).
\]
The support remains positive, the mean stays $R$, the variance becomes $\theta^2 e^2$, and the derivative norm becomes $\tau_*/(\theta\hbar)$. Take a real normalized $h_\theta(b)$ with mean $-R$ and variance $(1-\theta^2)e^2$ in its squared density, for example a Gaussian. The admissible pointer $\chi(a,b)=g_\theta(a-b)h_\theta(b)$ has energy error exactly $e$ and time error $\tau_*/\theta$. Thus all strict points are realized with the exact mean recoil, including at the transition. On the attainable Airy branch one can raise the time error by a linear phase in $a$ while keeping the energy and recoil laws fixed. If centered readings are desired instead, multiplying a real centered amplitude by $\exp(i c a^2/2)$ increases squared time error by $\hbar^2 c^2 e^2$ and preserves both means.

As a closed-form check take $s=0$. Then $u_0(x)=2\pi^{-1/4}x\exp(-x^2/2)$, $E(0)=3$, $M_0=2/\sqrt\pi$, $V_0=3/2-4/\pi$, and $K_0=3/2$. Formula (3) gives $-E'(0)=4/\sqrt\pi$. At the corresponding ratio the dimensionless limiting product is $\sqrt{9-24/\pi}=2e\tau_*/\hbar$, strictly above one.

The [finite-difference check](check_recoil.py) compares the Airy and zero-shift moments to these formulas and checks the tangent inequality for 1,056 ordered pairs on a mesh of 33 shifts. This checks the numerical scale and signs. The proof uses the continuous Dirichlet forms.

## 8. The first correction to the logarithmic recoil law

Let $z=R/e$ and $\rho_*(z)=2e\tau_*(e,R)/\hbar$. Then
\[
       \rho_*(z)-1\sim \sqrt{2/\pi}\, z\,\exp(-z^2/2)
                                \qquad(z\to\infty).             \tag{6}
\]
Equivalently, for $R_*(\epsilon,e)$ the infimum of recoil at energy error $e$ and $2e\tau/\hbar\le 1+\epsilon$,
\[
  \left(\frac{R_*(\epsilon,e)}{e}\right)^2
   = 2\log(1/\epsilon)+\log\log(1/\epsilon)+\log(4/\pi)+o(1).    \tag{7}
\]

To prove (6), write $\Gamma(s)=E(s)-1$ and $G(y)=\pi^{-1/4}\exp(-y^2/2)$. In the translated coordinate $y=x-s$, functions $G F$ with zero trace at $-s$ have excess energy form $\int_{-s}^{\infty}G^2|F'|^2$, by integration by parts or completion of the square. Put
\[
        D_s=\int_{-s}^0 G(y)^{-2}\,dy
            \sim\frac{\sqrt\pi}{2s}\exp(s^2).
\]
As a trial take $F(y)=D_s^{-1}\int_{-s}^y G^{-2}$ on $[-s,0]$ and one for $y\ge0$. Its excess form is $1/D_s$ and $\|G F\|_2\to1$ by dominated convergence. Conversely the normalized translated ground state converges to $G$ in $H^1$ by §6 and hence at zero. Writing it as $G F_s$, Cauchy–Schwarz gives $F_s(0)^2\le D_s\Gamma(s)$. Thus
$\Gamma(s)\sim 2s\exp(-s^2)/\sqrt\pi$.

By convexity and (3),
\[
   0<2d_s=2(M_s-s)=-E'(s)\le s\Gamma(s-1/s)=O(s\Gamma(s)).
\]
Varying the scale in the ground-state Rayleigh quotient gives the virial identity $K_s=V_s+M_s d_s$. Also $K_s+V_s=E(s)-d_s^2$. It follows that $V_s,K_s=1/2+O(s^2\Gamma(s))$ and
\[
    2\sqrt{K_sV_s}
     =\sqrt{(E(s)-d_s^2)^2-M_s^2d_s^2}
     =1+\Gamma(s)+o(\Gamma(s)).
\]
Since $z=\sqrt2\,s+O(s^3\Gamma(s))$, the exponents satisfy $z^2/2=s^2+o(1)$, proving (6).

The infimum at fixed $e$ is continuous and strictly decreasing in $R$. Continuity follows from §6. For strictness use the supporting form at the larger recoil value in (5), or the Airy form in §4, on any sequence approaching the smaller recoil's infimum. The positive recoil coefficient gives a strict difference of squared lower bounds. Therefore $R_*(\epsilon,e)/e$ solves $\rho_*(z)-1=\epsilon$ even where equality itself is excluded. Taking logarithms of (6) gives $z^2=2\log(1/\epsilon)+2\log z+\log(2/\pi)+o(1)$ and hence (7).

There is also an estimate to all algebraic orders. In the upper trial split at $y=-s/2$. The omitted Gaussian mass to its left is $O(\exp(-s^2/4))$. To its right the defect $1-F$ is at most $D_{s/2}/D_s$. For the lower bound the full-line gap two implies that the positive normalized translated ground state differs from $G$ by $O(\sqrt{\Gamma(s)})$ in oscillator form norm. Indeed its component orthogonal to $G$ has squared norm at most $\Gamma(s)/2$ and energy at most $3\Gamma(s)/2$. Its value at zero therefore has the same error by one-dimensional Sobolev embedding. Combining the bounds yields $\Gamma(s)D_s=1+O(\exp(-s^2/4))$. Since $D_s'/D_s=O(s)$ and $z/\sqrt2=s+O(s^3\Gamma(s))$, the estimates above imply
\[
 (\rho_*(z)-1)\sqrt{\pi/2}\int_0^z\exp(v^2/2)\,dv
       =1+O(\exp(-z^2/8)).                                    \tag{8}
\]
For example, integrating by parts on $[1,z]$ gives the relative factor $1-z^{-2}-2z^{-4}+O(z^{-6})$ multiplying the right side of (6). The exact optimizing family still obeys the nonattainment condition of §3.

## Scope of the audit

The theorem applies to the isometry with the original two readings and a single prescribed input-independent reporting kernel. It allows correlated pointers and arbitrary mixed pointer states. Reading the purifying system, conditioning on an externally available preparation label, changing the quantum readout, or replacing the coupling changes the instrument class. No claim here settles arbitrary covariant event-time targets. The classification for the specific apparatus responds to the explicit attainability question in PC-2182. It is a local derivation, without an external assessment.


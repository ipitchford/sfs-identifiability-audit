---
title: "What a Finite Expected Spectrum Can Identify"
subtitle: "Compression, coordinate validity and covariance in demographic inference"
author: "Anonymous"
date: "20 August 2026"
subject: "Expected-SFS identification and calendar-time demographic targets"
keywords: [site-frequency spectrum, identifiability, coalescent, folded SFS]
---

**Unrefereed candidate, version 0.3.3**

**Version DOI:** [10.5281/zenodo.22029532](https://doi.org/10.5281/zenodo.22029532)

**Status:** unrefereed, producer-replayed candidate; no unaffiliated reproduction, formal verification, editorial peer review or claim of global bibliographic priority

## Abstract

A site-frequency spectrum (SFS) can return a unique demographic curve without identifying the historical claim attached to that curve. Three logically separate gates determine whether the claim is licensed.

1. **Compression:** the target must be constant on every demographic state that produces the same observed summary.
2. **Coordinate:** the target must be evaluated in the calendar-time coordinate named by the historical claim. A fixed transformed-coalescent-time interval is not generally a fixed calendar interval.
3. **Covariance:** the surviving target-changing contrast must be large enough under genomic-block dependence and the declared decision rule.

This note gives a general fibre theorem, a corrected local factorisation theorem and a first-order target-information theorem for Gaussian tangent experiments. It then proves an exact population-genetic result: over the stated broad positive class of histories, no finite **expected** SFS identifies a sharp calendar-time mean or a ratio of two distinct calendar-window means. The proof applies to an exact, unfolded, scale-anchored expected SFS. It does not assert equality of linked sequence laws, history-dependent count covariances or higher moments. Folding cannot identify a target already unidentified by the richer expected unfolded spectrum.

An explicit analytic collision makes the consequence concrete. For three sampled haplotypes,

\[
g(\tau)=4e^{-\tau}-15e^{-2\tau}+12e^{-3\tau}
\]

has Laplace transform zero at both SFS lineage rates. The positive histories

\[
h_\pm(\tau)=1\pm\frac45g(\tau)
\]

therefore have the same exact expected unfolded SFS, and hence the same folded SFS. Yet for the same dimensionless calendar-time claim window \([0.3,0.6]\) and reference window \([0,0.1]\), their ratios are respectively

\[
0.4411819836\ldots
\qquad\text{and}\qquad
1.7935760644\ldots .
\]

The same exact expected spectrum thus permits opposite target values: a marked depression or a marked expansion in this dimensionless illustrative example.

Joint spectra and linkage-aware summaries remain possible constructive repairs. Marginalisation and folding are compressions of a specified observation and therefore cannot increase its first-order target information. Joint bins can restore a contrast that marginals destroy, but that possibility is target- and model-specific. This release contains no reconstructible joint-SFS numerical example and makes no numerical joint-information claim.

The theorem does not decide whether the proposed 813–930 ka human bottleneck occurred inside a declared finite-dimensional model family. It directly proves non-identification of sharp calendar-window means and ratios over the declared broad class. Other event attributes are separate targets. A necessary matched genomic comparison would use common processed data, an explicit observation model, empirical genomic-block covariance and structured alternatives; linked sequences, ancient DNA, fossils and other external evidence may also discriminate mechanisms.

---

## 1. The thesis in one sentence

> **A demographic narrative is identified only when the target survives the summary’s fibres, the claimed time coordinate is applied to each candidate history, and the remaining contrast survives realistic genomic covariance.**

This statement is stronger than “SFS inference is difficult” and narrower than “the ancient bottleneck is false”. The theorem settles the first issue. The second remains an empirical model-comparison problem.

### Claim ladder

\clearpage
\begingroup
\small

| Status | Result | Evidence boundary |
|---|---|---|
| Prior result | Unrestricted population histories can share an allelic spectrum. | Myers–Fefferman–Patterson; neutral panmixia and broad histories. |
| Prior result | Restricted piecewise families can be identifiable at sufficient sample size. | Bhaskar–Song; exact expected SFS and a declared family. |
| Prior result | Folding retains the even-lineage coordinates before normalisation. | Bhaskar–Song; one-population Kingman expected SFS. |
| Standard criterion | A target is identified exactly when it is constant on experiment fibres. | General experiment and declared state class. |
| Target-specific result | No finite expected SFS identifies a sharp calendar-window mean or a ratio of two distinct window means over the stated broad class. | Fixed scale, known tail and an \(L^\infty\) neighbourhood of a positive constant. |
| Standard information result | Known linear compression cannot increase first-order target information. | Fixed-covariance Gaussian tangent experiment; not an exact nonlinear theorem. |
| Exact construction | Two positive histories have the same finite expected SFS but ratios 0.441 and 1.794. | Explicit \(n=3\) witness with dimensionless windows. |

\endgroup

### Claim-scope matrix

\begingroup
\small

| Scope | What is established here | What remains outside scope |
|---|---|---|
| Sharp calendar means and ratios | Non-identification from a finite exact one-population expected SFS over the declared class. | Other target classes and restricted demographic families. |
| Complete data laws | Equality only in the stated Poisson, conditional-multinomial and common-covariance Gaussian models. | Linked sequences, history-dependent covariance and higher moments. |
| Folding and linear compression | Exact operator consequence; bounded-weight folded theorem. | Recovery from information absent in the unfolded expected vector. |
| Joint or linked observations | First-order data processing and a proposed augmentation strategy. | Exact infinite-dimensional joint fibres and a numerical joint example. |
| Human event attributes | Each attribute is a separate target–observation question. | Timing, nadir, duration, structure and population specificity. |
| 813–930 ka bottleneck verdict | Not established. | No human genomic data are reanalysed here. |

\endgroup

---

## 2. Gate one: identification is fibre constancy

Let \(\Theta\) be the admissible scientific state class. A state may contain a population-size history, structure, migration, mutation and recombination parameters, processing nuisance parameters and error mechanisms. Let

\[
\mathcal E:\Theta\longrightarrow\mathcal P(\mathcal Y)
\]

map a state to the probability law of the observable data, and let

\[
T:\Theta\longrightarrow\mathcal Z
\]

be the target.

### Theorem 1. Global experiment–target factorisation

The following statements are equivalent.

1. There exists a map \(g\) on \(\mathcal E(\Theta)\) such that \(T=g\circ\mathcal E\).
2. \(T\) is constant on every observational equivalence class.
3. For every \(\theta,\theta'\in\Theta\),

\[
\mathcal E(\theta)=\mathcal E(\theta')
\quad\Longrightarrow\quad
T(\theta)=T(\theta').
\]

#### Proof

A function factors through a map exactly when it assigns the same value to every pair of arguments in the same fibre. \(\square\)

The theorem is elementary. Its force comes from applying it to the actual target and actual observation map. A unique optimum after a penalty, prior or finite-dimensional parameterisation does not change the unrestricted fibre. It selects one member of it.

### Normalised spectra are projective observations

Let \(\xi(\theta)\in\mathbb R_+^d\setminus\{0\}\) be the expected unnormalised spectrum and

\[
p(\theta)=\frac{\xi(\theta)}{\mathbf1^\top\xi(\theta)}.
\]

Then

\[
p(\theta)=p(\theta')
\quad\Longleftrightarrow\quad
\xi(\theta')=c\,\xi(\theta)
\quad\text{for some }c>0.
\]

The target must therefore be constant on **positive-rescaling fibres**, not merely on the kernel of an unnormalised operator. Mutation-rate or callable-length information may anchor the missing scale. Without such an anchor, absolute size functionals do not follow from a normalised spectrum.

---

## 3. Correct local theorem

Local rank calculations are useful, but the sufficiency condition must hold throughout the relevant neighbourhood, not only at one point.

### Theorem 2. Local factorisation under constant rank

Let \(U\subset\mathbb R^p\) be open. Let \(F:U\to\mathbb R^d\) and \(T:U\to\mathbb R^q\) be continuously differentiable. Suppose \(F\) has constant rank on a neighbourhood \(U_0\), each set

\[
F^{-1}(y)\cap U_0
\]

is path-connected whenever nonempty, and

\[
\ker DF_x\subseteq\ker DT_x
\qquad\text{for every }x\in U_0.
\tag{1}
\]

Then there is a map \(g\) on \(F(U_0)\) such that

\[
T=g\circ F
\qquad\text{on }U_0.
\]

Conversely, any differentiable factorisation implies condition (1) pointwise.

#### Proof

By the constant-rank theorem, every fibre in \(U_0\) is a smooth embedded submanifold whose tangent space at \(x\) is \(\ker DF_x\). Condition (1) makes the derivative of \(T\) vanish along every differentiable path within a fibre. Path-connectedness makes \(T\) constant on each fibre, and Theorem 1 gives the factorisation. The converse follows by the chain rule. \(\square\)

A pointwise kernel inclusion at one fitted parameter is necessary. It is not sufficient for a neighbourhood or a global claim.

### Affine normalised finite-grid form

For

\[
\xi(h)=Ah+b,
\qquad
p(h)=\frac{Ah+b}{s(h)},
\qquad
s(h)=\mathbf1^\top(Ah+b),
\]

we have

\[
Dp_h[v]
=
\frac{1}{s(h)}
\left(I-p(h)\mathbf1^\top\right)Av.
\tag{2}
\]

Thus

\[
\ker Dp_h
=
\left\{v:Av\in\operatorname{span}(Ah+b)\right\}.
\tag{3}
\]

A direction may be invisible after normalisation even when \(Av\ne0\): it need only rescale the entire expected spectrum.

---

## 4. Gate three: target-specific information

Covariance does not usually change an exact fibre when it is fixed across states. It changes how well finite data distinguish target-changing directions.

Consider the local Gaussian experiment

\[
Y\sim N(F(\theta),\Sigma),
\qquad
J=DF_\theta,
\qquad
a=DT_\theta
\]

for a scalar target. Assume the local mean shifts lie in the covariance support. Define

\[
Q=J^\top\Sigma^+J
\]

and the **target information**

\[
\mathcal I_T
=
\inf_{v:a^\top v=1}
(Jv)^\top\Sigma^+(Jv).
\tag{4}
\]

### Theorem 3. First-order target information in a Gaussian tangent experiment

For nonzero \(a\):

1. If there is a direction \(v\in\ker J\) with \(a^\top v\ne0\), then the target has zero first-order regular information in the tangent experiment: \(\mathcal I_T=0\).
2. If \(a\in\operatorname{ran}Q=\operatorname{row}J\), then

\[
\mathcal I_T
=
\frac{1}{a^\top Q^+a}.
\tag{5}
\]

The reciprocal is the efficient-variance bound in the local Gaussian model.
3. For any known linear compression \(L\),

\[
\mathcal I_T(LJ,L\Sigma L^\top)
\le
\mathcal I_T(J,\Sigma).
\tag{6}
\]

#### Proof

If an invisible direction changes the target, rescale it to satisfy \(a^\top v=1\); equation (4) then attains zero. Conversely, if \(a\) annihilates \(\ker J\), it belongs to \(\operatorname{row}J=\operatorname{ran}Q\). The constrained quadratic minimum gives equation (5). For every \(v\), the Mahalanobis norm of \(LJv\) under \(L\Sigma L^\top\) cannot exceed that of \(Jv\) under \(\Sigma\); taking the infimum gives equation (6). \(\square\)

The converse in statement 1 is about the linearised tangent experiment, not exact identification in the nonlinear model. For example, \(F(\theta)=\theta^3\) with target \(T(\theta)=\theta\) is one-to-one at \(\theta=0\), although \(DF_0=0\) and the first-order information vanishes. Exact local factorisation is governed by Theorem 2 or by a separate fibre argument.

This theorem separates three vocabularies:

- **first-order regular information:** \(\mathcal I_T=0\) or positive in the declared tangent experiment;
- **weak identification / inverse instability:** \(\mathcal I_T\) is positive but small;
- **decision-adequate augmentation:** a new observation is useful only if it removes a target-changing null direction or materially increases \(\mathcal I_T\).

A covariance matrix should therefore be attached to a target and an observation map. “More precise SFS” is not a target-specific statement.

---

## 5. Gate two: calendar time is endogenous

Let \(h(\tau)>0\) be transformed relative effective size. Dimensionless calendar time is

\[
u_h(\tau)=\int_0^\tau h(s)\,ds,
\tag{7}
\]

and calendar years are \(2N_{\rm ref}g\,u\). Let \(\tau_h\) denote the inverse of \(u_h\).

For a dimensionless calendar-time window \([a,b]\), the mean relative effective size is

\[
M_{[a,b]}(h)
=
\frac{1}{b-a}
\int_a^b h(\tau_h(u))\,du
=
\frac{1}{b-a}
\int_{\tau_h(a)}^{\tau_h(b)}h(\tau)^2\,d\tau.
\tag{8}
\]

The transformed-time limits depend on the candidate history. The fixed proxy

\[
\frac{1}{b-a}\int_a^b h(\tau)\,d\tau
\]

uses the claimed calendar limits as though they were transformed-time limits. It is valid only when the cumulative coordinate happens to be the identity over the relevant range.

### Lemma 1. Derivative for regular histories

For continuous histories bounded away from zero and continuous perturbations, write \(\alpha=\tau_h(a)\) and \(\beta=\tau_h(b)\). The ordinary chain rule and implicit differentiation give

\[
DM_{[a,b],h}[g]
=
\frac{1}{b-a}
\left[
\int_\alpha^\beta2h(\tau)g(\tau)\,d\tau
-h(\beta)\int_0^\beta g(\tau)\,d\tau
+h(\alpha)\int_0^\alpha g(\tau)\,d\tau
\right].
\tag{9}
\]

At the constant history \(h_0=c\), where \(\alpha=a/c\) and \(\beta=b/c\), this simplifies to

\[
DM_{[a,b],h_0}[g]
=
\frac{1}{\beta-\alpha}
\int_\alpha^\beta g(\tau)\,d\tau.
\tag{10}
\]

### Lemma 2. Directional derivative at a constant history in \(L^\infty\)

Fix \(h_0=c>0\), let \(g\in L^\infty[0,T]\), and assume \(0\le a<b<cT\). For sufficiently small \(\varepsilon\), set \(h_\varepsilon=c+\varepsilon g\). Then the map \(\varepsilon\mapsto M_{[a,b]}(h_\varepsilon)\) is directionally differentiable at zero and

\[
M_{[a,b]}(c+\varepsilon g)
=c+\varepsilon\frac{1}{(b-a)/c}
\int_{a/c}^{b/c}g(\tau)\,d\tau+o(\varepsilon).
\tag{11}
\]

#### Proof

Write \(u_\varepsilon(x)=cx+\varepsilon H(x)\), where
\(H(x)=\int_0^x g(s)\,ds\), and let
\(\phi_\varepsilon=u_\varepsilon^{-1}\). If
\(|\varepsilon|\lVert g\rVert_\infty<c/2\), then \(u_\varepsilon\) is strictly
increasing and bi-Lipschitz, with slopes between \(c/2\) and \(3c/2\).
Moreover,

\[
\sup_{0\le u\le b}
\left|\phi_\varepsilon(u)-\frac{u}{c}\right|
\le
\frac{|\varepsilon|}{c}\lVert H\rVert_\infty,
\]

so \(\phi_\varepsilon\to\phi_0\), \(\phi_0(u)=u/c\), uniformly on
\([0,b]\). This includes the endpoint \(u=0\).

It remains to justify composition for a merely essentially bounded \(g\).
Choose a continuous \(q\) on a compact interval containing all
\(\phi_\varepsilon([a,b])\), with \(\lVert g-q\rVert_1<\delta\). Uniform
convergence gives

\[
\int_a^b|q(\phi_\varepsilon(u))-q(u/c)|\,du\longrightarrow0.
\]

For the approximation error, the change of variables
\(u=u_\varepsilon(x)\) and the slope bounds give

\[
\int_a^b |(g-q)(\phi_\varepsilon(u))|\,du
\le (c+|\varepsilon|\lVert g\rVert_\infty)\lVert g-q\rVert_1,
\]

while \(\int_a^b|(g-q)(u/c)|\,du\le c\lVert g-q\rVert_1\).
Letting first \(\varepsilon\to0\) and then \(\delta\to0\) proves

\[
g(\phi_\varepsilon(\cdot))\longrightarrow g(\cdot/c)
\quad\text{in }L^1([a,b]).
\]

Now use the calendar-time representation directly:

\[
M_{[a,b]}(h_\varepsilon)
=c+\frac{\varepsilon}{b-a}
\int_a^b g(\phi_\varepsilon(u))\,du.
\]

The established \(L^1\) convergence and the change of variables \(u=c\tau\)
give equation (11). Consequently,

\[
M_{[a,b]}(c+\varepsilon g)-M_{[a,b]}(c-\varepsilon g)
=2\varepsilon DM_{[a,b],c}[g]+o(\varepsilon).
\tag{12}
\]

The derivative weight is therefore the sharp window indicator in \(L^2\). The ratio of means over two distinct windows is directionally differentiable by the quotient rule; at the constant history its derivative weight is the nonzero difference of the two normalised window indicators. \(\square\)

---

## 6. Bounded theorem: a finite expected SFS cannot identify a sharp calendar window

The original SFS theorem characterises the identified **linear transformed-time** functionals. Lemma 2 permits a bounded statement about the actual historical coordinate.

### Proposition 1. Population-genetic operator bridge

Assume a neutral, panmictic, time-inhomogeneous Kingman coalescent, the infinite-sites mutation model, a finite present-day haploid sample of size \(n\), a fixed mutation and absolute-scale convention, and a common known history after \(T\). For \(m=2,\ldots,n\), define

\[
c_m(h)=\int_0^T h(\tau)e^{-\binom m2\tau}\,d\tau+c_m^{\mathrm{tail}}.
\tag{13}
\]

The exact expected unfolded branch-length spectrum is \(\gamma=W_n c\), where the classical coalescent-to-spectrum matrix \(W_n\) is invertible. Under a declared infinite-sites convention with mutation intensity \(\kappa_\mu\) per unit branch length, the expected mutation-count SFS is \(E[X]=\kappa_\mu\gamma\). Conditional on a segregating mutation, the normalised SFS composition is \(p=\gamma/(\mathbf1^\top\gamma)\). Thus \(\kappa_\mu\) and the absolute time/size scale must be fixed or independently anchored for absolute quantities; normalisation removes the common mutation factor and also discards overall scale. The history-dependent part is a finite-rank linear operator whose adjoint range is the span of the continuous kernels \(e^{-\binom m2\tau}\). A known linear preprocessing \(L\)—including folding, bin deletion or aggregation—replaces the operator by \(LW_n\) and cannot enlarge that span.

#### Justification

Bhaskar and Song (2014, equation (4)) express \(c_m=E[T_{m,m}]\) as the Laplace transform of the time-rescaled population-size history. Their Lemma 1 and its proof—especially equations (7) and (8)—derive the invertible route from expected branch lengths through lineage-state times to \((c_2,\ldots,c_n)\), up to the common positive scale removed by SFS normalisation. Their Lemma 13 supplies the folding parity identity used below. This package constructs \(W_n\) by exact rational arithmetic and tests parity, invertibility and agreement with the generator route. The bridge concerns the expected one-locus summary. It does not identify the full linked sequence experiment or any history-dependent covariance or higher moment.

### Proposition 2. Exact information retained by conventional folding

Let \(Z_n\) be the total-preserving folding matrix and \(Y_n=Z_nW_n\). Bhaskar and Song's coefficient-parity identity gives \((Y_n)_{d,m}=0\) for odd \(m\). Since \(Z_n\) has row rank \(r=\lfloor n/2\rfloor\) and \(W_n\) is invertible, the square even-column block has rank \(r\). Thus the unnormalised exact folded expected SFS is linearly equivalent to

\[
(c_2,c_4,\ldots,c_{2r}).
\tag{14}
\]

The package checks the identity and nonzero exact determinants for every \(2\le n\le30\), and includes an exact \(n=5\) direction that changes the unfolded expected SFS while leaving the folded expected SFS unchanged.

### Theorem 4. Exact finite-expected-summary calendar non-identification

Fix \(T>0\). Let the admissible class contain an \(L^\infty\) neighbourhood on \([0,T]\) of the constant history \(h_0=c>0\), with a common known tail after \(T\). Let the exact finite expected summary be

\[
\xi(h)=Ah+b,
\]

where \(A:L^2[0,T]\to\mathbb R^d\) has finite rank and

\[
\operatorname{ran}A^*\subset C[0,T].
\]

Proposition 1 establishes that this includes every expected finite one-population SFS under its stated model, followed by any known linear preprocessing. Let \(0\le a<b<cT\).

Then the calendar-window mean \(M_{[a,b]}\) is not point-identified by either \(\xi(h)\) or its normalisation. A ratio of means over two distinct calendar windows is also not point-identified.

#### Proof

At \(h_0=c\), the derivative weight for \(M_{[a,b]}\) is

\[
w(\tau)=\frac{\mathbf1_{[a/c,b/c]}(\tau)}{(b-a)/c}.
\]

The finite-dimensional space \(V=\operatorname{ran}A^*\) contains continuous functions. The step function \(w\) does not belong to \(V\). Let

\[
g=w-P_Vw,
\]

where \(P_V\) is the \(L^2\) projection. Then \(g\) is bounded, \(Ag=0\), and

\[
DM_{[a,b],h_0}[g]
=
\langle w,g\rangle
=
\|g\|_2^2>0.
\]

Extend \(g\) by zero after \(T\). For sufficiently small \(\varepsilon>0\), both

\[
h_\pm=h_0\pm\varepsilon g
\]

remain positive and admissible. Since \(Ag=0\),

\[
\xi(h_+)=\xi(h_-)
\]

exactly, so their normalised summaries also agree exactly. Equation (12) shows that \(M_{[a,b]}(h_+)\ne M_{[a,b]}(h_-)\) for all sufficiently small positive \(\varepsilon\).

For a ratio over two distinct windows, Lemma 2 and the quotient rule give a nonzero difference of normalised step functions at \(h_0\). It is again outside the finite continuous kernel span, and the same symmetric-perturbation argument applies. \(\square\)

### Consequences

1. **No finite sample size closes the unrestricted problem.** More sampled haplotypes add kernels, but any finite span remains continuous and finite-dimensional.
2. **Unfolding does not solve the calendar problem.** The theorem already assumes the richer exact finite summary.
3. **Folding cannot identify this target.** Folding is a linear compression of the expected unfolded spectrum and only enlarges its null space. Folding can nevertheless remove ancestral-state nuisance or improve a particular finite-data procedure.
4. **A specified fixed-covariance location model inherits the collision.** Equal means imply equal laws for an independent-Poisson model with the same mean vector, a conditional multinomial composition model with the same normalised mean, or a Gaussian location model with common fixed covariance. History-dependent covariance, linkage and higher moments lie outside this theorem and may restore information.
5. **Parametric recovery is class identification.** A piecewise family may forbid the null perturbation and return a unique calendar history. The uniqueness belongs to that family.
6. **Smooth windows change stability, not the principle.** A sufficiently smooth target may lie close to the kernel span and be estimable at a declared resolution. A sharp historical label does not acquire that resolution merely because a plotted curve is sharp.

### Proposition 3. Analytic same-expected-SFS family for every finite sample

For any finite \(n\ge3\), write \(a_m=\binom{m}{2}\) and choose distinct positive poles \(\beta_1,\ldots,\beta_n\). Define

\[
G_n(s)=\frac{\prod_{m=2}^n(s-a_m)}{\prod_{j=1}^n(s+\beta_j)}
=\sum_{j=1}^n\frac{r_j}{s+\beta_j},
\]

where

\[
r_j=\frac{\prod_{m=2}^n(-\beta_j-a_m)}{\prod_{\ell\ne j}(\beta_\ell-\beta_j)}.
\]

Then

\[
g_n(\tau)=\sum_{j=1}^n r_je^{-\beta_j\tau}
\]

has \(\mathcal Lg_n(a_m)=0\) for every \(m=2,\ldots,n\). For sufficiently small \(\varepsilon>0\), the positive histories \(c\pm\varepsilon g_n\) therefore have the same exact finite-\(n\) expected unfolded SFS and every linear compression of it. This supplies an analytic null family for every finite sample. The projection proof in Theorem 4 additionally guarantees a null direction that changes any specified sharp calendar target.

### First-order joint-SFS statement

For a differentiable finite joint-SFS map whose sensitivity functionals at a regular history have continuous kernels, a sharp calendar target has a discontinuous local weight and so is not in the adjoint range on the full history space. This establishes a target-changing null direction in the linearised experiment.

This is **not** an exact local-fibre theorem for an infinite-dimensional nonlinear joint-SFS map. Such a theorem would require a stated Banach-space constant-rank or submersion result with a complemented kernel and range, or a finite-dimensional parameterisation shown to contain the relevant null direction. The exact one-population theorem above is global because the transformed-history expected-summary observation is affine.

---

## 7. Exact analytic collision

For \(n=3\) sampled haplotypes, the expected unfolded SFS is an invertible transform of the two first-coalescence moments

\[
c_2=\mathcal Lh(1),
\qquad
c_3=\mathcal Lh(3).
\]

Define

\[
g(\tau)=4e^{-\tau}-15e^{-2\tau}+12e^{-3\tau}.
\]

Its Laplace transform is

\[
\mathcal Lg(s)
=
\frac4{s+1}-\frac{15}{s+2}+\frac{12}{s+3}
=
\frac{(s-1)(s-3)}{(s+1)(s+2)(s+3)}.
\tag{15}
\]

Therefore

\[
\mathcal Lg(1)=\mathcal Lg(3)=0
\]

exactly. Set

\[
h_\pm(\tau)=1\pm\frac45g(\tau).
\tag{16}
\]

Writing \(x=e^{-\tau}\), we have \(g=4x-15x^2+12x^3\). Its maximum is \(1\), and its minimum is \(-4/9\). Hence

\[
h_-\ge\frac15,
\qquad
h_+\ge\frac{29}{45}.
\]

Both are valid positive histories, and equation (15) gives the identical moment vector \((c_2,c_3)=(1,1/3)\), hence identical exact expected unfolded SFS values. Folding cannot distinguish them either. Both histories tend to one, so their cumulative calendar-time maps diverge and define valid histories for all past times.

For the dimensionless illustrative calendar-time claim window \([0.3,0.6]\) and reference window \([0,0.1]\), closed-form integration of \(h_\pm^2\), with high-precision inversion of equation (7), gives:

| History | Claim mean | Reference mean | Calendar ratio |
|---|---:|---:|---:|
| \(h_+\) | 0.6978366286 | 1.5817432590 | **0.4411819836** |
| \(h_-\) | 1.3422452731 | 0.7483626146 | **1.7935760644** |

These dimensionless windows are not a rescaling of the 813–930 ka interval. The
machine receipt retains the full high-precision values.

The same exact finite expected SFS supports opposite directional target values under the same definition. No sampling error, covariance estimate, optimiser or fitted tail is involved in this example.

![Distinct histories with the same exact finite expected SFS; the displayed time coordinate and target windows are dimensionless, not a rescaling of 813–930 ka](figures/exact_same_sfs_histories.png){ width=96% }

\clearpage

![Opposite calendar target values from the same exact finite expected SFS for dimensionless illustrative windows, not the 813–930 ka interval](figures/calendar_conclusion_collision.png){ width=96% }

---

## 8. Folding: exact information retained and projective information lost

For \(n\) sampled haplotypes, let \(r=\lfloor n/2\rfloor\). In the unnormalised Kingman representation, conventional folding retains the even-lineage moments

\[
c_2,c_4,\ldots,c_{2r}
\]

and removes the odd-lineage coordinates. Thus the unnormalised folded moment space has dimension \(r\), compared with \(n-1\) for the unfolded spectrum.

### Theorem 5. Folded finite-functional identification

Under Proposition 1's model and the same fixed-scale, common-known-tail and positive-neighbourhood assumptions as Theorem 4, let \(w\in L^\infty[0,T]\). The bounded linear transformed-time functional

\[
F_w(h)=\int_0^T w(\tau)h(\tau)\,d\tau
\]

is point-identified by the exact unnormalised folded expected SFS if and only if

\[
w\in\operatorname{span}\left\{e^{-\binom{2j}{2}\tau}:j=1,\ldots,r\right\}
\quad\text{almost everywhere}.
\tag{17}
\]

#### Proof

Proposition 2 recovers exactly the even moments \(c_2,c_4,\ldots,c_{2r}\), so every weight in the displayed span is identified after the common tail is subtracted. Conversely, if \(w\) lies outside the span, let \(g=w-Pw\) be its \(L^2\) residual. Because \(w\) is essentially bounded and \(Pw\) belongs to a finite span of bounded exponentials, \(g\in L^\infty\). It is orthogonal to every retained even kernel and nonzero. Sufficiently small symmetric perturbations of a positive interior history remain admissible, give the same folded expected spectrum, and change \(F_w\) by \(2\varepsilon\|g\|_2^2\). \(\square\)

This theorem is a functional consequence of the parity/kernel result in Bhaskar and Song (2014), not a claim that their folded-spectrum result is new here. The exact if-and-only-if estimand formulation and its package implementation remain an unrefereed candidate contribution with provisional priority.

After normalisation, the folded composition lies in an \((r-1)\)-dimensional simplex. Without an independent scale anchor, it supplies at most \(r-1\) independent projective coordinates. Samples of sizes \(2r\) and \(2r+1\) have the same folded moment space; the extra odd haplotype adds no new folded kernel.

Folding can remove a nuisance. If \(R_n\) reverses ancestral orientation and \(F_n\) is the conventional fold, then

\[
F_nR_n=F_n.
\]

This invariance does not mean that folding adds demographic information. It means that one nuisance direction and several historical directions are removed together.

---

## 9. Joint spectra: augmentation rather than magic

Let \(p_J\) be a joint SFS and \(M\) its marginalisation map. Then

\[
p_M=Mp_J.
\]

The global fibre of the joint observation is contained in the marginal fibre. Locally,

\[
\ker Dp_J\subseteq\ker Dp_M,
\]

and target information satisfies

\[
\mathcal I_T(p_M)\le\mathcal I_T(p_J).
\]

Joint bins restore a target only when they respond to a target-changing direction erased by the marginals. Population labels, migration and shared-frequency classes can provide that response. A larger table of bins is not itself proof of target identification.

### Evidence boundary for joint examples

An earlier package reported a two-population numerical illustration, but this
candidate does not ship the model definitions, joint means, covariance
construction or search record needed to regenerate it. The numerical example
is therefore excluded from the current claims, figures, receipts and ledgers.
It may return only as a separately reconstructible extension with complete
lineage and a clean regeneration command.

The data-processing inequalities above require no such example. They establish
only that known marginalisation or folding cannot increase the stated
first-order information. Whether a particular joint, two-locus or linked
summary restores a particular demographic target remains an empirical and
model-specific question requiring calibrated covariance and a declared
decision rule.

---

## 10. What “realistic covariance” must mean

A scalar effective-site count is not a covariance model. A one-genealogy-per-effective-block simulation is also not an empirical recombination-block covariance. It can be a stress test, but it should not carry a substantive verdict.

A decision-grade covariance analysis requires block-level genomic contributions produced under the same mask, ascertainment, polarisation and population sampling as the fitted spectrum.

Let \(X_b\) be the raw unfolded, folded or joint SFS contribution from block \(b\). The analysis should:

1. freeze physical or recombination blocks before looking at target endpoints;
2. retain the same block identities across populations and processing variants;
3. estimate the covariance of \(\sum_bX_b\), or bootstrap the final composition directly;
4. transform counts to proportions with the simplex Jacobian or use bootstrap replicates without inverting an unstable covariance;
5. predeclare any shrinkage or support truncation when the number of bins approaches the number of blocks;
6. calibrate the target statistic, profile distance or likelihood ratio by resampling whole blocks;
7. report sensitivity to block length and chromosome deletion;
8. hold out linkage disequilibrium, two-locus, haplotype or ancestral-recombination-graph summaries for mechanism checks rather than fitting and validating with the same statistic.

Gutenkunst and colleagues explicitly treated linkage as changing the variance, not the one-locus expectation, and used linkage-preserving bootstrap uncertainty. Godambe-information and blockwise-likelihood methods formalise the same requirement. Two-locus and recombination-transition methods can also add mean information unavailable in a one-locus spectrum.

The empirical covariance question is therefore answerable, but it requires data that the present aggregate spectra do not contain.

---

## 11. The 813–930 ka human bottleneck: what now follows

Hu and colleagues reported an effective breeding-population estimate under their fitted model of roughly 1,280 individuals between about 930 and 813 ka; this is not a census headcount. Deng, Nielsen and Song argued that a smooth history can induce a spurious FitCoal bottleneck. Cousins and Durvasula found that a bottleneck-free panmictic model fitted selected processed spectra better. PHLASH, using recombining sequence data and posterior uncertainty, found little support for the claimed severe reduction across 159 populations. Cousins, Scally and Durbin found that recombination-transition information supports deep ancestral structure and also inferred a bottleneck in the major ancestral branch. Zhou and colleagues’ 2026 response defended FitCoal’s numerical accuracy using ten billion simulations and reported fossil and palaeoclimate consistency.

The literature therefore contains disagreements about numerical forward calculations, data processing, parametric classes, structure and external corroboration. The exact theorem here does not depend on resolving those disputes.

### What the theorem establishes

The formal result directly covers sharp calendar-window means and ratios over
the declared broad class. It therefore blocks treating a uniquely fitted curve
as an unrestricted estimate of those targets. A narrow confidence interval
inside FitCoal, mushi or another selected family does not measure variation
across all states in the SFS fibre.

Calendar timing, nadir, duration, panmictic interpretation, population
specificity and relationship to fossil or climatic events are **separate
targets**. This candidate does not assert a separate non-identification theorem
for each. Every one requires its own target-observation analysis. Even a
well-identified coalescence-rate history is not automatically an effective
breeding-population or census history: population structure, reproductive
variance and generation conventions require an explicit biological bridge.

### What the theorem does not establish

The theorem does not show that every finite-dimensional bottleneck family is unidentified. Bhaskar–Song-type restrictions can make such a family injective. Nor does it show that linked sequence data, joint spectra, ancient DNA or fossils cannot identify or corroborate a narrower claim.

### Correct evidence label

A necessary matched genomic comparison would use the same processed data and empirical block covariance to compare severe, smooth and structured alternatives. Linked sequence evidence, ancient DNA, fossils and other external observations may supply additional discrimination. Until the declared target survives those relevant checks, the detailed event should be labelled:

> **model-conditional and actively disputed, with linked and external evidence supporting different mechanisms and severities.**

No stronger “class-identified” label is warranted until injectivity of the relevant target-observation map has been proved or comprehensively audited over the declared class. Algorithmic uniqueness, local rank, global class identification, practical distinguishability and unrestricted identification are different claims.

---

## 12. How the result speaks to four expert communities

### Population genetics

The theorem respects the established distinction between unrestricted non-identifiability and restricted-family identifiability. It adds the missing coordinate result: even if a transformed-time functional were estimable, a calendar claim must use each history’s inverse cumulative coalescent map. The explicit null pair works through the standard finite Laplace representation and can be checked by hand.

### Statistics and inverse problems

The main object is a target on an observation quotient. Resolution kernels answer which smoothed functional an estimator measures; target information quantifies the best local signal-to-noise ratio for a unit target change in a declared tangent experiment. Zero first-order information is not, by itself, exact nonlinear non-identification; the \(\theta^3\) example in Section 4 makes that distinction explicit. A small positive value is ill-conditioning. Regularisation changes the selected solution, not the fibre.

### Econometrics and causal identification

The result is the exact analogue of aggregation without sufficiency. A summary licences a decision only if the target is constant on its fibres. The local kernel condition is a rank condition; the global condition is factorisation. Partial-identification bounds should range over a declared admissible class rather than report only conditional posterior or bootstrap uncertainty.

### Palaeoanthropology and human evolutionary genetics

The theorem blocks a particular inferential shortcut: chronological agreement between a fitted SFS event and a fossil or climate episode cannot retroactively identify the genomic event. External evidence can corroborate, discriminate mechanisms or supply a prior, but the bridge must be explicit and prospectively testable.

![The three identification gates](figures/three_identification_gates.png){ width=82% }

---

## 13. Decisive empirical study

A decision-grade empirical test of the proposed ancient event should freeze the following before fitting.

### Claim vector

\[
T=(\text{mean size in 813–930 ka},\ \text{nadir},\ \text{duration},\ \text{timing},\ \text{panmixia-versus-structure}).
\]

The primary target should be one calendar-time functional. The other components remain secondary until the primary observation and covariance pass.

### Observation ladder

1. unfolded one-population SFS where ancestral state is defensible;
2. conventional folded SFS from the same sites;
3. joint SFS across predeclared populations;
4. blockwise SFS covariance;
5. two-locus or linkage-disequilibrium summaries;
6. haplotype or ancestral-recombination-graph summaries;
7. ancient DNA and palaeoanthropological checks not used to tune the genomic model.

### Model ladder

- severe FitCoal-like bottleneck;
- smooth panmictic histories;
- piecewise and spline families with matched complexity budgets;
- structured and admixture histories;
- linked-selection and mutation/recombination-map sensitivities.

### Decision rule

For each target, minimise and maximise over every model in the shared compatibility set. Report:

- exact or profile identified set;
- block-bootstrap uncertainty;
- processing sensitivity;
- which augmentation removes which target-changing direction;
- held-out predictive checks;
- a falsifier for the severe-event interpretation.

The severe narrative survives only if the upper bound on the calendar-window ratio remains below the predeclared severity threshold across the shared class, while structured and smooth alternatives fail linked or external predictions.

---

## 14. Priority boundary and claim ceiling

The formula-first priority audit materially narrows the originality claim. Myers,
Fefferman and Patterson (2008) already distinguish calendar and genetic time,
construct positive calendar-time histories with the same allelic spectrum,
describe invisible bottlenecks, and interpret the data as projections onto
exponential kernels. Bhaskar and Song (2014) supply the finite-sample Laplace
coordinates, scale equivalence, restricted-family identifiability and folded
parity. The global fibre criterion, constant-rank argument, Gaussian information
formula and projection construction are standard.

This candidate is therefore offered as a **target-specific formalisation and
finite-sample synthesis**, not as the discovery of demographic
non-identifiability or of the calendar/genetic-time mechanism. Its distinct
objects are:

- a formal sharp-calendar-window mean and ratio, with the inverse time map
  carried through the derivative;
- a bounded theorem showing that these targets do not factor through any finite
  expected one-population SFS over the declared class;
- an elementary positive \(n=3\) rational-exponential witness with opposite
  target values; and
- a target-information and empirical-design language joining exact fibres,
  coordinate validity and genomic-block covariance.

The bounded search found the first three ingredients separately in earlier work
but did not find the same sharp-window statement or the same \(n=3\) witness.
That negative result does not establish historical priority. The allowed claim is
“not found in the bounded formula- and citation-level search documented in the
package”; “first”, “novel” and “priority established” are forbidden.

The strongest defensible conclusion is:

> **Finite spectra identify finite quotients of demographic history. A calendar narrative is licensed only when its target factors through that quotient, uses the correct history-dependent time map and remains distinguishable under empirical genomic covariance. Sharp calendar-window means fail the first gate over unrestricted positive histories. Joint and linked observations can restore selected directions, but only a target-specific analysis can show that they restore the historical claim.**

---

## 15. Sanity checks

- The explicit null direction has exact rational Laplace zeros at both \(n=3\) lineage rates.
- Positivity bounds are exact: \(h_-\ge1/5\), \(h_+\ge29/45\).
- Calendar means use analytic integrals of \(h^2\) and 90-digit inversion of cumulative calendar time.
- 120 deterministic tests pass in ordinary mode; optimised replay is checked through explicit exception-based receipt gates because Python removes bare test assertions under `-O`.
- The projective Jacobian agrees with a centred finite difference.
- Target information detects an invisible target-changing direction and matches a closed-form identified case.
- Directional information decreases under compression in the numerical control.
- Exact folded parity, rank and null-direction checks pass through sample size 30.
- Eleven hostile mutation and negative controls fail closed, including corrupted Laplace values, calendar ratios and swapped history labels; one additional clean comparison makes 12 mutation-suite test cases.
- Immutable scientific files and mutable replay logs are separated in the release manifest.

---

## References

### SFS identification and inverse limits

Bhaskar, A., & Song, Y. S. (2014). Descartes’ rule of signs and the identifiability of population demographic models from genomic variation data. *The Annals of Statistics, 42*(6), 2469–2493. https://doi.org/10.1214/14-AOS1264

Polanski, A., & Kimmel, M. (2003). New explicit expressions for relative frequencies of single-nucleotide polymorphisms with application to statistical inference on population growth. *Genetics, 165*(1), 427–436. https://doi.org/10.1093/genetics/165.1.427

Tavaré, S. (1984). Line-of-descent and genealogical processes, and their applications in population genetics models. *Theoretical Population Biology, 26*(2), 119–164. https://doi.org/10.1016/0040-5809(84)90027-3

Fu, Y.-X. (1995). Statistical properties of segregating sites. *Theoretical Population Biology, 48*(2), 172–197. https://doi.org/10.1006/tpbi.1995.1025

Myers, S., Fefferman, C., & Patterson, N. (2008). Can one learn history from the allelic spectrum? *Theoretical Population Biology, 73*(3), 342–348. https://doi.org/10.1016/j.tpb.2008.01.001

Baharian, S., & Gravel, S. (2018). On the decidability of population size histories from finite allele frequency spectra. *Theoretical Population Biology, 120*, 42–51. https://doi.org/10.1016/j.tpb.2017.12.008

Terhorst, J., & Song, Y. S. (2015). Fundamental limits on the accuracy of demographic inference based on the sample frequency spectrum. *Proceedings of the National Academy of Sciences, 112*(25), 7677–7682. https://doi.org/10.1073/pnas.1503717112

Rosen, Z., Bhaskar, A., Roch, S., & Song, Y. S. (2018). Geometry of the sample frequency spectrum and the perils of demographic inference. *Genetics, 210*(2), 665–682. https://doi.org/10.1534/genetics.118.300733

Kim, J., Mossel, E., Rácz, M. Z., & Ross, N. (2015). Can one hear the shape of a population history? *Theoretical Population Biology, 100*, 26–38. https://doi.org/10.1016/j.tpb.2014.12.002

Johndrow, J. E., & Palacios, J. A. (2019). Exact limits of inference in coalescent models. *Theoretical Population Biology, 125*, 75–93. https://doi.org/10.1016/j.tpb.2018.11.004

### Joint, blockwise and linkage information

Gutenkunst, R. N., Hernandez, R. D., Williamson, S. H., & Bustamante, C. D. (2009). Inferring the joint demographic history of multiple populations from multidimensional SNP frequency data. *PLOS Genetics, 5*(10), e1000695. https://doi.org/10.1371/journal.pgen.1000695

Ragsdale, A. P., & Gutenkunst, R. N. (2017). Inferring demographic history using two-locus statistics. *Genetics, 206*(2), 1037–1048. https://doi.org/10.1534/genetics.117.201251

Coffman, A. J., Hsieh, P. H., Gravel, S., & Gutenkunst, R. N. (2016). Computationally efficient composite likelihood statistics for demographic inference. *Molecular Biology and Evolution, 33*(2), 591–593. https://doi.org/10.1093/molbev/msv255

Lohse, K., Chmelik, M., Martin, S. H., & Barton, N. H. (2016). Efficient strategies for calculating blockwise likelihoods under the coalescent. *Genetics, 202*(2), 775–786. https://doi.org/10.1534/genetics.115.183814

Cousins, T., Scally, A., & Durbin, R. (2025). A structured coalescent model reveals deep ancestral structure shared by all modern humans. *Nature Genetics, 57*, 856–864. https://doi.org/10.1038/s41588-025-02117-1

### Human bottleneck dispute

Hu, W., Hao, Z., Du, P., et al. (2023). Genomic inference of a severe human bottleneck during the Early to Middle Pleistocene transition. *Science, 381*(6661), 979–984. https://doi.org/10.1126/science.abq7487

Deng, Y., Nielsen, R., & Song, Y. S. (2025). A previously reported bottleneck in human ancestry 900 kya is likely a statistical artifact. *Genetics, 229*(1), iyae192. https://doi.org/10.1093/genetics/iyae192

Cousins, T., & Durvasula, A. (2025). Insufficient evidence for a severe bottleneck in humans during the Early to Middle Pleistocene transition. *Molecular Biology and Evolution, 42*(2), msaf041. https://doi.org/10.1093/molbev/msaf041

Terhorst, J. (2025). Accelerated Bayesian inference of population size history from recombining sequence data. *Nature Genetics, 57*, 2570–2577. https://doi.org/10.1038/s41588-025-02323-x

Zhou, S., Zhou, Y., Di Vincenzo, F., et al. (2026). Severe bottleneck of ancient *Homo* populations: Insights from computational modeling and relevant fossil evidence. *Molecular Biology and Evolution, 43*(7), msag157. https://doi.org/10.1093/molbev/msag157

### Resolution and partial identification

Backus, G., & Gilbert, F. (1968). The resolving power of gross Earth data. *Geophysical Journal of the Royal Astronomical Society, 16*(2), 169–205. https://doi.org/10.1111/j.1365-246X.1968.tb00216.x

Chernozhukov, V., Lee, S., & Rosen, A. M. (2013). Intersection bounds: Estimation and inference. *Econometrica, 81*(2), 667–737. https://doi.org/10.3982/ECTA8718

# Folded-spectrum identification theorem

## Scope

Let `n >= 2` be the number of sampled haplotypes and put

\[
r=\lfloor n/2\rfloor,\qquad a_m={m\choose 2}.
\]

In transformed coalescent time, write

\[
c_m(h)=\int_0^\infty h(\tau)e^{-a_m\tau}\,d\tau,
\qquad m=2,\ldots,n.
\]

Let \(\gamma=(\gamma_1,\ldots,\gamma_{n-1})^\top\) be the expected unfolded branch-length spectrum. The standard coalescent-to-spectrum bridge has

\[
\gamma=W_n c,
\]

where \(W_n\) is invertible. Define the total-preserving folding operator \(Z_n\) by

\[
(Z_n\gamma)_d=
\begin{cases}
\gamma_d+\gamma_{n-d},&d<n-d,\\
\gamma_d,&d=n-d,
\end{cases}
\qquad d=1,\ldots,r.
\]

Thus the exact folded spectrum is \(f=Z_n\gamma=Y_n c\), where \(Y_n=Z_nW_n\).

## Lemma 1: exact information retained by folding

The coefficient parity identity

\[
(W_n)_{n-b,m}=(-1)^m(W_n)_{b,m}
\]

implies

\[
(Y_n)_{d,m}=0\qquad\text{for every odd }m.
\]

Moreover, the square submatrix formed by the even columns

\[
Y_n^{\mathrm{even}}
=Y_n[:,\{2,4,\ldots,2r\}]
\]

is invertible. Hence the unnormalised exact folded spectrum is linearly equivalent to

\[
(c_2,c_4,\ldots,c_{2r}).
\]

### Proof

The parity identity gives the zero odd columns directly; for an even middle bin, the same identity forces its odd-m entries to vanish. The matrix \(Z_n\) has full row rank \(r\), and \(W_n\) is invertible, so

\[
\operatorname{rank}(Y_n)=\operatorname{rank}(Z_nW_n)=r.
\]

Only the \(r\) even columns can be nonzero. They must therefore have rank \(r\), making \(Y_n^{\mathrm{even}}\) nonsingular. ∎

This finite-coordinate result is implicit in the proof of Bhaskar and Song's folded-spectrum identifiability theorem. The extension below converts it into an exact characterisation of every bounded linear historical estimand, parallel to the current unfolded theorem.

## Theorem 2: finite folded-SFS functional identification

Fix \(T>0\). Define

\[
k_m(\tau)=e^{-a_m\tau},
\qquad
V_n^{\mathrm{fold}}
=\operatorname{span}\{k_2,k_4,\ldots,k_{2r}\}
\subset L^2[0,T].
\]

For an essentially bounded weight \(w\in L^\infty[0,T]\), let

\[
F_w(h)=\int_0^T w(\tau)h(\tau)\,d\tau.
\]

Assume:

1. absolute scale is fixed;
2. all admissible histories share a known tail after \(T\); and
3. the admissible class contains an \(L^\infty\)-neighbourhood on \([0,T]\) of a history bounded away from zero.

Then \(F_w\) is point-identified by the exact finite-\(n\) expected folded SFS over that class **if and only if**

\[
w\in V_n^{\mathrm{fold}}\quad\text{almost everywhere}.
\]

### Proof

If

\[
w=\sum_{j=1}^{r}q_j k_{2j},
\]

then Lemma 1 recovers \(c_2,c_4,\ldots,c_{2r}\) from the exact folded spectrum. After subtracting the common known tail,

\[
F_w(h)=\sum_{j=1}^{r}q_j
\int_0^T h(\tau)e^{-a_{2j}\tau}\,d\tau
\]

is therefore known.

Conversely, suppose \(w\notin V_n^{\mathrm{fold}}\). Let

\[
g=w-P_{V_n^{\mathrm{fold}}}w
\]

on \([0,T]\), and extend \(g\) by zero afterwards. The residual is bounded because \(w\) is bounded and the projection lies in a finite-dimensional space of continuous functions. It is orthogonal to every retained even kernel:

\[
\int_0^T g(\tau)e^{-a_{2j}\tau}\,d\tau=0,
\qquad j=1,\ldots,r.
\]

Choose a positive baseline \(h_0\) in the stated neighbourhood and sufficiently small \(\varepsilon>0\) so that

\[
h_\pm=h_0\pm\varepsilon g
\]

remain positive and admissible. The two histories have equal \(c_{2j}\) for every retained even lineage count. Lemma 1 therefore gives them the same exact folded spectrum. Yet

\[
F_w(h_+)-F_w(h_-)
=2\varepsilon\langle w,g\rangle
=2\varepsilon\lVert g\rVert_2^2>0.
\]

Thus \(F_w\) is not point-identified. ∎

## Immediate consequences

### Dimension and lost directions

The folded identified space has dimension

\[
\dim V_n^{\mathrm{fold}}=\lfloor n/2\rfloor,
\]

against \(n-1\) for the unfolded spectrum. Within the unfolded finite-kernel space, folding removes exactly

\[
(n-1)-\lfloor n/2\rfloor
=\lfloor(n-1)/2\rfloor
\]

directions. In coalescence-moment coordinates these are precisely the odd-lineage coordinates

\[
c_3,c_5,\ldots,c_{2\lfloor(n-1)/2\rfloor+1}.
\]

### Even–odd sample-size plateau

For every \(r\ge1\), samples of sizes \(2r\) and \(2r+1\) identify the same folded functional space:

\[
V_{2r}^{\mathrm{fold}}=V_{2r+1}^{\mathrm{fold}}.
\]

The extra haplotype in an odd sample adds an unfolded frequency class but no new folded kernel. The next new folded kernel appears when the sample size reaches \(2r+2\).

### Generic historical targets remain unidentified

A sharp interval average has a step-function weight, so it is not a finite linear combination of the retained analytic exponentials. Point values and detailed curve shapes remain outside the identified space. Folding therefore does not alter the kind of unrestricted historical claim that fails; it reduces the number of exact kernel averages available to constrain it.

### Normalised folded spectra

A normalised folded spectrum identifies the even-moment vector only up to a common positive scale. Absolute linear functionals require mutation-rate or equivalent scale information. Ratios of two nonzero functionals whose weights lie in \(V_n^{\mathrm{fold}}\) remain scale-free and identifiable.

### Known linear preprocessing

The same argument covers any known linear compression \(L\) of the unfolded expected spectrum. If

\[
y=LW_nc,
\]

then the point-identified essentially bounded linear weights are exactly

\[
\left\{
\sum_{m=2}^n q_m k_m:
q\in\operatorname{row}(LW_n)
\right\}.
\]

Folding is the special case in which this row space is the coordinate span of the even lineage counts. Dropping singletons, masking bins or combining classes must therefore be analysed through the *composed* operator; such processing may retain fewer than \(r\) directions.

## Proposition 3: explicit folded-only analytic null family

Let

\[
\lambda_j={2j\choose2},\qquad j=1,\ldots,r,
\]

and choose \(r+1\) distinct positive numbers \(\beta_1,\ldots,\beta_{r+1}\). Define

\[
G_n^{\mathrm{fold}}(s)
=\frac{\prod_{j=1}^{r}(s-\lambda_j)}
       {\prod_{\ell=1}^{r+1}(s+\beta_\ell)}
=\sum_{\ell=1}^{r+1}\frac{\rho_\ell}{s+\beta_\ell},
\]

where

\[
\rho_\ell
=\frac{\prod_{j=1}^{r}(-\beta_\ell-\lambda_j)}
       {\prod_{q\ne\ell}(\beta_q-\beta_\ell)}.
\]

Then

\[
g_n^{\mathrm{fold}}(\tau)
=\sum_{\ell=1}^{r+1}\rho_\ell e^{-\beta_\ell\tau}
\]

satisfies

\[
\mathcal Lg_n^{\mathrm{fold}}(a_{2j})=0
\quad(j=1,\ldots,r),
\]

but

\[
\mathcal Lg_n^{\mathrm{fold}}(a_m)\ne0
\quad\text{for every odd }m\in\{3,5,\ldots,n\}.
\]

Thus sufficiently small positive perturbations \(h_\pm=h_0\pm\varepsilon g_n^{\mathrm{fold}}\) have the same exact folded spectrum but different unfolded spectra. This construction isolates the information loss caused by folding; the current full-SFS null family annihilates both spectra and cannot show that difference.

## Exact sanity check: `n=5`

For \(n=5\), the retained rates are \(1\) and \(6\). Choose poles \(1,2,3\):

\[
G(s)=\frac{(s-1)(s-6)}{(s+1)(s+2)(s+3)}
=\frac7{s+1}-\frac{24}{s+2}+\frac{18}{s+3}.
\]

Hence

\[
g(\tau)=7e^{-\tau}-24e^{-2\tau}+18e^{-3\tau}.
\]

At the four lineage rates \((1,3,6,10)\), its exact Laplace-transform values are

\[
(0,-1/20,0,3/143).
\]

The corresponding exact unfolded-SFS change is

\[
\frac1{572}(-57,-29,29,57),
\]

which is nonzero but folds to \((0,0)\). Since \(|g(\tau)|\le49\), the histories

\[
h_\pm(\tau)=1\pm0.01g(\tau)
\]

are globally at least \(0.51\) and therefore positive.

## Machinery change

The existing numerical machinery needs one algebraic substitution:

\[
G_{\mathrm{fold}}=Z_nG,\qquad
u_{\mathrm{fold}}=Z_n\nu,
\]

for every direct history-to-SFS operator \(G\) and fixed-tail vector \(\nu\). Equivalently, rank reduction can work directly with the even moment rows. The linear programmes, dual certificates and resolution-kernel calculations then proceed unchanged, but the covariance model must be transformed consistently:

\[
\Sigma_{\mathrm{fold}}=Z_n\Sigma_{\mathrm{unfold}}Z_n^\top.
\]

For data already supplied only as folded counts, the observation model must use the actual folded-bin likelihood or covariance rather than inventing an unfolded covariance.

## Claim boundary

Bhaskar and Song already proved the parity/kernel statement that folded spectra determine the even coalescence moments and used it for restricted-family identifiability. The result above appears to be the natural folded analogue of the current Evidence Press finite-functional theorem. No claim of bibliographic priority is made. The proof and exact computations in this patch are producer-side only and still require specialist review, an unaffiliated rerun and a full priority search.

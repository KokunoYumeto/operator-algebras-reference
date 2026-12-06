# Operator algebras · checkpoint 30

2026-12-06 22:04:55 UTC. 4,383 of 25,485 originals decided (4,258 kept, 84 merged, 41 dropped). 3/84 present chapters complete. All 4,272 retained units placed once, including 14 additional refinements. 0/59 integrated chapters have both exposition and learned sections.

Messages 001 and 002 continue to govern attribution and readable complete proofs. Read message 003 and the chat addendum on the purchased Takesaki volumes. Last folder listing 2026-12-06 22:03:45 UTC. The attached archive and the working copy match byte for byte.

Since checkpoint 29, 165 additional originals were decided. The lists below give every ID and disposition. The statements are credited to the sources at the locators in their rows. Individual checks with earlier comparison events are recorded in CHECK_EVENTS.tsv.

## Corrected statements and tests

## S148. Williams’s tests for Borel fields of fibre maps and their norms

**Testing a field of maps.** The January 31, 2006 preliminary version and the 2007 AMS edition, §F.3 p.416, (F.4), give a Borel criterion in terms of coefficients against two fundamental sequences. As printed for an arbitrary family of fibre maps, the converse fails. For a non-Borel subset A of [0,1], use trivial scalar bundles, the fundamental sequence constantly 1 on each side, and the continuous fibre maps T_t(z)=1_A(t)z(z−1). All tested coefficients vanish. The constant section 2 is sent to 2·1_A, which is not Borel. The 2007 text goes on to speak of linear maps before introducing boundedness on p.417. Even algebraic linearity on the whole fibre does not suffice. In ℓ² fix v outside the algebraic span of its standard basis. Extend the functional zero on that span and taking v to 1 linearly to ℓ², and multiply it by 1_A(t). Each basis section tests as zero, while v is sent to 1_A. Require each fibre operator to be bounded and linear before applying (F.4). Measurable orthogonalization, finite basis expansions and pointwise limits then prove that every measurable section has a measurable image. Over the analytic Borel bundles in the book, the same expansions on the total space prove Borel measurability of the bundle map. No uniform operator-norm bound is needed.

**Operator norms.** The January 31, 2006 draft, §F.3 p.416 immediately following (F.4), takes the supremum of the ratios on individual nonzero members of a fundamental sequence. Definition F.1 p.410 requires only a total linear span. On a one-point base take the two coordinate vectors of ℂ², repeated, and T(z,w)=z+w. The displayed supremum is 1 and the norm is √2. Pass to all finite Gaussian-rational linear combinations, omit zero denominators and set the value to zero on a zero source fibre. Density proves the norm formula. The 2007 AMS edition p.417 has already made the dense-family correction.

**Zero fibres.** The January 31, 2006 draft §F.1 p.409 allows separable complex Hilbert spaces without a nonzero requirement. Corollary F.9 p.413 indexes its disjoint union starting at dimension one. For a one-point base with zero fibre the total bundle has one point and that disjoint union is empty. Include the Borel zero stratum with its one-point fibre (the complement of the union of the positive/infinite strata), or require nonzero fibres. The 2007 AMS edition adds the nonzero standing assumption on p.409.

The author's October 10, 2025 errata includes a different assertion about fundamental sequences in the integrated space on p.427. The 2007 edition comparisons above use the publisher's page-specific text for pp.409–410, 413, 416–417. Links: https://math.dartmouth.edu/~dana/cpcsa/draft-31Jan06.pdf ; https://www.ams.org/books/surv/134/surv134-endmatter.pdf#page=119 ; https://math.dartmouth.edu/~dana/errata/cpcsa-errata.pdf .

## S149. Supports in Srivastava’s partition of unity proof

7 July 2026 author PDF, §3.3 Theorem 3.14, pp. 106–107, sentence after the choice of ηⱼ. Local finiteness of Vⱼ alone does not imply the separately chosen ηⱼ, required only to be positive on Vⱼ and supported in Oᵢ₍ⱼ₎, have locally finite support. Take Ω=ℝ, sole original cover member O=ℝ, and Vⱼ=(j−0.6,j+0.6), j∈ℤ. Choose admissible 0≤ηⱼ≤1 with plateau on both the closure of Vⱼ and a neighborhood of zero, e.g. by smooth cutoff on this finite union. Then every ηⱼ(0)=1 and the purported locally finite sum diverges. Use a locally finite refinement Vⱼ with a shrinking Wⱼ that still covers and closure Wⱼ⊂Vⱼ, choose bumps positive on Wⱼ and supported in Vⱼ, then normalize. The lattice construction has separately controlled supports and already satisfies this condition.

## S150. Rotation of Taylor’s proposed complex norm

Taylor1937Analytic; Taylor1938Polynomials, 1937 §2 printed p. 278; 1938 §4 printed p. 312, formula for ‖(x,y)‖. The square-sum of the real component norms is declared a complex norm for a general real normed space with the usual couple scalar multiplication. It need not be homogeneous under complex rotations. Take E=ℓ∞²(ℝ), x=(1,0), y=(0,1): square-sum norm of z=x+iy is √2, but after multiplication by exp(iπ/4) both components have norm 1/√2 and the norm is 1. The 1940 paper pp. 97–98 gives the parallelogram obstruction and proves the Hilbert case. Michal–Wyman 1941 §2 Thm. 2 p. 249 gives the valid dual supremum (equivalently angle supremum) and credits Taylor orally after a separable proposal of Paxson.

## S151. Isometric conjugation under a linear homeomorphism

MichalWyman1941Couple, Def. 1.1 p. 247 and immediately before Thm. 3 p. 249, with Thm. 3 condition IV printed p. 250. Complex couple spaces are defined up to linear homeomorphism, but Thm. 3 calls the existence of an isometric conjugation necessary. Isometricity of a conjugation need not survive an equivalent norm. On ℂ² take the closed unit ball to be the convex hull of the phase multiples of Euclidean unit representatives of lines with projective coordinates ∞,0,1,2+i. Each generating vector is exposed by its Euclidean supporting functional; all extreme points belong to this compact generating set. Any conjugate-linear isometry would therefore permute those four lines, giving an anti-Möbius transformation preserving them. Conjugation changes their cross-ratio 2+i to 2−i. The six permutation values are 2+i, (2−i)/5, −1−i, (−1+i)/2, (3−i)/2, (3+i)/5, none equal to 2−i. Thus there is no such isometry, although all complex norms on ℂ² are linearly homeomorphic, in particular to the 1941 couple norm from ℝ². Replace condition IV by boundedness of the conjugation for the stated homeomorphism classification: the real and imaginary projections (I+C)/2 and (I−C)/(2i) give the bounded inverse to the canonical map from the fixed real form complexification. Thm. 2 giving its explicit norm is unaffected.

## S152. Bilinear Parseval, Sobolev indices and transposition in Melrose’s 2004 course

In §9, Lemma 9.2, p. 59, the last line of the proof uses the Fourier transform of the first test in both slots. The second slot must contain the conjugate Fourier transform of the second test, as in (9.5). Take a nonzero first test and vanishing second test to distinguish the two expressions. In the converse proof of Lemma 9.4, p. 59, the conclusion about ξᵅû immediately after the derivative hypothesis should have |α|≤m. With d=m=1 and û=1_{[1,∞)}ξ⁻², u and Du lie in L² and D²u does not. Both numbered lemmas are valid.

On p. 60 the negative-phase expression for the inverse integral at the top of the page needs positive phase, or equivalently the negative-phase integral evaluated at −x. An odd Schwartz test distinguishes the signs. The intermediate conclusion in (9.10) also has an extra (2π)ⁿ. For Schwartz u and φ the complex-linear bilinear identity from absolute Fubini is ∫(Fu)φ=∫u(Fφ); a nonzero even positive Gaussian tests the factor. The displayed definition (9.11) is correct. Proposition 9.6 refers to the definition as (9.7), which is the L² norm equality; use (9.11). Checked both printed page images on the MIT course site.

## S153. Cross-reference in the Russian translation of Hörmander’s Bott calculation

In the Russian publication of Hörmander’s 1969 lecture (1970), §5 p. 93 immediately after (5.5), the Gaussian energy identity proves Lemma 5.2. Lemma 5.1 on the preceding page is the graph-core estimate used in the argument. Both page images were checked. This is a numbering correction only.

## S154. Mixed exponential and the product in standard order

Lerner2010PhaseMetrics, Author Ch. 2 §2.3.5 Thm. 2.3.18 and last line in the proof of Thm. 2.3.19, printed p. 100. The defining mixed exponential for Jᵗ omits t although (2.3.29) includes it. The proof of (2.3.30) then equates the standard product with the unconverted Weyl product of converted symbols. In the author’s convention use Jᵗ=exp(2πit Dₓ·Dξ) and a₁◇a₂=J¹ᐟ²[(J⁻¹ᐟ²a₁)#(J⁻¹ᐟ²a₂)]. For the bounded flat-metric symbol w=exp(2πi(x+ξ/2)), Jᵗw=exp(iπt)w. At t=0 the printed formula gives −w instead of w. With a₁=1 and a₂=w the last-line formula yields −iw rather than w. Both theorem statements about closure and the stated symbolic remainders remain correct. S122 is the distinct missing reflection hypothesis for more general metrics.

## S155. Continuous sections in domains of a field of operators

Lachlan E. MacDonald, *Equivariant KK-theory for non-Hausdorff groupoids*, arXiv:1912.06965v2 (30 December 2019), p. 7, paragraph immediately before Definition 2.8. The primary PDF is https://arxiv.org/pdf/1912.06965v2 . The paragraph identifies a section domain with all ambient continuous sections taking values in the individual fibre domains.

Let X be the one-point compactification of the positive integers, A=C(X), and E=C(X,ℓ²). Let D be the positive diagonal operator De_j=j e_j. Define T as the constant field D on the sections u for which u(x)∈Dom D at every x and x↦Du(x) is continuous. This is a closed, densely defined, positive regular self-adjoint operator on E. Finite coordinate truncations approximate each section uniformly because its image is compact. The two pointwise constant bounded resolvents (D±i)⁻¹ act adjointably on E with ranges precisely Dom T. Evaluation of Dom T at every point is exactly Dom D, since a fixed graph vector gives a constant section.

Now put u(j)=e_j/j and u(∞)=0. This is a continuous section and every value belongs to the correct fibre domain. But Du(j)=e_j does not approach 0 in norm, so u is not in Dom T. For the identity base map the pointwise prescription in Definition 2.8, if read with the preceding ambient-topology characterization, does not even land in E. The completed domain must use continuity of the graph section (and graph-norm vanishing at infinity on a noncompact base), or an equivalent completed graph construction. The bounded adjointable pullback later in the definition is unaffected. This example tests only the displayed v2 formulation; it makes no claim about other sources cited by MacDonald.

OA.1.03 #1005, #1007 and #1008 verify completed domains directly through the actual ranges or section witnesses. No assertion about a foliation Dirac operator is inferred from this example.

## S156. The distance epigraph in the proof of the hypoelliptic power bound

Hörmander, On the Theory of General Partial Differential Operators (1955), Lemma 3.9, p.225, (3.4.9)–(3.4.10). The displayed equations impose equality to μ² for the squared distance, followed by an assertion of solvability for every μ≥M(τ). For dimension one, P(z)=z, y=1 and τ=1, the choices are only ζ=0 and ξ=±1. The minimum is 1 and no pair has distance 2. Impose the polynomial inequality |ζ−ξ|²≤μ² and require μ≥0. Since the minimum is attained here and under the lemma’s hypotheses, projection of the corrected semialgebraic set is precisely the nonnegative epigraph used by the remaining proof on pp.225–226. The stated power-law lemma survives. The coordinator checked the printed p.225 scan.

### OA.1.03 original 992 · The Gaussian de Rham comparison is valid, but strict plurisubharmonicity alone does not give same-weight ∂̄ solvability

Original ID `bott-reduction-the-gaussian-weighted-de-rham-form-of-the-bott-energy-identity`.

On ℂ take φ=(3/2)log(1+|z|²); φ_z z̄=(3/2)(1+|z|²)⁻²>0. The constant coefficient f=1 of d z̄ has finite weighted squared norm proportional to ∫₀^∞r(1+r²)⁻³ᐟ²dr. Suppose u were a solution in this weighted space. Rotate u and project to the angular mode −1 by averaging e^(it)u(e^(it)z) over a full turn. The projection is contractive for the radial weight. The distributional chain rule gives ∂̄ of each rotated integrand equal to one, so the projected function is another solution. It has the form b(r)e^(−iθ), and ∂̄=e^(iθ)(∂r+i r⁻¹∂θ)/2 on the punctured plane yields (rb)′=2r. Thus b=r+C/r, with C=0 by local L² at zero. Its squared weighted norm has radial integral ∫₀^∞r³(1+r²)⁻³ᐟ²dr=∞. This contradiction refutes the unqualified clause. The valid Gaussian part follows by conjugation and [the oscillator commutator](#bott-reduction-the-exterior-oscillator-square-and-annihilation-relations). The precise complex data condition and proof are in [the corrected statement](#bott-reduction-the-gaussian-weighted-de-rham-form-of-the-bott-energy-identity-refined).

Multiplication U by exp(|x|²/2) is unitary from ordinary L² forms to the Gaussian space with density exp(−|x|²). It sends the conjugated differential dₓ to d and δₓ to the Gaussian-weighted adjoint of d. The Hessian of |x|² contributes 2q on forms of degree q. On ℂⁿ let φ∈C² be strictly plurisubharmonic, λ(z)>0 the least eigenvalue of (φ_zⱼ z̄ₖ), and f a ∂̄-closed (0,1)-form in L²(e⁻φ). If ∫|f|²e⁻φ/λ is finite, there exists u with ∂̄u=f and ∫|u|²e⁻φ≤∫|f|²e⁻φ/λ.

### OA.1.03 original 998 · A product-symbol obstruction is valid, but the claimed necessity for individual symbols fails

Original ID `bott-reduction-product-metric-bounds-alone-do-not-survive-bott-truncation`.

At a frequency with δ|ξ|>2, along a base ray with s=δ|x| the truncated symbol is κ(φ(s)/δ). Let r₀ be the first zero of φ and sδ its first crossing of 2δ, for 0<δ<1/2. Then sδ→r₀ by monotonicity and positivity before r₀. The endpoint values are one and zero. By the mean value theorem some radial derivative with respect to |x| has magnitude at least δ/(r₀−sδ). At this point ⟨x⟩≥1/δ, so the first weighted seminorm diverges. The original a has bounded product seminorms since its positive frequency derivatives are supported in a bounded annulus. In one dimension choose φ=1 up to r=1, zero from r=2, and on 1<r<2 use F/(F+H), F=exp(−1/(2−r)), H=exp(−1/(r−1)); extend radially. It is smooth, nonincreasing, admissible, and for all j≥0 and 0<t<1 one has |φ⁽ʲ⁾|≤Cⱼ,ₜ φ¹⁻ᵗ. This follows at the outer endpoint because all derivatives of F are F times polynomials in (2−r)⁻¹ and the denominator stays positive. Elsewhere φ is locally bounded below wherever needed. Put b=⟨x⟩⁻¹ᐟ²κ(|ξ|). At a fixed ξ with κ′(|ξ|)≠0, its first frequency derivative decays only as ⟨x⟩⁻¹ᐟ². Nevertheless every bδ product seminorm is bounded. For Ψ=ψ(δξ)ξ one has |Ψ|≤C/δ and ⟨ξ⟩ᵏ|Ψ⁽ᵏ⁾|≤Cₖ(1+|Ψ|), by scaling on δ|ξ|≤2 and constancy on each exterior ray. Where δ|x|≤1 the x cutoff is constant, and positive derivatives of κ force |Ψ|≤2. For δ|x|≥2 the result is zero. In the intervening region weight each x derivative by ⟨x⟩ and each ξ derivative by ⟨ξ⟩. Each differentiated argument φ(δx)Ψ costs at most C φ¹⁻ᵗ(1+|Ψ|) there. In a nonconstant κ chain-rule term 1≤|φΨ|≤2, so this costs at most C(1+|Ψ|)ᵗ≤Cδ⁻ᵗ. Up to any total order L≥1 there are at most L factors. The prefactor and its own weighted derivatives cost only C⟨x⟩⁻¹ᐟ²≤Cδ¹ᐟ². Fix 0<t<1/(2L) to absorb every loss. Terms with undifferentiated κ are bounded directly, and δ=0 is the original product symbol. The surviving implication and its limits are recorded in [the corrected result](#bott-reduction-product-metric-bounds-alone-do-not-survive-bott-truncation-refined).

Take smooth radial nonincreasing cutoffs φ,ψ equal to one for r≤1, with φ=0 and ψ=1/r for r≥2. For 0≤δ≤1 set Θδ(x,ξ)=φ(δx)ψ(δξ)ξ, aδ(x,ξ)=a(x,Θδ). Write R=√(1+|x|²+|ξ|²). The product class S(1,G) requires bounds Cαβ⟨x⟩⁻|β|⟨ξ⟩⁻|α| for ∂ₓ^β∂ξ^α. For any such cutoffs choose smooth κ equal to zero on (−∞,1] and one on [2,∞). Then a=κ(|ξ|) belongs to the product class while its family aδ is unbounded there. The mixed assumption of the preceding lemma suffices for uniformity. In dimension one, for the admissible flat cutoff specified below, the family for b=⟨x⟩⁻¹ᐟ²κ(|ξ|) is uniformly in S(1,G) although b fails that assumption.


## Repairs to supplied proofs, missing displays and standing hypotheses


## New originals proved or verified

- OA.1.03 555 · unbounded-fields-the-spectral-calculus-on-its-maximal-squared-integral-domains
- OA.1.03 556 · unbounded-fields-cayley-transform-and-inverse-recover-self-adjoint-domains
- OA.1.03 966 · elementary-schwartz-action-under-a-vertical-metric-bound
- OA.1.03 967 · ordered-left-product-and-its-finite-symbol-expansion
- OA.1.03 968 · subprincipal-coefficient-and-scalar-product-adjoint-and-commutator-rules
- OA.1.03 969 · reflected-quantization-and-left-composition-under-any-finite-upper-planck-bound
- OA.1.03 970 · temperateness-of-planck-weights-without-an-upper-bound
- OA.1.03 971 · unbounded-planck-quantization-with-larger-weights-and-automorphisms-of-their-union
- OA.1.03 972 · associative-unbounded-planck-weyl-algebra-with-explicit-level-bounds
- OA.1.03 973 · pointwise-estimates-for-individual-phase-and-weyl-coefficients-without-a-planck-bound
- OA.1.03 974 · unbounded-planck-left-composition-level-cost-five-and-the-finite-order-remainder
- OA.1.03 975 · a-temperate-metric-larger-than-its-dual-and-an-unbounded-l2-operator
- OA.1.03 976 · unbounded-and-discontinuous-conformal-factors-with-controlled-cross-parameter
- OA.1.03 977 · quadratic-shear-of-the-oscillator-and-its-ordered-differential-expression
- OA.1.03 978 · the-symmetric-first-order-operator-has-zero-subprincipal-coefficient
- OA.1.03 979 · bott-reduction-low-order-symbols-have-continuous-kernels-with-rapid-decay-off-the-diagonal
- OA.1.03 980 · bott-reduction-composition-and-support-preserving-asymptotic-sums-for-uniform-symbols
- OA.1.03 981 · bott-reduction-composition-in-a-reflection-invariant-symbol-metric-gains-one-planck-factor
- OA.1.03 982 · bott-reduction-extension-from-a-compact-chart-kernel-and-quantization-of-global-homogeneous-symbols
- OA.1.03 983 · bott-reduction-elliptic-sobolev-limits-with-all-order-control-have-smooth-stabilized-defects
- OA.1.03 984 · bott-reduction-partial-positive-order-operators-have-small-norm-and-symbol-regularizations
- OA.1.03 985 · bott-reduction-inverse-functions-subordinate-smooth-partitions-and-green-s-identity
- OA.1.03 986 · bott-reduction-a-distribution-with-all-first-derivatives-zero-is-constant-on-a-connected-domain
- OA.1.03 987 · bott-reduction-the-weighted-first-order-oscillator-domain
- OA.1.03 988 · bott-reduction-the-one-dimensional-annihilation-oscillator-is-surjective-with-a-gaussian-kernel
- OA.1.03 989 · bott-reduction-the-exterior-oscillator-square-and-annihilation-relations
- OA.1.03 990 · bott-reduction-oscillator-energy-separates-the-annihilation-terms-and-the-degree-operator
- OA.1.03 991 · bott-reduction-the-maximal-l2-domain-of-the-exterior-oscillator-equals-the-weighted-graph-domain
- OA.1.03 993 · bott-reduction-exact-coordinate-and-differentiation-rules-for-left-quantization
- OA.1.03 994 · bott-reduction-a-cutoff-inverse-for-the-bott-oscillator-with-two-exact-remainders
- OA.1.03 995 · bott-reduction-uniform-admissibility-and-the-exact-planck-function-for-the-scaled-oscillator-metric
- OA.1.03 996 · bott-reduction-rescaled-inverse-radius-quantizes-to-an-isomorphism-from-l2-onto-the-oscillator-domain
- OA.1.03 997 · bott-reduction-mixed-frequency-decay-gives-uniform-truncation-in-the-product-metric
- OA.1.03 999 · bott-reduction-the-product-bott-metric-is-admissible-and-gains-inverse-brackets-under-composition
- OA.1.03 1000 · bott-reduction-a-finite-collection-of-cutoff-chart-coordinates-embeds-a-compact-manifold-in-euclidean-space
- OA.1.03 1001 · bott-uniform-normal-tube-of-compact-embedding
- OA.1.03 1002 · leaf-space-smooth-compact-inverses-give-a-completed-normal-form-with-an-explicit-infinitesimal-bound
- OA.1.03 1003 · leaf-space-the-finite-rank-normal-derivative-is-closable-in-compact-operator-norm
- OA.1.03 1004 · leaf-space-one-invariant-strictly-positive-compact-has-all-normal-jets-and-a-small-derivative-column
- OA.1.03 1005 · leaf-space-the-positive-reciprocal-has-explicit-compact-smooth-resolvents-on-its-completed-range
- OA.1.03 1006 · leaf-space-the-reciprocal-normal-form-has-infinitesimal-order-bound-on-the-whole-graph-domain
- OA.1.03 1007 · leaf-space-frame-quotient-preserves-global-compactness-of-the-reciprocal-and-its-normal-form
- OA.1.03 1008 · leaf-space-rotating-unequal-blocks-separate-the-normal-form-from-one-sided-bounds-and-completed-action-domains
- OA.1.03 1011 · leaf-space-an-invariant-all-jet-compact-seed-dominates-each-chosen-displacement-rank-one
- OA.1.03 1012 · leaf-space-localized-bisection-conjugations-give-a-summably-differentiable-completely-positive-orbit-map
- OA.1.03 1013 · leaf-space-the-smooth-orbit-sum-has-uniform-two-sided-order-comparison-under-genuine-arrows
- OA.1.03 1091 · joint-graded-the-odd-off-diagonal-block-of-a-closed-densely-defined-operator-is-self-adjoint
- OA.1.03 1097 · fol-spectral-a-diagonal-reciprocal-with-zero-eigenspace-and-nonclosed-range
- OA.1.03 1098 · fol-spectral-the-spectral-construction-extends-to-the-zero-hilbert-space
- OA.1.03 1099 · fol-spectral-a-positive-contraction-with-nontrivial-kernel-has-a-spectral-atom-at-zero-and-the-ful
- OA.1.03 1100 · fol-spectral-the-reciprocal-zero-on-the-kernel-is-a-closed-generalized-inverse-on-the-exact-range
- OA.1.03 1101 · fol-spectral-real-spectral-measures-and-precise-multiplier-domains-by-conjugation-descent
- OA.1.03 1102 · fol-spectral-existence-and-uniqueness-of-the-positive-self-adjoint-square-root-with-its-full-momen
- OA.1.03 1103 · fol-spectral-the-closed-operator-graph-form-makes-i-plus-s-star-s-onto-and-s-star-s-positive-self
- OA.1.03 1104 · fol-spectral-closed-densely-defined-operators-admit-polar-decomposition-with-the-absolute-value-on
- OA.1.03 1105 · fol-spectral-positive-spectral-bands-exhaust-the-kernel-complement-and-have-bounded-inverses
- OA.1.03 1106 · spectral-domain-simultaneous-bounded-spectral-cutoffs-converge-in-every-given-multiplier-graph-norm
- OA.1.03 1107 · spectral-domain-ordered-products-and-sums-of-spectral-multipliers-have-exact-initial-domains-and-maxi
- OA.1.03 1109 · spectral-domain-unitary-and-antiunitary-transport-preserve-spectral-domains-with-conjugate-coefficien
- OA.1.03 1110 · spectral-domain-spectral-support-restriction-and-the-reciprocal-multiplier-recover-the-actual-unbound
- OA.1.03 1111 · spectral-domain-positive-square-roots-shifted-resolvent-root-ranges-and-inverse-domains-without-a-spe
- OA.1.03 1112 · spectral-domain-spectrally-null-changes-preserve-every-unbounded-multiplier-and-its-maximal-domain
- OA.1.03 1113 · spectral-domain-cancellation-in-a-spectral-sum-can-strictly-enlarge-its-domain-after-closure
- OA.1.03 1114 · triple-spectrum-1-selfadjoint-spectral-measures-retain-the-full-multiplier-domains
- OA.1.05 459 · effros-isom-dimension-strata-unitary-reduction
- OA.1.05 460 · effros-isom-measurable-bounded-operator-field-definition
- OA.1.05 461 · effros-isom-measurable-operator-field-testing-algebra
- OA.1.05 462 · effros-isom-fixed-hilbert-space-realization
- OA.1.05 464 · polish-baire-space-continuous-parametrization
- OA.1.05 466 · polish-uncountable-polish-cantor-copy
- OA.1.05 467 · polish-zero-dimensional-polish-refinement
- OA.1.05 468 · polish-lusin-space-definition
- OA.1.05 469 · polish-lusin-space-closure-operations
- OA.1.05 470 · polish-closed-baire-tree-model
- OA.1.05 472 · closure-of-a-normal-subgroup
- OA.1.05 474 · polish-space-of-measurable-group-paths
- OA.1.05 475 · polish-path-group-and-constant-embedding
- OA.1.05 476 · joint-continuity-of-measurable-path-translation
- OA.1.05 477 · borel-map-into-measurable-path-space
- OA.1.05 478 · polish-bounded-scalar-path-model
- OA.1.05 479 · continuous-translation-on-bounded-scalar-paths
- OA.1.05 480 · polish-subspaces-gdelta-hilbert-cube
- OA.1.05 481 · polish-refinement-making-open-set-clopen
- OA.1.05 482 · countable-joins-of-polish-borel-refinements
- OA.1.05 483 · borel-clopen-polish-refinement-standard-subsets
- OA.1.05 648 · uncountable-counting-integrable-support
- OA.1.05 649 · ha-l1-positive-simple-density
- OA.1.05 650 · ha-bounded-finite-integral-compatibility
- OA.1.05 651 · ha-complex-integral-norm-navigation
- OA.1.05 652 · ha-absolute-l1-series
- OA.1.05 654 · sigma-finite-measure-uniqueness-common-pi-exhaustion
- OA.1.05 655 · sections-of-product-measurable-sets
- OA.1.05 656 · section-measure-measurability-sigma-finite-factor
- OA.1.05 657 · sigma-finite-product-measure-construction
- OA.1.05 658 · abstract-sigma-finite-tonelli-fubini
- OA.1.05 659 · integrable-product-tensor-majorant
- OA.1.07 586 · tic-polish-eigencharacter-parameters
- OA.1.07 587 · borel-character-of-closed-real-subgroup-extends-to-exponential
- OA.1.07 588 · oa-flow-l127-the-annihilator-of-a-closed-subgroup-with-compact-dual-quotient-is-closed-and-disc
- OA.1.07 589 · plane-weyl-coefficients-satisfy-the-exact-two-vector-orthogonality-integral
- OA.1.07 590 · euclidean-fourier-algebras-and-the-small-and-large-vanishing-ideals-used-in-weyl-synthesis
- OA.1.07 644 · kt-kk-03-fej-r-approximation-and-fubini-give-uniform-trigonometric-density-and-complete-ten
- OA.1.07 645 · kt-kk-03-the-periodic-h-norm-is-the-fourier-norm-weighted-by-1-and-spectral-truncations-con
- OA.1.07 646 · kt-kk-12-euclidean-circle-fourier
- OA.1.07 647 · characters-of-the-real-line-and-the-circle-with-normalized-circle-haar-measure
- OA.1.07 648 · kt-cp-05-positive-sign-fourier-transform-identifies-the-full-algebras-of-and-with-c-and-c
- OA.1.07 649 · ktcp-0945-fourier-inversion-on-complex-banach-valued-schwartz-functions-and-n40
- OA.1.07 650 · ktcp-0945-the-original-monomial-schwartz-space-has-every-polynomial-derivat-n41
- OA.1.07 652 · ktcp-0945-the-original-lattice-construction-gives-its-exact-smooth-partitio-n45
- OA.1.07 654 · ktcp-0945-a-real-banach-space-has-an-isometric-complexification-with-conjug-n61
- OA.1.07 655 · ktcp-0945-fourier-transforms-identify-real-banach-valued-schwartz-functions-n62
- OA.1.07 656 · ktcp-0945-complexifying-a-bounded-real-operator-preserves-its-norm-and-comm-n63
- OA.1.07 657 · ktcp-0945-the-hilbert-complexification-norm-is-equivalent-to-the-angle-supr-n64
- OA.1.07 658 · ktcp-0945-real-hilbert-valued-plancherel-maps-onto-the-closed-conjugate-ref-n65
- OA.1.07 659 · ktcp-0949-arbitrary-decreasing-to-minus-infinity-orders-admit-support-prese-1
- OA.1.07 660 · ktcp-0949-global-left-quantization-has-ordered-adjoint-and-composition-form-2
- OA.1.07 661 · ktcp-0949-every-global-order-zero-symbol-with0-delta-rho-1-and-delta-1-defi-4
- OA.1.07 662 · ktcp-0949-global-symbol-classes-are-frechet-have-exact-derivative-budgets-a-n1
- OA.1.07 663 · ktcp-0949-left-quantization-exact-commutators-tempered-kernel-correspondenc-n2
- OA.1.07 664 · ktcp-0949-the-original-global-symbol-metric-and-observation-point-product-m-n3
- OA.1.07 665 · ktcp-0949-a-finite-number4n-of-bounded-amplitude-derivatives-with-n-n-2-giv-n4
- OA.1.07 666 · ktcp-0949-global-pseudodifferential-operators-act-on-all-real-sobolev-order-n5
- OA.1.07 667 · ktcp-0949-uniform-square-matrix-ellipticity-is-equivalent-to-a-two-sided-sy-n6
- OA.1.07 668 · ktcp-0949-the-full-original-matrix-inverse-every-cutoff-derivative-both-par-n7
- OA.1.07 669 · ktcp-0949-classical-order-zero-frequency-rescaling-is-bounded-in-order-zero-n17
- OA.1.07 670 · ktcp-0949-rapid-zeroth-order-asymptotic-remainders-and-polynomial-derivativ-n18
- OA.1.07 671 · ktcp-0949-uniform-angular-and-base-bounds-give-global-polyhomogeneous-symbo-n19
- OA.1.07 672 · ktcp-0949-a-slowly-oscillating-negative-order-symbol-disproves-the-earlier-n20
- OA.1.07 673 · ktcp-0949-exact-adjoint-composition-and-finitely-many-order-doublings-give-n21
- OA.1.07 674 · ktcp-0949-a-scalar-positive-square-root-complement-reduces-classical-order-n22
- OA.1.07 675 · ktcp-0949-jointly-measurable-amplitudes-with-uniformly-integrable-n-1-base-n23
- OA.1.07 676 · ktcp-0949-every-positive-exponent-annular-besov-input-embeds-into-each-stri-n24
- OA.1.07 677 · ktcp-0949-for-n-1-an-explicit-annular-power-sequence-belongs-to-h0-but-not-n25
- OA.1.07 781 · prerequisite-bridges-fourier-inversion-is-a-continuous-schwartz-automorphism-with-the-indicated-derivat
- OA.1.07 782 · prerequisite-bridges-schwartz-plancherel-and-parseval-with-fourier-norm-factor-2
- OA.1.07 783 · prerequisite-bridges-the-inverse-transform-of-a-gaussian-is-the-mass-one-heat-kernel-with-its-exact-con
- OA.1.07 784 · prerequisite-bridges-commutation-with-reflection-converts-the-left-fourier-inverse-to-the-right-inverse
- OA.1.07 785 · prerequisite-bridges-integer-fourier-sobolev-weights-have-an-exact-multinomial-derivative-expansion-and
- OA.1.07 786 · prerequisite-bridges-schwartz-fourier-inversion-extends-uniquely-in-both-directions-on-the-complete-l-s
- OA.1.07 787 · prerequisite-bridges-a-single-compactly-supported-smooth-sequence-approximates-a-function-in-two-finite
- OA.1.07 788 · prerequisite-bridges-the-l-fourier-maps-agree-almost-everywhere-with-the-ordinary-integrals-on-l-l
- OA.1.07 789 · prerequisite-bridges-a-bounded-measurable-scalar-fourier-multiplier-has-adjoint-given-by-the-conjugate
- OA.1.07 790 · prerequisite-bridges-partial-fourier-transform-on-a-product-has-explicit-monomial-schwartz-seminorm-est
- OA.1.07 791 · prerequisite-bridges-the-partial-schwartz-transform-is-invertible-squares-to-scaled-reflection-and-comm
- OA.1.07 792 · prerequisite-bridges-the-partial-transform-is-an-automorphism-of-both-strong-and-weak-tempered-duals-wi
- OA.1.07 793 · prerequisite-bridges-partial-fourier-transform-on-total-l-agrees-with-its-distributional-extension-and
- OA.1.07 818 · hermite-functions-tempered-distributions-and-the-schwartz-kernel-theorem-hermite-coefficients-identify-4
- OA.1.07 819 · hermite-functions-tempered-distributions-and-the-schwartz-kernel-theorem-polynomial-growth-hermite-seq-5
- OA.1.07 820 · hermite-functions-tempered-distributions-and-the-schwartz-kernel-theorem-fourier-transformation-acts-d-6
- OA.1.07 821 · hermite-functions-tempered-distributions-and-the-schwartz-kernel-theorem-a-weakly-continuous-map-from-7
- OA.1.07 826 · hermite-functions-tempered-distributions-and-the-schwartz-kernel-theorem-separate-continuity-of-the-ke-n5
- OA.1.07 827 · pseudodifferential-calculus-for-actions-of-rn-integrable-rational-frequency-kernels-span-a-dense-space-of
- OA.1.07 828 · triple-spectrum-3-schwartz-fourier-inversion-plancherel-and-extension-to-distributions
- OA.1.07 829 · triple-spectrum-4-finite-order-on-compact-supports-and-distributions-supported-at-a-point

## Exact merges

- OA.1.03 1009 · leaf-space-exact-scope-of-smooth-reciprocal-compactness-and-normal-form-control → leaf-space-smooth-compact-inverses-give-a-completed-normal-form-with-an-explicit-infinitesimal-bound
- OA.1.03 1108 · spectral-domain-borel-functional-composition-transports-the-spectral-measure-and-uses-only-the-compos → spectral-borel-change-of-variable
- OA.1.05 463 · effros-isom-fixed-space-realization-scope → effros-isom-fixed-hilbert-space-realization
- OA.1.05 465 · polish-nonempty-tree-conditions → polish-baire-space-continuous-parametrization
- OA.1.05 471 · polish-closed-tree-not-product-example → polish-closed-baire-tree-model
- OA.1.05 473 · effros-fixed-classes-unitary-polish-group → strict-stable-unitary-polish
- OA.1.05 653 · ha-l1-absolute-series-completeness-navigation → ha-absolute-l1-series

## Non-result passages

- OA.1.07 651 · ktcp-0945-input-for-a-lattice-partition-used-in-fourier-series-reconstructi-n44 — The original consists of a section heading and three sentences announcing the forthcoming compact smooth lattice partition and identifying which chapter will use it. It provides no construction, hypotheses-to-conclusion inference, or mathematical assertion beyond that announcement.
- OA.1.07 653 · ktcp-0945-finite-calculus-and-lattice-partition-dependencies-of-the-positiv-n46 — This source passage inventories previously named prerequisites of a later positivity proof. Its labels refer to scalar calculus, cutoffs, measure convergence, orthogonalization and the preceding lattice partition. It introduces no mathematical assertion about an object beyond identifying these proof dependencies.

## New corrected statements linked to refutations

- supplement  · bott-reduction-product-metric-bounds-alone-do-not-survive-bott-truncation-refined
- supplement  · bott-reduction-the-gaussian-weighted-de-rham-form-of-the-bott-energy-identity-refined

## Previously decided IDs rechecked or amended

- OA.1.02 278 · strict-stable-unitary-polish
- OA.1.03 20 · spectral-borel-change-of-variable
- OA.1.03 253 · rd-closed-linear-polar-13
- OA.1.03 254 · rd-closed-linear-polar-14
- OA.1.03 543 · a-closed-densely-defined-operator-has-a-self-adjoint-square-t-star-t-and-a-polar-decomposition-on-the-exact
- OA.1.03 963 · affine-symplectic-pullback-transports-metric-classes-and-the-planck-function
- OA.1.03 965 · all-base-point-quantizations-on-reflected-symbol-classes
- OA.1.05 497 · cf-power-holder-two-sided-order-estimate → cf-power-holder-estimate
- OA.1.05 499 · cf-power-holder-estimate
- OA.1.07 815 · hermite-functions-tempered-distributions-and-the-schwartz-kernel-theorem-the-normalized-tensor-hermite-1
- OA.1.07 816 · hermite-functions-tempered-distributions-and-the-schwartz-kernel-theorem-the-fourier-transform-of-a-he-2
- OA.1.07 823 · hermite-functions-tempered-distributions-and-the-schwartz-kernel-theorem-normalized-hermite-functions-n2

Newly refuted original statements: bott-reduction-the-gaussian-weighted-de-rham-form-of-the-bott-energy-identity, bott-reduction-product-metric-bounds-alone-do-not-survive-bott-truncation. No additional source is needed for an open gap in the accepted rows at this checkpoint. The purchased texts and all requested source files have been received.

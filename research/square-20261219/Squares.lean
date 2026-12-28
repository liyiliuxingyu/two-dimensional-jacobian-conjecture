import Mathlib.Tactic.LinearCombination
import Mathlib.LinearAlgebra.Lagrange
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Squares

section Operator
variable {K : Type*} [CommRing K]

-- W = q a' b - p a b'. The second expression on the right is W'.
theorem linearized (a ap app b bp bpp p q j s sp t tp : K) :
    q*b*(app*s+ap*sp+p*ap*t+p*a*tp) -
    (p-j)*bp*(ap*s+p*a*t) + (q-j)*ap*(bp*s+q*b*t) -
    p*a*(bpp*s+bp*sp+q*bp*t+q*b*tp) =
    (q*app*b+(q-p)*ap*bp-p*a*bpp)*s+
      (q*ap*b-p*a*bp)*(sp+(p+q-j)*t) := by ring

theorem changeOfFrame (a ap b bp p q s t : K) :
    (q*b*(ap*s+p*a*t)-p*a*(bp*s+q*b*t),
      ap*(bp*s+q*b*t)-bp*(ap*s+p*a*t)) =
    ((q*ap*b-p*a*bp)*s,(q*ap*b-p*a*bp)*t) := by
  apply Prod.ext <;> simp only <;> ring

theorem numeratorRelation (a ap b bp p q h hp d : K) :
    q*b*(p*a*hp-d*ap*h)-p*a*(q*b*hp-d*bp*h) =
      -d*h*(q*ap*b-p*a*bp) := by ring

theorem quadraticEval (a b c x s t : K) (hx : a+b*x+c*x^2=0) (hs : s+t*x=0) :
    a*t^2-b*s*t+c*s^2=0 := by
  calc
    _ = t^2*(a+b*x+c*x^2)+(s+t*x)*(c*(s-t*x)-b*t) := by ring
    _ = 0 := by rw [hx,hs]; ring

theorem rowCost (i j k l m n : ℤ) (h : i+2*j+3*k+4*l=n) :
    i+j+k+l-m = (n-m)-(j+2*k+3*l) := by omega

theorem lostCoefficientI (r j : ℤ) (hj : r+2 ≤ j) :
    6 ≤ 10*(4*r+1)-4*(11*r+3-j) := by omega

theorem lostCoefficientII (r j : ℤ) (hj : r+2 ≤ j) :
    7 ≤ 10*(3*r+1)-3*(11*r+3-j) := by omega

theorem quotientWindow (r h : ℤ) (hr : 1 ≤ r) (hh : 0 ≤ h) :
    1-2*(4*r+1) ≤ 4*(7*r+2+h)-9*(4*r+1) ∧ 0 < 4*r+1 := by omega

theorem weightedMaxI (r : ℤ) (hr : 1 ≤ r) :
    (7*r+2)+(4*r+1) = 11*r+3 ∧
      (4*r+1)*7-(7*r+2)*4 = -1 ∧
      7*r+2 < 2*(4*r+1) := by omega

theorem weightedMaxII (r : ℤ) (hr : 2 ≤ r) :
    (8*r+2)+(3*r+1) = 11*r+3 ∧
      (3*r+1)*8-(8*r+2)*3 = 2 ∧
      2*(3*r+1) < 8*r+2 ∧ 8*r+2 < 3*(3*r+1) := by omega

end Operator

section MatrixProof
open Matrix
variable {F : Type*} [Field F] {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem homogeneousObstruction {A : Matrix ι ι F} {v : ι → F}
    (ha : A.mulVec v = 0) (i : ι) (hi : v i ≠ 0) : A.det=0 := by
  by_contra hn
  have h : v = 0 := by
    have e := congrArg (fun w => A⁻¹.mulVec w) ha
    simp only [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ (isUnit_iff_ne_zero.mpr hn),
      Matrix.one_mulVec, Matrix.mulVec_zero] at e
    exact e
  exact hi (congrFun h i)

end MatrixProof

section Local
variable {K : Type*} [Field K] [CharZero K]

theorem rankLoss {a b : K} (h0 : a*b=0) (h1 : a+2*b=0) : a=0 ∧ b=0 := by
  rcases mul_eq_zero.mp h0 with h | h
  · rw [h,zero_add] at h1
    exact ⟨h,(mul_eq_zero.mp h1).resolve_left two_ne_zero⟩
  · rw [h,mul_zero,add_zero] at h1
    exact ⟨h1,h⟩

omit [CharZero K] in
theorem diagonalMissing (i j : ℕ) (h : i=j) (x y : K)
    (he : ((i:K)-j)*x=y) : y=0 := by
  rw [← he,h,sub_self,zero_mul]

theorem denominatorObstruction (m n k : ℕ) (h : n=(m+1)*k) :
    m*k ≤ n ∧ m*n=(m+1)*(m*k) := by
  rw [h]
  constructor
  · exact Nat.mul_le_mul_right k (by omega)
  · ring

theorem squareContact (m : ℕ) (hm : 0<m) (h : ¬ (m+1) ∣ 2) : 2 ≤ m := by
  by_contra h1
  have : m=1 := by omega
  subst m
  exact h (dvd_refl _)

omit [CharZero K] in
theorem simpleContact (d s a c v p dp : K) (n : ℕ)
    (h : d*p-s*v*dp=c*(v-a)^n) (hc : c≠0) (ha : v≠a) (hp : p=0) : dp≠0 := by
  intro hz
  rw [hz,hp,mul_zero,mul_zero,sub_zero] at h
  exact (mul_ne_zero hc (pow_ne_zero n (sub_ne_zero.mpr ha))) h.symm

theorem firstLocalWeight (m : ℕ) :
    2*m+1 = m*2+1 ∧ 2*(m+1) = 2*m+2 := by omega

end Local

section Branches
variable {K : Type*} [Field K]

theorem caseOneLeading (m a v : K) (hm : m+1 ≠ 0) (hn : 2*m+1 ≠ 0) :
    (2*m+1)*(v^2-2*a*v/(m+1)+a^2/(2*m+1)) -
      m*v*(2*v-2*a/(m+1)) = (v-a)^2 := by
  field_simp
  ring

theorem caseTwoLeading (m a v : K) (hm : m ≠ 0) (hn : m-1 ≠ 0) :
    2*m*(v^2+4*a*v/(m-1)-a^2/m) -
      (m+1)*v*(2*v+4*a/(m-1)) = -2*(v-a)^2 := by
  field_simp
  ring

theorem caseOneValue (m a : K) (hm : m+1 ≠ 0) (hn : 2*m+1 ≠ 0) :
    a^2-2*a*a/(m+1)+a^2/(2*m+1) = 2*m^2*a^2/((m+1)*(2*m+1)) := by
  field_simp
  ring

theorem caseTwoValue (m a : K) (hm : m ≠ 0) (hn : m-1 ≠ 0) :
    a^2+4*a*a/(m-1)-a^2/m = (m+1)^2*a^2/(m*(m-1)) := by
  field_simp
  ring

theorem contactBounds (r m : ℤ) (hi : 2*m+1 ≤ 4*(7*r+2)) :
    m ≤ 14*r+3 := by omega

theorem contactBoundsII (r m : ℤ) (hi : 2*(m+1) ≤ 3*(8*r+2)+2) :
    m ≤ 12*r+3 := by omega

end Branches

theorem congruenceRegions (r h : ℤ) :
    let x := 4*h-8*r-1
    x ≤ -5 ∨ x = -1 ∨ 3 ≤ x := by dsimp; omega

theorem lowerWindow (r h : ℤ) (hr : 1 ≤ r) (hh : 0 ≤ h)
    (hs : 4*h-8*r-1 ≤ -5) :
    1-2*(4*r+1) ≤ 4*h-8*r-1 ∧ h < 2*r ∧ 5 ≤ 4*r+1 := by omega

theorem rationalInterval {q x : ℚ} (h : 1-2*q < x) (hx : x ≤ -5) :
    ∃ u : ℚ, 0 ≤ u ∧ (1+u)*x = -5+(1-2*q)*u := by
  have hd : 0 < x-(1-2*q) := by linarith
  refine ⟨(-5-x)/(x-(1-2*q)), div_nonneg (by linarith) hd.le, ?_⟩
  field_simp
  ring

theorem positiveQuadratic (q : ℤ) (hq : 5 ≤ q) :
    0 < 1894*(7*q+1)^2-11933*(7*q+1)*(4*q)+16878*(4*q)^2 := by
  nlinarith [sq_nonneg (q-5)]


section Pivot

theorem quadraticDiscNeg (n i : ℤ) (hn : 2 ≤ n) (hi : 0 ≤ i) (he : i ≤ 2*n) :
    (15*((2*i-3)+(4*n-3)))^2 -
      180*((2*i-3)*(4*n+2*i-5)+(8*n-5)*((2*i-3)+(4*n-3))) < 0 := by
  have hx : 0 < n*(12*n-20) := mul_pos (by omega) (by omega)
  have hy : 0 ≤ i*(4*n-i) := mul_nonneg hi (by omega)
  nlinarith

theorem remainderSlope (n i : ℤ) (hn : 2 ≤ n) (hi : 0 ≤ i) :
    4*i^2+(14*n-1)*i+4*n*(3*n-10) ≠ 0 := by
  by_cases h2 : n=2
  · subst n
    by_cases h0 : i=0
    · subst i; norm_num
    by_cases h1 : i=1
    · subst i; norm_num
    have : 2 ≤ i := by omega
    nlinarith [sq_nonneg (i-2)]
  by_cases h3 : n=3
  · subst n
    by_cases h0 : i=0
    · subst i; norm_num
    have : 1 ≤ i := by omega
    nlinarith [sq_nonneg i]
  have : 0 < n*(3*n-10) := mul_pos (by omega) (by omega)
  nlinarith [mul_nonneg (show 0 ≤ 14*n-1 by omega) hi, sq_nonneg i]

variable {K : Type*} [Field K] [CharZero K]

theorem noLinearCommon (a b t c : ℤ) (z : K) (hd : a^2-180*b < 0) (ht : t≠0)
    (hq : (b:K)+(a:K)*z+45*z^2=0) (hl : (c:K)+(t:K)*z=0) : False := by
  have he : b*t^2-a*c*t+45*c^2 = 0 := by
    exact_mod_cast quadraticEval (b:K) (a:K) 45 z (c:K) (t:K) hq hl
  have heq : (a^2-180*b)*t^2=(a*t-90*c)^2 := by
    calc
      _ = (a*t-90*c)^2-180*(b*t^2-a*c*t+45*c^2) := by ring
      _ = _ := by rw [he]; ring
  have hneg := mul_neg_of_neg_of_pos hd (sq_pos_of_ne_zero ht)
  exact (not_lt_of_ge (sq_nonneg (a*t-90*c))) (heq ▸ hneg)

omit [CharZero K] in
theorem pivotDivision (n i z : K) :
    let d := 4*n-3
    let e := 2*i-3
    let f := 4*n+2*i-5
    let b := e*f+(8*n-5)*(e+d)
    9*(15*z^3-45*z^2-15*d*z-(8*n-5)*d) -
       (3*z-9-e-d)*(b+15*(e+d)*z+45*z^2) =
    ((9+e+d)*b-9*(8*n-5)*d)+12*(4*i^2+(14*n-1)*i+4*n*(3*n-10))*z := by
  dsimp
  ring

theorem pivotNonzero (n i : ℤ) (z : K) (hn : 2 ≤ n) (hi : 0 ≤ i)
    (hle : i ≤ 2*n)
    (hp : 15*z^3-45*z^2-15*(4*(n:K)-3)*z-(8*(n:K)-5)*(4*(n:K)-3)=0) :
    let d := 4*(n:K)-3
    let e := 2*(i:K)-3
    let f := 4*(n:K)+2*(i:K)-5
    e*f+(8*(n:K)-5)*(e+d)+15*(e+d)*z+45*z^2 ≠ 0 := by
  dsimp
  intro hq
  have hx := pivotDivision (n:K) (i:K) z
  dsimp at hx
  rw [hp,hq,mul_zero,mul_zero,sub_zero] at hx
  let d := 4*n-3
  let e := 2*i-3
  let f := 4*n+2*i-5
  let b := e*f+(8*n-5)*(e+d)
  apply noLinearCommon (15*(e+d)) b (12*(4*i^2+(14*n-1)*i+4*n*(3*n-10)))
    ((9+e+d)*b-9*(8*n-5)*d) z
  · exact quadraticDiscNeg n i hn hi hle
  · exact mul_ne_zero (by norm_num) (remainderSlope n i hn hi)
  · dsimp [b,e,d,f]
    push_cast
    exact hq
  · dsimp [b,e,d,f]
    push_cast
    exact hx.symm

end Pivot


section More
variable {K : Type*} [Field K]

theorem linearizedInverse (a t tp y yp b c z s k r : K)
    (h : a*y-t*y*b = -k*r) (hy : y ≠ 0)
    (h1 : 2*a*z+(tp*y+t*yp)*y-2*c*b-t*y*yp=s*r) :
    tp*y^2=s*r+2*(c-t*z)*b+2*k*z*r/y := by
  field_simp
  linear_combination y*h1 - 2*z*h

theorem cubicReduction (n i g : K) :
    let d := 4*n-3
    let e := 2*i-3
    let f := 4*n+2*i-5
    let P := 15*g^3-45*g^2-15*d*g-(8*n-5)*d
    let R := e*f+(8*n-5)*(e+d)+15*(e+d)*g+45*g^2
    d*e*f+3*g^2*((5*g-15)*e+5*g*d)=d*R+(e+d)*P := by
  dsimp
  ring

theorem sigmaPivot (d g : K) :
    15*(g*(12*g-24)-4*d)=4*(45*g^2-90*g-15*d) := by ring

theorem shiftedProduct (w a b t p z : K) :
    (z-4*a*w*t)*(z-4*b*w*t)+p =
    z^2-4*(a+b)*w*t*z+16*a*b*w^2*t^2+p := by ring

theorem shiftCoefficient (u e k h w f : K) :
    let d := 3*e^2-4*k*e
    (4*u*w+d)*(4*h*w+d)+(2*k-3*e)*(2*f-4*(u+h)*w*e) =
    d^2+16*(u*h)*w^2+24*(u+h)*w*(e^2-k*e)+2*(2*k-3*e)*f := by
  dsimp
  ring

theorem linearGerm (S M l m : ℚ) :
    (S+l)*(S*m-1)-l*(S*M-1) = S*((S+l)*m-1-l*M) := by ring

theorem crossCriterion (a b l s x y : ℚ) (ha : 0 < a) (hl : 0 < l)
    (hy : 0 ≤ y) (h1 : a*x ≤ b*y) (h2 : l*b ≤ (s+l)*a) :
    l*x ≤ (s+l)*y := by
  apply le_of_mul_le_mul_left _ ha
  calc
    _ = l*(a*x) := by ring
    _ ≤ l*(b*y) := mul_le_mul_of_nonneg_left h1 hl.le
    _ = l*b*y := by ring
    _ ≤ (s+l)*a*y := mul_le_mul_of_nonneg_right h2 hy
    _ = _ := by ring

theorem lowBound (B A b C s r : ℤ) (h1 : B=C+r) (h2 : A=s)
    (h3 : r ≥ s+b) (h4 : C ≥ b) (h5 : A ≥ b) :
    A ≤ B-2*b ∧ 3*b ≤ B := by omega

theorem splitThree (l : ℕ) (ha : 2 ≤ l) (hb : l-1 ≤ 3) (hc : ¬3 ∣ l) :
    l=2 ∨ l=4 := by omega

theorem contactSeparation (k : ℤ) (h1 : 2 < k) (h2 : k < 5) :
    k=3 ∨ k=4 := by omega

theorem ramificationLower (e n : ℤ) (h : 3*n ≤ 2*e) (hn : 1 ≤ n) :
    n ≤ e-1 := by omega

theorem genusExcludes (n q p G : ℤ) (hq : 2 ≤ q) (hn : n=3 ∨ n=5)
    (h1 : n*q=2*p+1) (h2 : 7*q+1 ≤ G) (h3 : G ≤ 2*p+2) : False := by
  rcases hn with e | e <;> subst n <;> omega

theorem degreeFive (n : ℤ) :
    5*(2*n-1)-2*(5*n-3)=1 ∧ 2*(2*n-1)-(5*n-3)=1-n := by omega

theorem degreeLow (r k j : ℤ) (hr : 0 < r) (hk : 0 ≤ k)
    (hj : r*(2*j-k)+j ≤ 5*r+2) : 2*j-k < 5 := by
  by_contra he
  have ha : 3 ≤ j := by omega
  have h : 5*r ≤ (2*j-k)*r := mul_le_mul_of_nonneg_right (by omega) (by omega)
  nlinarith

end More


section Terminal
variable {K : Type*} [CommRing K]

-- Capacity argument at each nontrivial split, over any finite set of children.
theorem totalCapacity {ι : Type*} (I : Finset ι) (m c : ι → ℕ)
    (B d : ℕ) (hs : ∑ i ∈ I, m i = B)
    (h : ∀ i ∈ I, d*m i ≤ B*c i)
    (hn : ∃ i ∈ I, d*m i < B*c i) : d+1 ≤ ∑ i ∈ I, c i := by
  have ht : d*B < B*(∑ i ∈ I, c i) := by
    calc
      d*B = ∑ i ∈ I, d*m i := by rw [← Finset.mul_sum, hs]
      _ < ∑ i ∈ I, B*c i := Finset.sum_lt_sum h hn
      _ = _ := by rw [Finset.mul_sum]
  by_contra! hbad
  have hu : ∑ i ∈ I, c i ≤ d := by omega
  have hv := Nat.mul_le_mul_left B hu
  rw [Nat.mul_comm B d] at hv
  exact (not_le_of_gt ht) hv

theorem oneCapacity (B d m : ℕ) (hd : d < B) (hm : 0 < m) :
    1+d*m/B ≤ m ∧ d*m < B*(1+d*m/B) := by
  have hb : 0 < B := Nat.zero_lt_of_lt hd
  have hu : d*m/B < m := by
    rw [Nat.div_lt_iff_lt_mul hb, Nat.mul_comm m B]
    exact Nat.mul_lt_mul_of_pos_right hd hm
  have hv : d*m/B < 1+d*m/B := by omega
  rw [Nat.div_lt_iff_lt_mul hb, Nat.mul_comm _ B] at hv
  exact ⟨by omega, hv⟩

theorem contactIncrement (B a d m e s : ℚ) (hB : 0 < B) (hm : 0 < m)
    (ha : a ≤ B*s) (he : B*e ≤ d*m) :
    d*a/B ≤ (d-e)*s+e*((a-(B-m)*s)/m) := by
  have h := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr he)
  field_simp
  nlinarith only [h]

theorem contactStrict (B a d m e s : ℚ) (hB : 0 < B) (hm : 0 < m)
    (ha : a < B*s) (he : B*e < d*m) :
    d*a/B < (d-e)*s+e*((a-(B-m)*s)/m) := by
  have h := mul_pos (sub_pos.mpr ha) (sub_pos.mpr he)
  field_simp
  nlinarith only [h]

theorem firstOrbit (S t p q : ℤ) (hS : S=p+q) (hq : 2 ≤ q) (hp : q < p)
    (h : 3*t=S-1) (hd : p=t ∨ p=2*t ∨ q=t) :
    (p=2*q+1 ∧ t=q) ∨ (p=2*q-2 ∧ t=q-1) := by omega

theorem finalOrbit (S t p q r : ℤ) (hS : S=p+q) (hq : 2 ≤ q) (hp : q < p)
    (h : 19*t=5*S-1) (ht : t=5*r+1)
    (hd : p=t ∨ p=2*t ∨ p=3*t ∨ q=t ∨ q=2*t ∨ q=3*t) :
    1 ≤ r ∧ ((p=14*r+3 ∧ q=5*r+1) ∨ (p=10*r+2 ∧ q=9*r+2) ∨
      (p=15*r+3 ∧ q=4*r+1)) := by omega

theorem fourNoSplit (S t p q : ℤ) (hS : S=p+q) (hq : 2 ≤ q) (hp : q < p)
    (h : 7*t=4*S-1) (hd : p=t ∨ q=t) :
    p=t ∧ 3*p=4*q-1 ∧ 5 ≤ p := by omega

theorem evenPart (z h cl cw al aw bl bw hl hw b c : K) :
    let G := fun x =>
      2*x*((al+x*bl)*cw-(aw+x*bw)*cl)+b*(hl*cw-hw*cl)+
      c*((al+x*bl)*hw-(aw+x*bw)*hl)
    G z+G (-z) = 2*(2*z^2*(bl*cw-bw*cl)+b*(hl*cw-hw*cl)+c*(al*hw-aw*hl)) ∧
      (z-h)^3+(-z-h)^3=2*(-3*h*z^2-h^3) := by
  dsimp
  constructor <;> ring

theorem leadingEven (b k a ap d dp u v : K) :
    let p := 4*b+1
    let q := 3*b+1
    2*k*(v*(q*d-b*k*dp)-b*u*dp)+(u+v*k)*(6*(q*d-b*k*dp)-k*dp)
        +k*ap-6*(p*a-b*k*ap) =
      (6*b+1)*k*ap-6*p*a+u*(6*q*d-(8*b+1)*k*dp)+v*k*(8*q*d-(8*b+1)*k*dp) := by
  dsimp
  ring

theorem substitution (l t w r z e : K) (h : l*t=1) :
    r+l^6*(t^4*z^2-t^6*r)=(l*z)^2 ∧
    -(l^2)*(2*t^4*z)*(l*z)^2*e=-(2*e)*z^3 ∧
    r+l^6*(t^5*z-t^6*r)=l*z ∧
    -(l^2)*t^5*(l*z)^3*e= -e*z^3 ∧
    r+l^6*(w-t^6*r)=l^6*w := by
  have h4 : l^4*t^4=1 := by rw [← mul_pow, h, one_pow]
  have h5 : l^5*t^5=1 := by rw [← mul_pow, h, one_pow]
  have h6 : l^6*t^6=1 := by rw [← mul_pow, h, one_pow]
  refine ⟨?_,?_,?_,?_,?_⟩
  · linear_combination l^2*z^2*h4 - r*h6
  · linear_combination -2*e*z^3*h4
  · linear_combination l*z*h5 - r*h6
  · linear_combination -e*z^3*h5
  · linear_combination -r*h6

theorem thirdLaurent (h k p p' y y' b b' f f' v : K) :
    3*p*v*k+2*(p'*y+p*y')*b+f'*y-p*y*b'-2*f*y'-3*h*v =
      3*(p*k-h)*v+2*p'*y*b+y*(f'-p*b')-2*(f-p*b)*y' := by ring

theorem poleBarrier (k l b : ℤ) (hk : 0 < k) (hl : 0 < l)
    (hb : k+1+2*l ≤ b) (hc : b ≤ max 0 (k-1)) : False := by omega

end Terminal

#print axioms linearized
#print axioms changeOfFrame
#print axioms numeratorRelation
#print axioms quadraticEval
#print axioms rowCost
#print axioms lostCoefficientI
#print axioms lostCoefficientII
#print axioms quotientWindow
#print axioms weightedMaxI
#print axioms weightedMaxII
#print axioms homogeneousObstruction
#print axioms rankLoss
#print axioms diagonalMissing
#print axioms denominatorObstruction
#print axioms squareContact
#print axioms simpleContact
#print axioms firstLocalWeight
#print axioms caseOneLeading
#print axioms caseTwoLeading
#print axioms caseOneValue
#print axioms caseTwoValue
#print axioms contactBounds
#print axioms contactBoundsII
#print axioms congruenceRegions
#print axioms lowerWindow
#print axioms rationalInterval
#print axioms positiveQuadratic
#print axioms quadraticDiscNeg
#print axioms remainderSlope
#print axioms noLinearCommon
#print axioms pivotDivision
#print axioms pivotNonzero
#print axioms linearizedInverse
#print axioms cubicReduction
#print axioms sigmaPivot
#print axioms shiftedProduct
#print axioms shiftCoefficient
#print axioms linearGerm
#print axioms crossCriterion
#print axioms lowBound
#print axioms splitThree
#print axioms contactSeparation
#print axioms ramificationLower
#print axioms genusExcludes
#print axioms degreeFive
#print axioms degreeLow
#print axioms totalCapacity
#print axioms oneCapacity
#print axioms contactIncrement
#print axioms contactStrict
#print axioms firstOrbit
#print axioms finalOrbit
#print axioms fourNoSplit
#print axioms evenPart
#print axioms leadingEven
#print axioms substitution
#print axioms thirdLaurent
#print axioms poleBarrier

end Squares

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

end Squares

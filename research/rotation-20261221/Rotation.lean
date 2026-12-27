import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
open Finset
namespace Rotation

section Across

-- The constant polynomials in the horizontal expansion have been separated
-- before the arithmetic argument below.  The sums index all rotations except 1.
theorem weight_shift (s t u j b : ℚ)
    (he : u + j*t = b) (hp : s ≤ u+j*s) :
    s ≤ b-j*(t-s) := by
  linarith

theorem conjugate_bound (b a c : ℚ) (hm : a ≤ b)
    (h : min a b ≤ c) : a ≤ c := by
  rwa [min_eq_left hm] at h

theorem product_bound {ι : Type*} (I : Finset ι) (v e : ι → ℚ)
    (b t r : ℚ) (hb : b ≤ t)
    (he : ∀ i ∈ I, v i ≤ -r * e i) :
    b + ∑ i ∈ I, v i ≤ t - r * ∑ i ∈ I, e i := by
  have h := Finset.sum_le_sum he
  rw [← Finset.mul_sum] at h
  linarith

theorem upper_degree (s t r u k T b D : ℚ)
    (hst : s < t) (hr : r = u + k*(t-s))
    (hp : s-r*T ≤ b-D*(t-s)) (hc : b ≤ t-u*T) :
    D ≤ 1+k*T := by
  apply le_of_mul_le_mul_right _ (sub_pos.mpr hst)
  rw [hr] at hp
  linarith

theorem lower_degree (t u k T b D : ℚ)
    (hu : 0 < u) (hk : 0 ≤ k)
    (hc : b ≤ t-u*T) (hf : D*u = -k*b) :
    -k*t/u+k*T ≤ D := by
  apply le_of_mul_le_mul_right _ hu
  rw [add_mul, div_mul_cancel₀ _ hu.ne']
  linarith [mul_le_mul_of_nonneg_left hc hk]

theorem product_contradiction (s t r u k T b D : ℚ)
    (hst : s < t) (hr : r = u + k*(t-s))
    (hu : 0 < u) (hk : 0 ≤ k) (he : 1 < -k*t/u)
    (hp : s-r*T ≤ b-D*(t-s)) (hc : b ≤ t-u*T)
    (hf : D*u = -k*b) : False := by
  have h₁ := upper_degree s t r u k T b D hst hr hp hc
  have h₂ := lower_degree t u k T b D hu hk hc hf
  linarith

theorem some_drop {ι : Type*} (I : Finset ι) (v e m : ι → ℚ)
    (s t r u k a l : ℚ)
    (hst : s < t) (hr : r = u + k*(t-s)) (hu : 0 < u)
    (hk : 0 ≤ k) (he : 1 < -k*t/u)
    (ha : a ≤ t) (hv : ∀ i ∈ I, v i ≤ -u * e i)
    (hp : s-r*(∑ i ∈ I, e i) ≤
       a+(∑ i ∈ I, v i)-(l+∑ i ∈ I, m i)*(t-s)) :
    l*u ≠ -k*a ∨ ∃ i ∈ I, m i*u ≠ -k*v i := by
  by_contra! h
  have hc := product_bound I v e a t u ha hv
  apply product_contradiction _ _ _ _ _ _ _ _ hst hr hu hk he hp hc
  rw [add_mul, h.1, Finset.sum_mul, mul_add]
  have hx : ∑ i ∈ I, m i * u = ∑ i ∈ I, -k * v i := Finset.sum_congr rfl h.2
  rw [hx, Finset.mul_sum]

end Across

section Integers

theorem child_den (α β di J J' k d : ℤ)
    (hm : α*k > α+β)
    (hr : J = α+β) (h : d*J' = di*(α*(k-1)-β)) :
    d*J' = di*(α*k-J) ∧ 0 < α*k-J := by
  constructor
  · rw [h, hr]
    ring
  · omega

theorem zero_root (ρ s : ℚ) (h : ρ = 7/2) (p : s = -5/2) :
    ρ+s = 1 ∧ -(ρ+7*s) = 14 ∧ -2*(ρ+3*s) = 8 := by
  rw [h, p]
  norm_num

theorem coprime_obstruction (n ℓ J : ℕ)
    (hdiv : n ∣ ℓ*J) (hnot : ¬ n ∣ ℓ) : ¬ n.Coprime J := by
  intro h
  exact hnot (h.dvd_of_dvd_mul_right hdiv)

theorem changed_power (d n j k : ℕ) (h : n ∣ j*d)
    (hk : d ∣ k) (hbad : ¬ n ∣ j*k) : False := by
  apply hbad
  exact dvd_trans h (Nat.mul_dvd_mul_left j hk)

theorem strict_divisor (D E : ℕ) (h : E ∣ D) (he : E < D) :
    2*E ≤ D := by
  obtain ⟨m,rfl⟩ := h
  have hm : 2 ≤ m := by
    by_contra! hn
    have h' : m = 0 ∨ m = 1 := by omega
    rcases h' with h' | h' <;> simp [h'] at he
  simpa [Nat.mul_comm] using Nat.mul_le_mul_left E hm

theorem fixed_terminal (p q n d L J : ℕ) (hq : 1 < q) (hn : 0 < n)
    (hd : d ≤ p) (hL : 0 < L) (hJ : J*d+L = (p+q)*n*L) :
    n < J := by
  by_contra! bad
  have hs := Nat.mul_le_mul bad hd
  have he : p*n + 2 ≤ (p+q)*n := by
    rw [add_mul]
    have h₂ : 2*1 ≤ q*n := Nat.mul_le_mul hq hn
    omega
  have h₂ := Nat.mul_le_mul_right L he
  have h₃ := Nat.mul_le_mul_left (p*n) (show 1 ≤ L from hL)
  rw [Nat.mul_comm n p] at hs
  linarith

theorem degree_three (ρ s : ℚ) (h₀ : ρ+s=1) (h₁ : 3*s = -2*ρ) :
    ρ=3 ∧ s= -2 ∧ -(ρ+2*s)=1 := by constructor <;> [linarith; constructor <;> linarith]

theorem degree_four (ρ s : ℚ) (h₀ : ρ+s=1) (h₁ : 4*s = -3*ρ) :
    ρ=4 ∧ s= -3 ∧ -(ρ+3*s)=5 := by constructor <;> [linarith; constructor <;> linarith]

theorem degree_five (ρ s : ℚ) (h₀ : ρ+s=1) (h₁ : 5*s = -4*ρ) :
    ρ=5 ∧ s= -4 ∧ ∀ k : ℚ, -(ρ+k*s)=4*k-5 := by
  have h : ρ=5 := by linarith
  have e : s= -4 := by linarith
  exact ⟨h,e,fun k => by rw [h,e]; ring⟩

end Integers

section FourthResidues

variable {R : Type*} [CommRing R]

-- E and O are the full even and odd parts.  y and v denote the
-- components with exponents 2 and 3 mod 4.  The combination below
-- avoids extending the ground field to split the polynomial.
def part (h a z E O y v : R) :=
  h*(E^2*((E+y)*y+v^2)+O^2*(y^2+(O+v)*v))+a*z*((E+y)*(O+v)+y*v)

def cof (h a z E O y v : R) :=
  h*E*y*(E+O)+h*O^2*v+h*(E+O)*(y^2+v^2)+a*z*(O+v)

theorem residue_combination (h₂ : (2:R)=0)
    (h a z E O y v P : R) (hp : z*P = a*z+h*E*O) :
    part h a z E O y v =
      a*z*O^2 + z*P*O*(y+v) + (E+O)*cof h a z E O y v := by
  rw [hp]
  unfold part cof
  linear_combination
    (a*z*y*v-h*E*O*((E+O)*y+O*v+y^2+v^2)-a*z*O*(O+v)) * h₂

theorem pair_bezout (a ai P z u : R) (hi : ai*a=1)
    (hp : P = a + z*u) : IsCoprime P z := by
  exact ⟨ai,-ai*u,by rw [hp]; linear_combination hi⟩

theorem residue_bezout (h₂ : (2:R)=0)
    (h a ai z E B C y v P : R)
    (hi : ai*a=1) (hp : P=a+h*E*B) (hb : B=z*C)
    (he : part h a z E (z*B) y v = 0) :
    IsCoprime (E+z*B) P := by
  have hz := pair_bezout a ai P z (h*E*C) hi (by rw [hp,hb]; ring)
  have hB := pair_bezout a ai P B (h*E) hi (by rw [hp]; ring)
  have ha : IsCoprime P a := ⟨0,ai,by simp only [zero_mul, zero_add,hi]⟩
  have hO := hz.mul_right hB
  obtain ⟨u,w,hw⟩ := (ha.mul_right hz).mul_right (hO.pow_right (n:=2))
  have hr := residue_combination h₂ h a z E (z*B) y v P (by rw [hp]; ring)
  refine ⟨-w*cof h a z E (z*B) y v, u-w*z*(z*B)*(y+v), ?_⟩
  linear_combination hw+w*hr-w*he

end FourthResidues

section Endpoint

open Polynomial
variable {K : Type*} [Field K]

theorem divided_square (A B P W : K[X])
    (hc : IsCoprime A P) (hw : A^2*W=B^2*P)
    (hd : (X*B).natDegree ≤ A.natDegree) : B=0 := by
  by_contra hb
  have hi : A^2 ∣ B^2*P := ⟨W,hw.symm⟩
  have he : A^2 ∣ B^2 := (hc.pow_left (m:=2)).dvd_of_dvd_mul_right hi
  have h := natDegree_le_of_dvd he (pow_ne_zero 2 hb)
  rw [natDegree_pow,natDegree_pow] at h
  rw [natDegree_mul X_ne_zero hb,natDegree_X] at hd
  omega

theorem critical_odd (h₂ : (2:K[X])=0)
    (h a ai E B C y v W : K[X]) (hi : ai*a=1) (hb : B=X*C)
    (hd : (X*B).natDegree ≤ (E+X*B).natDegree)
    (he : part h a X E (X*B) y v = 0)
    (hw : (E+X*B)^2 * (X^3*W) = h*E*(X*B)^3+a*X*(X*B)^2) :
    B=0 := by
  have hc := residue_bezout h₂ h a ai X E B C y v (a+h*E*B) hi rfl hb he
  apply divided_square _ _ _ W hc _ hd
  apply mul_left_cancel₀ (pow_ne_zero 3 (X_ne_zero (R:=K)))
  linear_combination hw

theorem fourth_one_class (h E E₀ E₂ : K[X])
    (hh : h ≠ 0) (hn : E ≠ 0) (he : h*(E^2*(E₀*E₂))=0) :
    E₀=0 ∨ E₂=0 :=
  mul_eq_zero.mp ((mul_eq_zero.mp ((mul_eq_zero.mp he).resolve_left hh)).resolve_left
    (pow_ne_zero 2 hn))

end Endpoint

section Sizes

theorem stop_cap (n k ℓ D : ℚ) (hk : 0 < k)
    (hr : n ≤ D*(n-ℓ*k)) :
    k*(ℓ-1) < (D-1)*(n-ℓ*k) := by
  linarith

theorem single_cap (n k ℓ : ℚ) (hk : 1 ≤ k) (hn : 1 ≤ n)
    (hr : 1 ≤ n-ℓ*k) : k*(ℓ-1) ≤ (n-2)*(n-ℓ*k) := by
  linarith [mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hr)]

theorem edge_cap (n k ℓ D d : ℚ) (hk : 0 < k) (hd : 0 < d)
    (hr : n*d ≤ D*(ℓ*k-n)) :
    k*(ℓ-1)*d < (D+d)*(ℓ*k-n) := by
  linarith [mul_pos hk hd]

theorem direct_rescale (n ℓ k I J d : ℚ) (hd : 0 < d)
    (h : d*J*(n-ℓ*k)=I*n*(ℓ-1)) (he : 0 < n-ℓ*k)
    (hn : 0 < n) (hl : 1 ≤ ℓ) (hi : I ≤ d*k) :
    J ≤ n*(k*(ℓ-1)/(n-ℓ*k)) := by
  have m := mul_le_mul_of_nonneg_right hi (mul_nonneg hn.le (sub_nonneg.mpr hl))
  rw [← mul_div_assoc]
  apply (le_div_iff₀ he).2
  apply le_of_mul_le_mul_left _ hd
  linarith

theorem first_four (p q d : ℕ) (hp : q < p) (hq : 1 < q)
    (he : 5*d+1 = 3*(p+q)) (hs : d ∣ p ∨ d ∣ q) :
    d = p ∧ 2*p+1=3*q := by
  rcases hs with h|h
  · have hle := Nat.le_of_dvd (by omega) h
    by_cases heq : d=p
    · omega
    · have ht := strict_divisor p d h (by omega)
      omega
  · have hle := Nat.le_of_dvd (by omega) h
    omega

theorem orbit_p (S p q n d a h : ℤ) (hp : p=a*d) (hs : S=p+q)
    (hh : h*d=S*n-1) : (h-a*n)*p-a*n*q= -a := by
  rw [hs] at hh
  linear_combination h*hp+a*hh

theorem orbit_q (S p q n d a h : ℤ) (hq : q=a*d) (hs : S=p+q)
    (hh : h*d=S*n-1) : a*n*p-(h-a*n)*q=a := by
  rw [hs] at hh
  linear_combination -h*hq-a*hh

end Sizes

section Equations

variable {R : Type*} [CommRing R]

theorem eliminate_odd (w D B b G T : R)
    (h₂ : 3*w^2*G = 6*B^2+3*b*B-w+2*T-3*D)
    (h₀ : w^2*G*D = B^4+b*B^3-w*B^2-b*w^2*B-w^3) :
    3*D^2-2*D*T-(6*B^2+3*b*B-w)*D+
        3*(B^4+b*B^3-w*B^2-b*w^2*B-w^3)=0 := by
  linear_combination D*h₂-3*h₀

theorem repackage (w D B c T : R) :
    3*D^2-2*D*T-(6*B^2-6*c*B-w)*D+
       3*(B^4-2*c*B^3-w*B^2+2*c*w^2*B-w^3) =
    3*((B^2-D)^2-w*(B^2-D)-w^3-2*c*B*(B^2-D-w^2))-2*D*(T+w) := by
  ring

theorem second_error (E O H Y : R) :
    3*(E+O)^2*O^2-(E^2-O^2)*(E*(2*H)-O*(O+2*Y)) =
    2*(2*E^2*O^2+3*E*O^3+O^4-(E^2-O^2)*(E*H-O*Y)) := by
  ring

theorem weight_rect (d r i j : ℤ) (h : d = 4*r+1) :
    d*j-r*i = r*(4*j-i)+j := by rw [h]; ring

theorem fourth_face (d r n i j : ℤ) (hr : 0 < r) (h : d=4*r+1)
    (hi : 0 ≤ i) (hc : d*j-r*i ≤ n*d) (he : 4*n ≤ 4*j-i) :
    i=0 ∧ j=n := by
  rw [h] at hc
  have hj : j ≤ n := by linarith [mul_le_mul_of_nonneg_left he hr.le]
  omega

theorem third_face (d r n i j : ℤ) (hr : 0 < r) (h : d=4*r+1)
    (hi : 0 ≤ i) (hc : d*j-r*i ≤ n*d-r) (he : 4*n-1 ≤ 4*j-i) :
    i=1 ∧ j=n := by
  rw [h] at hc
  have hj : j ≤ n := by linarith [mul_le_mul_of_nonneg_left he hr.le]
  have hn : j=n := by omega
  rw [hn] at hc
  have hx : i ≠ 0 := by intro h₀; rw [h₀] at hc; linarith
  omega

end Equations

#print axioms weight_shift
#print axioms conjugate_bound
#print axioms product_bound
#print axioms upper_degree
#print axioms lower_degree
#print axioms product_contradiction
#print axioms some_drop
#print axioms child_den
#print axioms zero_root
#print axioms coprime_obstruction
#print axioms changed_power
#print axioms strict_divisor
#print axioms fixed_terminal
#print axioms degree_three
#print axioms degree_four
#print axioms degree_five
#print axioms residue_combination
#print axioms pair_bezout
#print axioms residue_bezout
#print axioms divided_square
#print axioms critical_odd
#print axioms fourth_one_class
#print axioms stop_cap
#print axioms single_cap
#print axioms edge_cap
#print axioms direct_rescale
#print axioms first_four
#print axioms orbit_p
#print axioms orbit_q
#print axioms eliminate_odd
#print axioms repackage
#print axioms second_error
#print axioms weight_rect
#print axioms fourth_face
#print axioms third_face

end Rotation

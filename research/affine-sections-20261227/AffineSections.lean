import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.ZMod.Basic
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
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.GroupTheory.Commutator.Basic
import Mathlib.Tactic.Abel
open Finset
namespace AffineSections

section Origin

variable {K : Type*} [Field K]

theorem second_jet [CharZero K] (B Q E C eta : K)
    (h : -3*B+6*Q+6*eta*E-3*eta*C = 0)
    (hc : C = 2*E) : B = 2*Q := by
  rw [hc] at h
  linear_combination -h/3

theorem first_jet [CharZero K] (B Q E P delta eta : K)
    (h : 2*delta*E+4*eta*Q-2*P-2*eta*B = 0)
    (hb : B = 2*Q) : P = delta*E := by
  rw [hb] at h
  linear_combination -h/2

theorem origin_delta (alpha delta eta P Q E : K)
    (h : delta*Q-eta*P = alpha)
    (hp : P = delta*E) (ha : alpha ≠ 0) : delta ≠ 0 := by
  intro hz
  apply ha
  rw [← h,hp,hz]
  ring

theorem finite_origin (delta eta L : K)
    (hd : delta ≠ 0) (hx : delta*L+eta*L^2 = 0)
    (hy : eta*L = 0) : L = 0 := by
  have h : delta*L = 0 := by linear_combination hx - L*hy
  exact (mul_eq_zero.mp h).resolve_left hd

theorem missing_origin (delta Q : K) (hd : delta ≠ 0) :
    Q-delta ≠ Q := by
  intro h
  apply hd
  linear_combination -h

theorem fixed_nonzero (b c w t : K) (hb : b ≠ 0)
    (ht : w = c*t+b) (hw : w = t) : c ≠ 1 ∧ t ≠ 0 := by
  constructor
  · intro h
    rw [hw,h] at ht
    exact hb (by linear_combination -ht)
  · intro h
    rw [hw,h] at ht
    exact hb (by linear_combination -ht)

end Origin



section Projection

variable {K : Type*} [CommRing K]

theorem implicit_eq (w E L V U y : K) (hy : y = w*L^2+E*L) (hu : U = L*V) :
    w*U^2+E*U*V-y*V^2 = 0 := by
  rw [hu,hy]
  ring

theorem integral_element (w E L V U y : K) (hy : y = w*L^2+E*L) (hu : U = L*V) :
    (w*L)^2+E*(w*L) = w*y ∧ (w*L)*V = w*U ∧ (w*L+E)*U = y*V := by
  rw [hu,hy]
  exact ⟨by ring, by ring, by ring⟩

theorem chart_inverse (L w eta delta r h : K) :
    L*(w*L^2+(eta+w^2*r)*L+(delta+w*h))-(w*L)*h-(w*L)^2*r =
      w*L^3+eta*L^2+delta*L := by ring

theorem polar_formula (L w V E S Xw Yw U1 V1 X1 : K)
    (hx : X1 = (L+S)*(2*w*L+E)+V)
    (hu : U1-L*V1 = -Xw+(L+S)*Yw) :
    V^2*Yw+V*(2*w*L+E)*(U1-L*V1) =
      V*(X1*Yw-Xw*(2*w*L+E)) := by
  rw [hx,hu]
  ring

theorem vertical_jac (w L E B C : K) (h : w*L = -E)
    (hb : w*B = E*(C-E)) :
    w*(B+2*C*L+3*w*L^2) = 2*E^2-C*E := by
  linear_combination hb + (2*C + 3*(w*L-E))*h

theorem diagonal_polar (E S h P Q : K) :
    E*(P-S*Q)*h-Q*h^2 = -((h+E*S)*Q-E*P)*h := by ring

theorem shifted_slope (E w h c H A : K)
    (hc : c*H=A) (hw : w*H=w*A-E^2*h) :
    w*(c-1)*H=E^2*h := by
  linear_combination w*hc-hw

end Projection

section Diagonal

variable {K : Type*} [Field K]

theorem root_critical (w c H E h : K)
    (hw : w ≠ 0) (hc : c ≠ 1) (he : E ≠ 0)
    (hrel : w*(c-1)*H=E^2*h) : H = 0 ↔ h = 0 := by
  constructor
  · intro hz
    rw [hz,mul_zero] at hrel
    exact (mul_eq_zero.mp hrel.symm).resolve_left (pow_ne_zero 2 he)
  · intro hz
    rw [hz,mul_zero] at hrel
    exact (mul_eq_zero.mp hrel).resolve_left (mul_ne_zero hw (sub_ne_zero.mpr hc))

end Diagonal


section TwoProjections

def surfNum (N m n r u v V a : ℤ) : ℤ :=
  let P := V + a*r*v
  (N*r+1)*P^2 - N*r*(P-u)^2 - (m*r+1)*V^2 +
    r*(-P+u+(m-1)*V-(a-1)*(u+((N*n+1)*(N*r+1)+1)*v))

def planeNum (N r u v a k : ℤ) : ℤ :=
  let L := k*u+v
  r*(a*L*(L-1)-(N*r+1)*u*(k*u-1))

def excess (N m n r u v V a k : ℤ) : ℤ :=
  let L := k*u+v
  a*(a*r-1)*L*(L-1)+V*(2*a*L+m-2-m*V)-
    (a-1)*((N*r+1)*(N*n*v+u*(u-1))+2*L)

theorem axis_difference (N m n r u v V : ℤ) :
    surfNum N m n r u v V 1 - planeNum N r u v 1 N =
      r*excess N m n r u v V 1 N := by
  unfold surfNum planeNum excess
  dsimp
  ring

theorem branch_difference (N m n r u v V : ℤ) :
    surfNum N m n r u v V N - planeNum N r u v N 1 =
      r*excess N m n r u v V N 1 := by
  unfold surfNum planeNum excess
  dsimp
  ring

theorem split_difference (N m n r u v V U z Z a k : ℤ) :
    let L := k*u+v
    let M := k*U+z
    excess N m n r (u+U) (v+z) (V+Z) a k -
      excess N m n r u v V a k-excess N m n r U z Z a k =
      2*(a*(a*r-1)*L*M+a*(L*Z+M*V)-m*V*Z-(a-1)*(N*r+1)*u*U) := by
  dsimp [excess]
  ring

theorem vertex_min (h m V : ℤ) (hh : 1 ≤ h) (hm : 2 ≤ m)
    (hv : 0 ≤ V) (hl : V ≤ h) :
    -(m-2)*h*(h-1) ≤ V*(2*h+m-2-m*V) := by
  have ha : 0 ≤ (m-2)*(h-1) := mul_nonneg (by linarith) (by linarith)
  have hb : 0 ≤ m*V := mul_nonneg (by linarith) hv
  have hc := mul_nonneg (sub_nonneg.mpr hl) (add_nonneg ha hb)
  linarith only [hc]

theorem cross_min (h k m V W : ℤ) (hm : 2 ≤ m)
    (hv : 0 ≤ V) (hw : 0 ≤ W) (ha : V ≤ h) (hb : W ≤ k) :
    -(m-2)*h*k ≤ h*W+k*V-m*V*W := by
  have h1 := mul_nonneg (sub_nonneg.mpr ha) hw
  have h2 := mul_nonneg (sub_nonneg.mpr hb) hv
  have h3 := mul_nonneg (sub_nonneg.mpr hm)
    (sub_nonneg.mpr (mul_le_mul ha hb hw (le_trans hv ha)))
  linarith only [h1,h2,h3]

theorem axis_bound (m r L V d e : ℤ)
    (hm : 2 ≤ m) (hL : 1 ≤ L) (hv : 0 ≤ V) (hl : V ≤ L)
    (he : 0 ≤ e)
    (h : 2*d=(r-1)*L*(L-1)+V*(2*L+m-2-m*V)+e) :
    (r-m+1)*L*(L-1) ≤ 2*d := by
  linarith only [vertex_min L m V hL hm hv hl,h,he]

theorem near_count (N n u v : ℤ) (hu : 0 ≤ u) (hb : u ≤ N*n+1) :
    N*n*v+u*(u-1) ≤ N*n*(u+v) := by
  linarith only [mul_nonneg hu (sub_nonneg.mpr hb)]

theorem branch_constant (N m n r L : ℤ) :
    (N*(N*r-1)*L*(L-1)-(m-2)*N*L*(N*L-1)-
      (N-1)*(N*n*(N*r+1)+2)*L) =
    (N^2*(r-(m-2)-(N-1)*n)-N)*L*(L-1)-
      (N-1)*(N*(m-2)+N*n+2)*L+(N-1)*N^2*n*L*(L-1-r) := by ring

end TwoProjections


section LowestWeight

theorem delta_deduction (a b K l z d : ℤ) (hK : K=a+b)
    (h : (l-1)*(K-1)+z+d ≤ (a-1)*(b-1)) :
    z+d ≤ a*b-(K-1)*l := by
  rw [hK] at *
  linarith only [h]

theorem carry (m N n i j d l : ℤ)
    (hm : m=d*n+2) (hN : N=m+d) (hn : n=i+j-1) :
    N*(m*i*j-1-n*l-n) =
      (m*i*(m*j-1)-N*n*l)+m*d*i*j-d*i-N*j := by
  subst N
  subst m
  subst n
  ring

theorem carry_remainder (m N d i j : ℤ)
    (hd : 1 ≤ d) (hi : 1 ≤ i) (hj : 1 ≤ j) (hm : d+2 ≤ m)
    (hN : N=m+d) (hmin : j+2 ≤ N) :
    -N < m*d*i*j-d*i-N*j := by
  have hp : 1 ≤ d*i := by nlinarith
  rcases eq_or_lt_of_le hp with he|he
  · have h0 : m*d*i*j-d*i-N*j = -d*j-1 := by
      rw [hN]
      linear_combination (1-m*j)*he
    have h1 : d = 1 := by nlinarith
    rw [h0,h1]
    linarith
  · have hu : 0 ≤ (m-1)*(d*i-1)-d-1 := by
      have hx : 1 ≤ d*i-1 := by linarith
      have hy := mul_le_mul_of_nonneg_right hm (show 0 ≤ d*i-1 by linarith)
      nlinarith [mul_nonneg (show 0 ≤ d+1 by linarith) (sub_nonneg.mpr hx)]
    have hz : 0 ≤ m*(d*i-1)-d := by linarith only [hu,hp]
    have h1 := mul_nonneg (sub_nonneg.mpr hj) hz
    rw [hN] at *
    linarith only [hu,h1,hm,hd]

theorem integral_carry (N x y z : ℤ)
    (hp : 0 < N) (hy : 0 ≤ y) (hz : -N < z)
    (h : N*x=y+z) : 0 ≤ x := by
  by_contra hn
  have hk : x ≤ -1 := by linarith
  have := mul_le_mul_of_nonneg_left hk hp.le
  linarith

theorem all_indices (m n N i j r l H : ℤ) (hn : 0 ≤ n)
    (hl : H ≤ l*(N*r+1))
    (hc : n ≤ m*i*j-1-n*l) :
    let a := m*i
    let b := m*j-1
    let M := a*(b*r+j)
    n*H+r*(a*b-N*n*l)+n ≤ M-1 := by
  dsimp
  linarith only [mul_le_mul_of_nonneg_left hl hn,hc]

theorem degree_shift (N n m d M e H : ℤ)
    (hn : e=n+1) (hm : N=m+d) (hk : m=d*n+2) :
    N*(M-e)-n*(N-1)*H+n*(m-H) =
      N*(M-1-n*H)-(m-2) := by
  subst e
  subst N
  subst m
  ring

theorem ordinary_bound (N n M H : ℤ)
    (hN : 4 ≤ N) (h : M-2-n ≤ N*(M-n-1)-n*(N-1)*H) :
    n*H ≤ M-n-1 := by
  by_contra hn
  have ha : 1 ≤ n*H-(M-n-1) := by linarith
  linarith only [h,hN,mul_le_mul_of_nonneg_left ha (show 0 ≤ N-1 by linarith)]

theorem sixth_germ (T Z : ℚ) :
    (2*T)*(-3*T*Z^2)-(-3*Z^2)*(2*T^2-Z^3) = -3*Z^5 := by ring

theorem sixth_graph (T t : ℚ) :
    2*T^3-3*T*(T^2-t^2)-2*t^3 = -(T-t)^2*(T+2*t) := by ring

end LowestWeight


section IndependentQuotients

variable {H P I : Type*} [Group H] [Group P]

theorem perfect_meet (f : H →* P) (A : Subgroup P) (K L : Subgroup H)
    [K.Normal] [L.Normal] (hp : A ≤ ⁅A,A⁆)
    (hk : A ≤ K.map f) (hl : A ≤ L.map f) :
    A ≤ (K ⊓ L).map f := by
  calc
    A ≤ ⁅A,A⁆ := hp
    _ ≤ ⁅K.map f,L.map f⁆ := Subgroup.commutator_mono hk hl
    _ = (⁅K,L⁆ : Subgroup H).map f := (Subgroup.map_commutator K L f).symm
    _ ≤ _ := Subgroup.map_mono (Subgroup.commutator_le_inf K L)

theorem perfect_family (f : H →* P) (A : Subgroup P)
    (K : I → Subgroup H) [∀ i, (K i).Normal]
    (hp : A ≤ ⁅A,A⁆) (hr : A ≤ f.range) (s : Finset I)
    (hk : ∀ i ∈ s, A ≤ (K i).map f) :
    A ≤ (⨅ i ∈ s, K i).map f := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa [Subgroup.map_top] using hr
  | @insert i s _ ih =>
    rw [Finset.iInf_insert]
    have hN : (⨅ j ∈ s, K j).Normal := by
      constructor
      intro x hx y
      simp only [Subgroup.mem_iInf] at hx ⊢
      intro j hj
      exact (inferInstance : (K j).Normal).conj_mem x (hx j hj) y
    exact perfect_meet f A _ _ hp (hk i (mem_insert_self i s))
      (ih (fun j h => hk j (mem_insert_of_mem h)))

theorem restricted_distinct (f : H →* P) (A : Subgroup P) (D K : Subgroup H)
    [D.Normal] [K.Normal] (hp : A ≤ ⁅A,A⁆)
    (hd : A ≤ D.map f) (hk : A ≤ K.map f) :
    A ≤ (⁅D,D⁆ ⊓ K : Subgroup H).map f := by
  have hk' : A ≤ (D ⊓ K).map f := perfect_meet f A D K hp hd hk
  calc
    A ≤ ⁅A,A⁆ := hp
    _ ≤ ⁅D.map f,(D ⊓ K).map f⁆ := Subgroup.commutator_mono hd hk'
    _ = (⁅D,D ⊓ K⁆ : Subgroup H).map f :=
      (Subgroup.map_commutator D (D ⊓ K) f).symm
    _ ≤ _ := Subgroup.map_mono (le_inf
      (Subgroup.commutator_mono le_rfl inf_le_left)
      ((Subgroup.commutator_le_right D (D ⊓ K)).trans inf_le_right))

variable {G : I → Type*} [∀ i, Group (G i)]

theorem coordinate_lift [Fintype I] (p : ∀ i, H →* G i)
    (A : ∀ i, Subgroup (G i)) (hp : ∀ i, A i ≤ ⁅A i,A i⁆)
    (hr : ∀ i, A i ≤ (p i).range)
    (hd : ∀ i j, j ≠ i → A i ≤ (p j).ker.map (p i))
    (i : I) (u : G i) (hu : u ∈ A i) :
    ∃ a : H, p i a = u ∧ ∀ j, j ≠ i → p j a = 1 := by
  classical
  have h := perfect_family (p i) (A i) (fun j => (p j).ker)
    (hp i) (hr i) (Finset.univ.erase i)
    (fun j hj => hd i j (Finset.mem_erase.mp hj).1)
  obtain ⟨a,ha,he⟩ := Subgroup.mem_map.mp (h hu)
  refine ⟨a,he,fun j hj => MonoidHom.mem_ker.mp ?_⟩
  exact Subgroup.mem_iInf.mp (Subgroup.mem_iInf.mp ha j)
    (Finset.mem_erase.mpr ⟨hj,Finset.mem_univ j⟩)

theorem independent_images [Fintype I] (p : ∀ i, H →* G i)
    (A : ∀ i, Subgroup (G i)) (hp : ∀ i, A i ≤ ⁅A i,A i⁆)
    (hr : ∀ i, A i ≤ (p i).range)
    (hd : ∀ i j, j ≠ i → A i ≤ (p j).ker.map (p i))
    (u : ∀ i, G i) (hu : ∀ i, u i ∈ A i) :
    ∃ a : H, ∀ i, p i a = u i := by
  classical
  suffices h : ∀ s : Finset I, ∃ a : H,
      ∀ i, p i a = if i ∈ s then u i else 1 by
    obtain ⟨a,ha⟩ := h Finset.univ
    exact ⟨a,fun i => by simpa using ha i⟩
  intro s
  induction s using Finset.induction_on with
  | empty => exact ⟨1,fun i => by simp⟩
  | @insert i s hi ih =>
    obtain ⟨a,ha⟩ := ih
    obtain ⟨b,hb,h0⟩ := coordinate_lift p A hp hr hd i (u i) (hu i)
    refine ⟨a*b,fun j => ?_⟩
    by_cases ht : j = i
    · subst j
      simp [ha,hi,hb]
    · simp [ha,h0 j ht,ht]

end IndependentQuotients


section ArithmeticCosts

theorem binary_cost (n : ℕ) (hn : 13 ≤ n) :
    3*n < 6*(n/3+n/9)+16*(n/13) := by
  have h : n = 13 ∨ n = 14 ∨ n = 15 ∨ n = 16 ∨ n = 17 ∨ n = 18 ∨ n = 19 ∨ n = 20 ∨ n = 21 ∨ n = 22 ∨ n = 23 ∨ n = 24 ∨ n = 25 ∨ n = 26 ∨ 27 ≤ n := by omega
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | h <;> first | decide | omega

theorem binary_linear (d x y s : ℤ) (hd : 0 < d)
    (h3 : 4*x ≤ 3*d) (h13 : 144*y ≤ 13*d)
    (hs : 3*s < 6*x+16*y) : s < 2*d := by
  linarith

theorem odd_cost (n : ℕ) (hn : 13 ≤ n) :
    2*n+3 ≤ 3*(n/2+n/4+n/8) := by
  omega

theorem ternary_cost (n : ℕ) (hn : 13 ≤ n) : n ≤ 8*(n/5) := by
  omega

theorem ternary_linear (d x s : ℤ) (hd : 0 < d)
    (h : 16*x ≤ 5*d) (hs : s ≤ 8*x) : 2*s < 6*d := by
  linarith

theorem threshold_linear (n : ℤ) (hn : 13 ≤ n) :
    (n+1)^2 < 2*(n-1)^2 := by
  nlinarith [(show 0 ≤ (n-13)^2 by positivity)]

theorem product_two (n m : ℤ) (hn : 15 ≤ n) (hm : 15 ≤ m) :
    15*(n+m) ≤ 2*n*m := by
  nlinarith [mul_nonneg (show 0 ≤ n-15 by linarith)
                         (show 0 ≤ m-15 by linarith)]

theorem product_next (D s n : ℤ) (hd : 15 ≤ D)
    (hn : 15 ≤ n) (h : 15*s ≤ 2*D) :
    15*(s+n) ≤ 2*(D*n) := by
  nlinarith [mul_nonneg (show 0 ≤ D-15 by linarith)
                         (show 0 ≤ n-15 by linarith)]

theorem extra_cost (m D s g r : ℤ) (hd : D ≤ m) (hs : 15*s ≤ 2*D)
    (hg : 5*(2*g-2) > 3*m) (hr : 2*r < s) :
    15*(m-s) ≥ 13*m ∧ 15*(2*g-2-2*r) > 7*m := by
  constructor <;> linarith

end ArithmeticCosts


section QuotientGenus

theorem subset_ratio (u s : ℚ) (hu : 3 ≤ u) :
    ((u-s)*(u-s-1)+s)/(u*(u-1)) = 1 - s/u*(2-s/(u-1)) := by
  have h : u ≠ 0 := by linarith
  have h' : u-1 ≠ 0 := by linarith
  field_simp
  ring

theorem fixed_recursion (u s : ℚ) (hu : 3 ≤ u) :
    (1-s/u*(2-s/(u-1))) - (1-s/(u-1)*(2-s/(u-2))) =
      2*s*(u-2-s)/(u*(u-1)*(u-2)) := by
  have h : u ≠ 0 := by linarith
  have h' : u-1 ≠ 0 := by linarith
  have h'' : u-2 ≠ 0 := by linarith
  field_simp
  ring

theorem fixed_increase (u s : ℚ) (hs : 5 ≤ s) (hu : s+2 ≤ u) :
    1-s/(u-1)*(2-s/(u-2)) ≤ 1-s/u*(2-s/(u-1)) := by
  rw [← sub_nonneg, fixed_recursion u s (by linarith)]
  have ha : 0 ≤ u-2-s := by linarith
  have hb : 0 < u-1 := by linarith
  have hc : 0 < u-2 := by linarith
  have hd : 0 < u := by linarith
  positivity

theorem extra_depth (n t d E : ℚ)
    (ht : 4 ≤ t) (hn : E+(t-1)*d+1 ≤ n)
    (hd : E+1 ≤ 2*d) :
    (t+1)*(E+1) ≤ 2*n := by
  nlinarith [mul_le_mul_of_nonneg_left hd (show 0 ≤ t-1 by linarith)]

theorem subset_genus (n E : ℚ) (hn : 15 ≤ n) (hs : 5*(E+1) ≤ 2*n) :
    3/5 < 1- (n+1)*E/(n*(n-1)) := by
  have h : 0 < n*(n-1) := mul_pos (by linarith) (by linarith)
  have hh : (n+1)*E/(n*(n-1)) < 2/5 := by
    rw [div_lt_iff₀ h]
    nlinarith [mul_le_mul_of_nonneg_left hs (show 0 ≤ n+1 by linarith)]
  linarith

theorem partition_genus (n : ℚ) (hn : 15 ≤ n) :
    3/5 < 8/5*((n+1)/(n-1))-1-3/n := by
  have h : 0 < n := by linarith
  have h' : 0 < n-1 := by linarith
  field_simp
  linarith

theorem boundary_genus (u v : ℚ) (hi : u ≤ 77/180) (hb : v ≤ 13/45) :
    1 ≤ 4*(1-u)+(1-v)-2 := by
  linarith

theorem conjugate_genus (u v : ℚ) (hi : 18/25 ≤ u) (hb : 13/30 ≤ v) :
    1 < 4*u+v-2 := by
  linarith

theorem share_ratio (E : ℚ) (he : 5 ≤ E) :
    16*(E-1)/(25*(E+1)) < 4/5-22/(15*E) := by
  have h : 0 < E := by linarith
  have h' : 0 < E+1 := by linarith
  field_simp
  nlinarith [mul_nonneg (show 0 ≤ E-5 by linarith)
    (show 0 ≤ E-5 by linarith)]

theorem product_index (n v E F g : ℤ) (h : g ≤ F) :
    v*(E-1)+(n-E)*(F-1) ≤ v*(E-1)+n*(F-1)-(E*F-E-F+g) := by
  linarith

theorem pair_genus (a b s d : ℚ)
    (ha : 1+d ≤ a) (hb : 1 ≤ b) (hs : s < 2/5) :
    3/5 < -1-d+a+(1-s)*b := by
  nlinarith [mul_le_mul_of_nonneg_left hb (show 0 ≤ 1-s by linarith)]

end QuotientGenus


section RootMotion

variable {I J K : Type*} [Field K]

theorem contour_cancel (a b p q i u v : ℤ) (he : a*q-b*p=i) :
    q*(b*u-a*v)=b*(q*u-p*v)-i*v := by
  rw [← he]
  ring

theorem small_integer (q x : ℤ) (hq : 0 < q)
    (h1 : -q < q*x) (h2 : q*x < q) : x = 0 := by
  by_contra h
  rcases lt_or_gt_of_ne h with h|h
  · have h' : x ≤ -1 := by omega
    nlinarith
  · have h' : 1 ≤ x := by omega
    nlinarith

theorem newton_mass (s : Finset I) (f : I → ℚ) (g : ℚ)
    (hc : (s.card : ℚ) = g) (hg : 0 < g)
    (h : ∀ i ∈ s, 2*g*f i ≤ 1 + (∑ j ∈ s, f j) - f i) :
    (∑ j ∈ s, f j) < 1 := by
  have ht := Finset.sum_le_sum h
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul,
    hc] at ht
  by_contra! hn
  nlinarith [mul_le_mul_of_nonneg_left hn hg.le]

theorem fourier_motion (S : Finset I) (T : Finset J)
    (u v : I → K) (w : J → K) (M : I → J → K) (D : K)
    (hm : ∀ i ∈ S, D*v i = ∑ k ∈ T, w k * M i k)
    (hz : ∑ i ∈ S, u i*v i = 0) :
    (∑ k ∈ T, w k * (∑ i ∈ S, u i * M i k)) = 0 := by
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  calc
    _ = ∑ i ∈ S, D * (u i * v i) := by
      refine Finset.sum_congr rfl ?_
      intro i hi
      calc
        _ = u i * (∑ k ∈ T, w k * M i k) := by
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl (fun k _ => by ring)
        _ = D * (u i * v i) := by rw [← hm i hi]; ring
    _ = 0 := by rw [← Finset.mul_sum,hz,mul_zero]

theorem bit_grid (A : I → J → ℤ) (i₀ : I) (j₀ : J)
    (hb : ∀ i j, 0 ≤ A i j ∧ A i j ≤ 1)
    (ha : ∀ i j, A i j = A i j₀ + A i₀ j - A i₀ j₀) :
    (∀ i j, A i j = A i₀ j) ∨ (∀ i j, A i j = A i j₀) := by
  by_cases h : ∀ i, A i j₀ = A i₀ j₀
  · left
    intro i j
    linarith [ha i j,h i]
  · right
    push Not at h
    obtain ⟨k,hk⟩ := h
    intro i j
    have e := ha k j
    have a := hb k j
    have b := hb k j₀
    have c := hb i₀ j
    have d := hb i₀ j₀
    have f := ha i j
    omega

theorem pair_weight (k D : K) (hk : k ≠ 0) (hd : D-k ≠ 0) :
    1/k + 1/(D-k) = D/(k*(D-k)) := by
  field_simp
  ring

theorem weight_collision (D x y : K)
    (h : x*(D-x) = y*(D-y)) : x=y ∨ x+y=D := by
  have h0 : (x-y)*(x+y-D) = 0 := by linear_combination -h
  rcases mul_eq_zero.mp h0 with h1|h1
  · exact Or.inl (sub_eq_zero.mp h1)
  · exact Or.inr (sub_eq_zero.mp h1)

end RootMotion


section FixedOrbits

variable {V : Type*} [AddCommGroup V]

def orbitSum (u : V →+ V) (v : V) : ℕ → V
  | 0 => 0
  | n+1 => u (orbitSum u v n) + v

theorem orbit_telescope (u : V →+ V) (v : V) (n : ℕ) :
    u (orbitSum u v n) - orbitSum u v n = (⇑u)^[n] v - v := by
  induction n with
  | zero => simp [orbitSum]
  | succ n h =>
    rw [orbitSum,Function.iterate_succ_apply']
    have he := congrArg u h
    rw [map_sub,map_sub] at he
    rw [map_add,add_sub_add_comm,he]
    abel

theorem fixed_translate (u : V →+ V) (v : V) (n : ℕ) (x : V) (hx : u x = x) :
    u (orbitSum u v n + x) - (orbitSum u v n + x) = (⇑u)^[n] v - v := by
  rw [map_add,hx,add_sub_add_right_eq_sub,orbit_telescope]

theorem additive_bound [Finite V] (u : V →+ V) (v : V) (D : ℕ)
    (ho : Function.Injective (fun n : Fin D => (⇑u)^[n.val] v)) :
    D * Nat.card {x : V // u x = x} ≤ Nat.card V := by
  let F : Fin D × {x : V // u x = x} → V :=
    fun z => orbitSum u v z.1.val + z.2.val
  have hi : Function.Injective F := by
    rintro ⟨i,x⟩ ⟨j,y⟩ h
    change orbitSum u v i.val + x.val = orbitSum u v j.val + y.val at h
    have e := congrArg (fun z => u z - z) h
    rw [fixed_translate u v i.val x.val x.property,
        fixed_translate u v j.val y.val y.property] at e
    have a : i = j := ho (sub_left_inj.mp e)
    subst j
    have b : x = y := Subtype.ext (add_left_cancel h)
    rw [b]
  simpa only [Nat.card_prod,Nat.card_fin] using Nat.card_le_card_of_injective F hi

theorem disjoint_images {I X Y : Type*} [Finite X]
    (f : I → Y → X) (hf : ∀ i, Function.Injective (f i))
    (hd : ∀ i j, i ≠ j → ∀ x y, f i x ≠ f j y) :
    Nat.card I * Nat.card Y ≤ Nat.card X := by
  have hi : Function.Injective (fun z : I × Y => f z.1 z.2) := by
    rintro ⟨i,x⟩ ⟨j,y⟩ h
    change f i x = f j y at h
    have a : i = j := by
      by_contra hc
      exact hd i j hc x y h
    subst j
    rw [hf i h]
  simpa only [Nat.card_prod] using Nat.card_le_card_of_injective _ hi

end FixedOrbits

#print axioms second_jet
#print axioms first_jet
#print axioms origin_delta
#print axioms finite_origin
#print axioms missing_origin
#print axioms fixed_nonzero
#print axioms implicit_eq
#print axioms integral_element
#print axioms chart_inverse
#print axioms polar_formula
#print axioms vertical_jac
#print axioms diagonal_polar
#print axioms shifted_slope
#print axioms root_critical
#print axioms axis_difference
#print axioms branch_difference
#print axioms split_difference
#print axioms vertex_min
#print axioms cross_min
#print axioms axis_bound
#print axioms near_count
#print axioms branch_constant
#print axioms delta_deduction
#print axioms carry
#print axioms carry_remainder
#print axioms integral_carry
#print axioms all_indices
#print axioms degree_shift
#print axioms ordinary_bound
#print axioms sixth_germ
#print axioms sixth_graph
#print axioms perfect_meet
#print axioms perfect_family
#print axioms restricted_distinct
#print axioms coordinate_lift
#print axioms independent_images
#print axioms binary_cost
#print axioms binary_linear
#print axioms odd_cost
#print axioms ternary_cost
#print axioms ternary_linear
#print axioms threshold_linear
#print axioms product_two
#print axioms product_next
#print axioms extra_cost
#print axioms subset_ratio
#print axioms fixed_recursion
#print axioms fixed_increase
#print axioms extra_depth
#print axioms subset_genus
#print axioms partition_genus
#print axioms boundary_genus
#print axioms conjugate_genus
#print axioms share_ratio
#print axioms product_index
#print axioms pair_genus
#print axioms contour_cancel
#print axioms small_integer
#print axioms newton_mass
#print axioms fourier_motion
#print axioms bit_grid
#print axioms pair_weight
#print axioms weight_collision
#print axioms orbit_telescope
#print axioms fixed_translate
#print axioms additive_bound
#print axioms disjoint_images

end AffineSections

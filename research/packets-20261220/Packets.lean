import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
open Finset
namespace Packets

section Outer

-- The cap on the first slope and the exact cost of later slope changes.
theorem defect_increment (y μ m t a b : ℚ) :
    y + μ*(a-t) + m*(b-a) = y + μ*(b-t) - (μ-m)*(b-a) := by ring

theorem defect_nonneg {ι : Type*} (t : Finset ι) (drop left : ι → ℚ)
    (hd : ∀ i ∈ t, 0 ≤ drop i) (hl : ∀ i ∈ t, 0 ≤ left i) :
    0 ≤ ∑ i ∈ t, drop i * left i :=
  Finset.sum_nonneg fun i hi => mul_nonneg (hd i hi) (hl i hi)

theorem cap_cost {B C μ Z W θ L : ℚ} (hz : 0 < Z) (hl : 0 ≤ L)
    (hm : μ ≤ B-C) (hw : W = θ + μ*Z - L) :
    0 ≤ (B-C-μ)*Z + L ∧ W = θ + (B-C)*Z - ((B-C-μ)*Z + L) := by
  constructor
  · exact add_nonneg (mul_nonneg (by linarith) hz.le) hl
  · linarith

theorem cap_equal {B C μ Z L : ℚ} (hz : 0 < Z) (hl : 0 ≤ L)
    (hm : μ ≤ B-C) (he : (B-C-μ)*Z + L = 0) :
    μ = B-C ∧ L = 0 := by
  have eq : (B-C-μ)*Z = 0 := by
    linarith [mul_nonneg (show 0 ≤ B-C-μ by linarith) hz.le]
  have : B-C-μ = 0 := (mul_eq_zero.mp eq).resolve_right hz.ne'
  constructor <;> linarith

theorem width_pair {S B C A Z θ k W D : ℚ}
    (h : W = θ+(B-C)*Z-D)
    (h₁ : C*(k+S*θ+Z) ≤ W) (h₂ : B*(k+S*θ+Z)-A*k ≤ W) :
    C*k+(S*C-1)*θ+D ≤ (B-2*C)*Z ∧
    (S*B-1)*θ+C*Z+D ≤ (A-B)*k := by
  constructor <;> linarith

theorem combined_loss {S B C Δ Z θ k D : ℚ}
    (hc : 0 ≤ C) (hb : 2*C ≤ B)
    (h₁ : C*k+(S*C-1)*θ+D ≤ (B-2*C)*Z)
    (h₂ : (S*B-1)*θ+C*Z+D ≤ Δ*k) :
    (B-C)*((S*(B-C)-1)*θ+D) ≤ (Δ*(B-2*C)-C^2)*k := by
  have v := mul_le_mul_of_nonneg_left h₁ hc
  have u := mul_le_mul_of_nonneg_left h₂ (show 0 ≤ B-2*C by linarith)
  linarith

theorem endpoint_pair {p q N r k β r₁ d m : ℚ} (hp : 0 < p)
    (hr : 0 < r) (h : k = d*r) (b : β = q*r₁*r) :
    (N*p*m)*(k/r)/p = d*N*m ∧ (N*p*m)*(β/r) = p*q*m*(N*r₁) := by
  rw [h,b]
  constructor <;> field_simp

theorem state_drop (m a g D T : ℚ) :
    m*D-T-g*(a*D-T) = (m-g*a)*D+(g-1)*T := by ring

theorem strict_step {m a g D T : ℚ} (hd : 0 < D) (ht : 0 < T)
    (ha : a < m) (hg : 1 ≤ g) (hm : g*a ≤ m) :
    g*(a*D-T) < m*D-T := by
  rcases hg.eq_or_lt with h | h
  · rw [← h, one_mul]
    linarith [mul_lt_mul_of_pos_right ha hd]
  · linarith [mul_le_mul_of_nonneg_right hm hd.le, mul_lt_mul_of_pos_right h ht]

end Outer

section Recursion

def step (r k P Q : ℤ) : ℤ × ℤ :=
  (P+k*(r*P-Q), Q+k*r*(r*P-Q))

theorem fixed_difference (r k P Q : ℤ) :
    r*(step r k P Q).1-(step r k P Q).2 = r*P-Q := by
  unfold step
  dsimp
  ring

theorem inverse_step (r k P Q : ℤ) :
    step r (-k) (step r k P Q).1 (step r k P Q).2 = (P,Q) := by
  unfold step
  apply Prod.ext <;> dsimp <;> ring

theorem determinant (r k : ℤ) :
    (1+k*r)*(1-k*r)+k^2*r^2 = 1 := by ring

theorem next_difference (r s k P Q : ℤ) :
    s*(step r k P Q).1-(step r k P Q).2 =
      r*P-Q+(s-r)*(step r k P Q).1 := by
  linear_combination fixed_difference r k P Q

-- A Bezout certificate is transported at each layer.
theorem preserve_primitive {P Q : ℤ} (r k : ℤ)
    (h : ∃ a b : ℤ, a*P + b*Q = 1) :
    ∃ a b : ℤ, a*(step r k P Q).1+b*(step r k P Q).2=1 := by
  obtain ⟨a,b,h⟩ := h
  refine ⟨a*(1-k*r)-b*k*r^2, a*k+b*(1+k*r), ?_⟩
  unfold step
  dsimp
  linear_combination h

def run : List (ℤ × ℤ) → ℤ × ℤ
  | [] => (1,0)
  | (r,k)::xs => step r k (run xs).1 (run xs).2

theorem primitive_run (xs : List (ℤ × ℤ)) :
    ∃ a b : ℤ, a*(run xs).1 + b*(run xs).2 = 1 := by
  induction xs with
  | nil => exact ⟨1,0,by norm_num [run]⟩
  | cons rk xs ih =>
    rcases rk with ⟨r,k⟩
    exact preserve_primitive r k ih

theorem content {g P Q : ℤ} (h : ∃ a b : ℤ, a*P+b*Q=1) (c : ℤ) :
    c ∣ g*P ∧ c ∣ g*Q ↔ c ∣ g := by
  obtain ⟨a,b,h⟩ := h
  constructor
  · rintro ⟨⟨x,hx⟩,⟨y,hy⟩⟩
    refine ⟨a*x+b*y,?_⟩
    linear_combination a*hx + b*hy - g*h
  · intro w
    exact ⟨dvd_mul_of_dvd_left w P, dvd_mul_of_dvd_left w Q⟩

theorem disk_count (b c u : ℤ) (hc : c ≤ b) (hu : 0 ≤ u)
    (he : 2*c-2*u-b=b) : c=b ∧ u=0 := by omega

theorem degree_count {g j h m r s : ℤ} (hh : h = g*r) (hm : m = g*s)
    (h₂ : 0 < r) (h₃ : 0 < s) (hj : 0 < j) :
    0 < j*r ∧ 0 < j*s ∧ h*(j*s)=m*(j*r) := by
  exact ⟨mul_pos hj h₂, mul_pos hj h₃, by rw [hh,hm]; ring⟩
end Recursion

section Moments

def two (x : ℚ) : ℚ := x*(x-1)

def gamma (M n : ℚ) : ℚ := two (M-n)/two n

theorem nested_inner {M s n : ℚ} (hm : 2 < M) (hs : 1 < s) (hn : 1 < n) :
    (two s / 2 - (s-1)*(n-1)*s/(M-2) + two s * two n/(2*(M-1)*(M-2)))
        * (2*(M-1)*(M-2)) / (two s * two n) = gamma M n := by
  have h1 : 0 < M-1 := by linarith
  have h2 : 0 < M-2 := by linarith
  have h3 : 0 < s-1 := by linarith
  have h4 : 0 < n-1 := by linarith
  have hs' : 0 < s := by linarith
  have hn' : 0 < n := by linarith
  unfold gamma two
  field_simp
  ring

theorem average_groups {M g P : ℚ} (hg : 0 < g) (hp : 1 < P) :
    1+(gamma M P-1)/g = 1+(M-1)*(M-2*P)/(g*P*(P-1)) := by
  have h : 0 < P-1 := by linarith
  have h' : 0 < P := by linarith
  unfold gamma two
  field_simp
  ring

theorem gamma_expansion {n : ℚ} (M : ℚ) (h : 1 < n) :
    gamma M n = 1 + (M-1)*(M-2)/two n - 2*(M-1)/n := by
  have u : 0 < n := by linarith
  have v : 0 < n-1 := by linarith
  unfold gamma two
  field_simp
  ring

theorem gain_groups {M g P : ℚ} (hg : 1 ≤ g) (hp : 1 < P) :
    1+(gamma M P-1)/g - gamma M (g*P) =
      (M-1)*(M-2)*(1/(g*two P)-1/two (g*P)) := by
  have t : 1 < g*P := by nlinarith
  rw [gamma_expansion M hp, gamma_expansion M t]
  simp only [div_eq_mul_inv, mul_inv_rev]
  ring

theorem weighted_diagonal {d s : ℚ} (hd : 0 < d) (hs : 0 < s)
    (I H Δ Ω c : ℚ) :
    (I + (d-1)*(I+H-Δ/s)-c*Ω) / d =
      I-((1/d-1)*(H-Δ/s)+c/d*Ω) := by
  field_simp
  ring

theorem min_entry {b n N : ℚ} (hb : 0 < b) (hn : 0 < N) (h : n ≤ N) :
    b*n*N*(1/(b*N)) = min n N := by
  rw [min_eq_left h]
  field_simp

theorem kernel_entry (C Z v L a b Γ : ℚ) :
    (C*a*b-L)+Γ*((C+v)*a*b-(C*a*b-L))+Z*a*b =
      (C+Z+Γ*v)*a*b+(Γ-1)*L := by ring

theorem high_coefficient {b v d : ℤ} (hv : 1 ≤ v) (hb : v < b) (hd : d ≤ v) :
    b-1 ≤ v*(b-d) := by
  nlinarith [mul_nonneg (show 0 ≤ v-1 by omega) (show 0 ≤ b-v-1 by omega),
             mul_nonneg (show 0 ≤ v by omega) (show 0 ≤ v-d by omega)]

theorem indicator_ones {M k g b x P ℓ A : ℚ} (hx : 0 < x)
    (hp : P = x+1) (hg : 0 < g) :
    k*(M-1)*(M-4) - ((A*b^2+b+(M-1)*(M-2*P)/(g*P*(P-1)))*(g*x)^2
        +(M-1)*(M-2*P)/(g*P*(P-1))*g*ℓ) =
    (M-1)*(k*(M-4)-(g*x^2+ℓ)/(P*x)*(M-2*P))-(A*(g*b)^2+g*(g*b))*x^2 := by
  subst P
  rw [add_sub_cancel_right]
  have h : 0 < x+1 := by linarith
  field_simp
  ring

theorem change_content {g φ h M P k x ℓ : ℚ}
    (hg : 1 ≤ g) (hφ : 0 ≤ φ) (hx : 0 < x) (hp : 0 < P)
    (hm : 1 ≤ M) (hcase : g = 1 ∨ 2*P ≤ M)
    (bound : (h*φ^2+g*φ)*x^2 ≤
      (M-1)*(k*(M-4)-(g*x^2+ℓ)/(P*x)*(M-2*P))) :
    (h*φ^2+φ)*x^2 ≤ (M-1)*(k*(M-4)-(x^2+ℓ)/(P*x)*(M-2*P)) := by
  rcases hcase with hg1 | hs
  · simpa [hg1] using bound
  apply le_trans _ (le_trans bound _)
  · apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
    nlinarith
  · apply mul_le_mul_of_nonneg_left _ (by linarith : 0 ≤ M-1)
    apply sub_le_sub_left
    apply mul_le_mul_of_nonneg_right _ (by linarith : 0 ≤ M-2*P)
    apply div_le_div_of_nonneg_right _ (by positivity : 0 ≤ P*x)
    nlinarith [mul_le_mul_of_nonneg_right hg (sq_nonneg x)]

end Moments

section Bounds

theorem pole_face {W D ξ B l : ℚ} (h : 1 < ξ)
    (hw : 2 ≤ W) (hu : W+(ξ-1)*D ≤ ξ*(B/l)) :
    D ≤ B/l+(B/l-2)/(ξ-1) := by
  rw [← sub_le_iff_le_add', le_div_iff₀ (by linarith : 0 < ξ-1)]
  linarith

theorem layer_coeff {x k L : ℚ} (hx : 0 < x)
    (hl : x ≤ L) (hu : L ≤ k*x) :
    1 ≤ (x^2+L)/((x+1)*x) ∧ (x^2+L)/((x+1)*x) ≤ (x+k)/(x+1) := by
  have h : 0 < x+1 := by linarith
  constructor
  · rw [le_div_iff₀ (by positivity : 0 < (x+1)*x)]
    linarith
  · rw [div_le_div_iff₀ (by positivity : 0 < (x+1)*x) h]
    linarith [mul_le_mul_of_nonneg_right hu h.le]

theorem coarse_bound {k a M x : ℚ}
    (hk : k ≤ 4) (hm : 2 ≤ M) (ha : 1 ≤ a) (hx : a*(x+1) ≤ x+k) :
    k*(M-4)-a*(M-2*(x+1)) ≤ 3*M+2*x-8 := by
  nlinarith [mul_le_mul_of_nonneg_right hk (by linarith : 0 ≤ M-2),
             mul_le_mul_of_nonneg_right ha (by linarith : 0 ≤ M)]

theorem endpoints_positive {k P a : ℚ} (hk : 2 ≤ k) (hp : k < P)
    (ha : 1 ≤ a) : 0 < (k-a)*(2*k)+2*a*P-4*k := by
  nlinarith [mul_pos (by linarith : 0 < a) (by linarith : 0 < P-k),
             mul_nonneg (by linarith : 0 ≤ k) (by linarith : 0 ≤ k-2)]

theorem increasing_product {u v r t : ℚ}
    (hv : u ≤ v) (hu : 1 ≤ u) (hr : 0 ≤ r) (ht : 0 ≤ r*u+t) :
    (u-1)*(r*u+t) ≤ (v-1)*(r*v+t) := by
  exact mul_le_mul (by linarith)
    (by linarith [mul_le_mul_of_nonneg_left hv hr]) ht (by linarith)

theorem real_tail {u v a b c : ℚ}
    (ha : 0 < a) (h : 0 ≤ 2*a*u+b) (hu : 0 < a*u^2+b*u+c) (hv : u ≤ v) :
    0 < a*v^2+b*v+c := by
  linarith [mul_nonneg (sq_nonneg (v-u)) ha.le, mul_nonneg (sub_nonneg.mpr hv) h]

theorem finite_difference {a b c u : ℤ} (n : ℕ)
    (h0 : 0 < a*u^2+b*u+c)
    (h1 : a*u^2+b*u+c < a*(u+1)^2+b*(u+1)+c)
    (h2 : 2*(a*(u+1)^2+b*(u+1)+c) < a*u^2+b*u+c+(a*(u+2)^2+b*(u+2)+c)) :
    0 < a*(u+n)^2+b*(u+n)+c := by
  have ha : 0 < a := by linarith
  have d : 0 < a*(2*u+1)+b := by linarith
  have wn : 0 ≤ (n:ℤ)*(n-1:ℤ) := by
    by_cases z : n=0
    · simp [z]
    · exact mul_nonneg (by omega) (by omega)
  linarith [mul_nonneg ha.le wn, mul_nonneg (show 0 ≤ (n:ℤ) by omega) d.le]

theorem content_step (Q P a b w : ℤ)
    (h : a*(P*b)=Q*b-1) (hw : w ∣ b) : w ∣ 1 := by
  rw [show (1:ℤ) = Q*b-a*(P*b) by linarith]
  exact dvd_sub (dvd_mul_of_dvd_right hw Q)
    (dvd_mul_of_dvd_right (dvd_mul_of_dvd_right hw P) a)

end Bounds

#print axioms defect_increment
#print axioms defect_nonneg
#print axioms cap_cost
#print axioms cap_equal
#print axioms width_pair
#print axioms combined_loss
#print axioms endpoint_pair
#print axioms state_drop
#print axioms strict_step
#print axioms fixed_difference
#print axioms inverse_step
#print axioms determinant
#print axioms next_difference
#print axioms preserve_primitive
#print axioms primitive_run
#print axioms content
#print axioms disk_count
#print axioms degree_count
#print axioms nested_inner
#print axioms average_groups
#print axioms gamma_expansion
#print axioms gain_groups
#print axioms weighted_diagonal
#print axioms min_entry
#print axioms kernel_entry
#print axioms high_coefficient
#print axioms indicator_ones
#print axioms change_content
#print axioms pole_face
#print axioms layer_coeff
#print axioms coarse_bound
#print axioms endpoints_positive
#print axioms increasing_product
#print axioms real_tail
#print axioms finite_difference
#print axioms content_step

end Packets

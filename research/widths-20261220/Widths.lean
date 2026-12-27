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
namespace Widths

section StrictDrop

theorem pole_at_zero (W J₀ f j μ h : ℤ)
    (hf : 0 < f) (hz : f*J₀ = W+j*μ)
    (he : j*μ = W*h) (hr : f ∣ h+1) : W ∣ J₀ := by
  obtain ⟨k, hk⟩ := hr
  refine ⟨k, mul_left_cancel₀ hf.ne' ?_⟩
  linear_combination hz + he + W*hk

theorem pole_zero_bound (W J₀ J f j μ h : ℤ)
    (hf : 0 < f) (hz : f*J₀ = W+j*μ)
    (he : j*μ = W*h) (hr : f ∣ h+1)
    (h₀ : 0 < J₀) (hl : J₀ < J) : W < J := by
  exact lt_of_le_of_lt (Int.le_of_dvd h₀ (pole_at_zero W J₀ f j μ h hf hz he hr)) hl

theorem pole_nonzero_bound (W J f j m μ : ℤ)
    (hf : 0 < f) (hj : 0 < j) (hμ : 0 < μ)
    (hm : f*μ ≤ m) (he : W+j*m = f*J)
    (hw : 0 < W) (hd : W ∣ j*μ) : W < J := by
  have hw' := Int.le_of_dvd (mul_pos hj hμ) hd
  have hm' := mul_le_mul_of_nonneg_left hm hj.le
  apply lt_of_mul_lt_mul_left _ hf.le
  calc
    f*W ≤ f*(j*μ) := mul_le_mul_of_nonneg_left hw' hf.le
    _ = j*(f*μ) := by ring
    _ < f*J := by omega

theorem no_split_multiple (W J f j m : ℤ)
    (he : W+j*m = f*J) (hw : 0 < W) (hl : W < J) : ¬ J ∣ j*m := by
  intro hd
  have ht : J ∣ W := by
    rw [show W = f*J-j*m by omega]
    exact dvd_sub (dvd_mul_left J f) hd
  have := Int.le_of_dvd hw ht
  omega

theorem no_split_state (W J f j m : ℤ)
    (he : W+j*m = f*J) (hw : 0 < W) (hl : W < J) : ¬ J ∣ m := by
  intro hd
  exact no_split_multiple W J f j m he hw hl (dvd_mul_of_dvd_right hd j)

theorem split_window (W J f j m : ℤ)
    (he : W+j*m = f*J) (hw : 0 < W) (hl : W < J) :
    (f-1)*J < j*m ∧ j*m < f*J := by
  rw [sub_mul, one_mul]
  omega

theorem no_split_end (e G L : ℕ) (hl : 0 < L)
    (hc : e.Coprime G) (hd : e*L ∣ G*L) : e = 1 := by
  have ht : e ∣ G := (mul_dvd_mul_iff_right hl.ne').mp hd
  exact (Nat.gcd_eq_left ht).symm.trans hc

theorem rectangle_obstruction (A B : ℤ)
    (h : ¬ (A-B) ∣ B) : ¬ (A-B) ∣ A := by
  intro h'
  exact h (by simpa using dvd_sub h' (dvd_refl (A-B)))

theorem low_root_obstruction (B A : ℤ)
    (h : ¬ (B-A) ∣ A) : ¬ (B-A) ∣ B := rectangle_obstruction B A h

theorem orbit_transfer (W f j μ L : ℤ)
    (h : f*L = W-j*μ) (hf : 0 < f)
    (h' : j*μ < W) : 0 < L := by
  exact pos_of_mul_pos_right (show 0 < f*L by omega) hf.le

theorem no_second_width (m L x S : ℚ)
    (hm : 0 ≤ m) (hL : 0 < L) (hx : 0 ≤ x) (hS : 1 ≤ S) :
    x*m < S*(m*x+L) := by
  have h₁ := mul_nonneg hm hx
  have h₂ := mul_le_mul_of_nonneg_right hS (show 0 ≤ m*x+L by linarith)
  linarith

end StrictDrop

section Surfaces

theorem full_rotation_factor (p L m : ℕ) :
    Nat.gcd (p*L) (p*m) = p*Nat.gcd L m := Nat.gcd_mul_left p L m

theorem common_fold (L m u v e f : ℕ)
    (hm : m = u*e+v*f) :
    Nat.gcd (Nat.gcd L e) f ∣ Nat.gcd L m := by
  rw [hm]
  apply Nat.dvd_gcd
  · exact dvd_trans (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_left _ _)
  · apply dvd_add
    · exact dvd_mul_of_dvd_right (dvd_trans (Nat.gcd_dvd_left _ _)
        (Nat.gcd_dvd_right _ _)) u
    · exact dvd_mul_of_dvd_right (Nat.gcd_dvd_right _ _) v

theorem pole_cancel (N h z v : ℚ) (hN : 0 < N)
    (he : N*v+h*z = 0) : v = -h*z/N := by
  rw [eq_div_iff hN.ne']
  linarith

theorem local_genus (β ϕ L E g : ℤ)
    (h : β*(2-2*g)-ϕ=L-E) : 2*β*g = 2*β-ϕ-L+E := by linarith

theorem genus_necessary (β ϕ L E g : ℤ) (hb : 0 < β) (hg : 0 ≤ g)
    (h : 2*β*g = 2*β-ϕ-L+E) :
    L+ϕ-2*β ≤ E ∧ 2*β ∣ E-L-ϕ := by
  have hm := mul_nonneg (show 0 ≤ 2*β by omega) hg
  constructor
  · omega
  · exact ⟨g-1, by linarith⟩

theorem circle_winding (B d F : ℚ) (hb : 0 < B) (hf : 0 < F) :
    B/F*(d/B) = d/F := by field_simp

theorem circle_multiplicity (d F β : ℚ) (hf : 0 < F) (hb : 0 < β) :
    F/β*(d/F) = d/β := by field_simp

theorem all_holes {ι : Type*} (s : Finset ι) (d F : ι → ℚ) (β : ℚ)
    (hf : ∀ i ∈ s, 0 < F i) (hb : 0 < β) :
    ∑ i ∈ s, F i/β*(d i/F i) = (∑ i ∈ s, d i)/β := by
  rw [div_eq_mul_inv, Finset.sum_mul]
  simp_rw [← div_eq_mul_inv]
  exact sum_congr rfl fun i hi => circle_multiplicity _ _ _ (hf i hi) hb

theorem low_original {ι : Type*} (s : Finset ι) (l b : ι → ℤ) (β L c : ℤ)
    (he : c = L - ∑ i ∈ s, b i * l i) (hd : β ∣ L)
    (hl : ∀ i ∈ s, β ∣ l i) : β ∣ c := by
  rw [he]
  exact dvd_sub hd (Finset.dvd_sum fun i hi => dvd_mul_of_dvd_right (hl i hi) _)

theorem degree_coverage (a b c d : ℤ)
    (ha : a ≤ b) (hb : b ≤ c) (hc : c ≤ d) (he : a = d) : b = c := by omega

theorem congruence_induction (x y z n : ℤ)
    (h : n ∣ x-y) (h' : n ∣ y-z) : n ∣ x-z := by
  simpa using dvd_add h h'

end Surfaces

section LaterType

theorem divisor_index (Q P δ i j : ℤ) (h : Q+P-1 = i)
    (he : Q*δ = i*j) : Q+P-1 ∣ Q*δ := ⟨j, by rw [h, he]⟩

theorem even_step (δ : ℤ) (h : 4 ∣ 2*δ ∨ 4 ∣ 3*δ) : 2 ∣ δ := by omega

theorem at_most_seven (e S b : ℤ) (he : e ≤ 7) (hs : 5 ≤ S)
    (hb : 0 < b) (h : S*b ≤ e) : b = 1 := by
  have := mul_le_mul_of_nonneg_right hs hb.le
  omega

theorem only_small_sum (Q P : ℕ)
    (hq : 2 ≤ Q) (hp : Q < P) (hs : P + Q < 7)
    (hc : Q.Coprime P) : Q = 2 ∧ P = 3 := by
  have : Q = 2 := by omega
  subst Q
  have ht : P = 3 ∨ P = 4 := by omega
  rcases ht with rfl | rfl
  · exact ⟨rfl,rfl⟩
  · contradiction

theorem no_zero_six (s : ℤ) (hs : 0 ≤ s)
    (h : 0 < s → 5*s-1 ≤ 2*s) : s = 0 := by omega

theorem one_zero_seven (s δ g : ℤ) (hs : 0 ≤ s)
    (h : 0 < s → 5*s-1 ≤ 4*s)
    (hδ : δ = 2*g-7*s+1) (he : 2 ∣ δ) :
    s = 1 ∧ δ = 2*g-6 := by omega

theorem six_multiplicity (g δ m : ℕ)
    (h : δ = g+1) (hm : m ∣ g) (hn : m ∣ δ) : m = 1 := by
  apply Nat.eq_one_of_dvd_one
  rw [show 1 = δ-g by omega]
  exact Nat.dvd_sub hn hm

theorem six_characteristic (g δ n : ℤ) (hδ : δ = g+1)
    (hn : n-3*g = δ) (he : 2 ∣ δ) : 2 ∣ g+1 ∧ n = 4*g+1 := by omega

theorem primitive_index (g : ℕ) : g.Coprime (4*g+1) := by
  simp [Nat.coprime_iff_gcd_eq_one]

theorem seven_multiplicity (g δ m : ℤ)
    (he : δ = 2*g-6) (hg : m ∣ g) (hd : m ∣ δ) : m ∣ 6 := by
  rw [show (6:ℤ) = 2*g-δ by omega]
  exact dvd_sub (dvd_mul_of_dvd_right hg 2) hd

theorem weighted_column (k g N A j i s t : ℤ)
    (hN : N = 2*g+k) (hi : A+i = 2*s)
    (ht : t = (5-A)*g+j*k-i*(k+g)) :
    t+s*N = 5*g+(j+s-i)*k := by
  linear_combination ht + s*hN - g*hi

theorem residual_inverse (N : ℚ) (hn : 0 < N) :
    (-1/N)*(-N) = 1 ∧ (-1/N)*(2*N) + (-2/(3*N))*(-3*N) = 0 := by
  constructor
  · field_simp
  · field_simp
    ring

theorem sparse_minor (k N : ℤ) (hN : N = 5*k-2) :
    let d₂ := 4*(4*k-1)*(15*N^2) - 5*N*(40*k*N)
    let d₃ := d₂*(80*k*N) - (8*k*(9*k-2))*(4*(4*k-1)*(3*N^3)-5*N*(12*N^2))
    let d₄ := d₃*(40*k*N) - d₂*(32*k*(5*k-1))*(5*N^2)
    d₄*(15*N^3) - (60*(k+1)*N^2)*(d₃*(10*N^2)-d₂*(40*k*N)*(5*N^2))
      = 19200*k*(2*k-3)*N^7*(54*k-47) := by
  subst N
  dsimp
  ring

theorem sparse_positive (k : ℤ) (hk : 2 ≤ k) :
    0 < 19200*k*(2*k-3)*(5*k-2)^7*(54*k-47) := by
  have h₁ : 0 < 2*k-3 := by omega
  have h₂ : 0 < 5*k-2 := by omega
  have h₃ : 0 < 54*k-47 := by omega
  positivity

end LaterType

section PolynomialReduction

theorem two_classes (Q g N A : ℤ)
    (hQ : 2 ≤ Q) (hg : 0 < g) (hN : Q*g < N)
    (h : N ∣ A*g+1) (h' : N ∣ (A-1)*g+1) : False := by
  have h₀ : N ∣ g := by
    have ha := dvd_sub h h'
    rwa [show A*g+1-((A-1)*g+1) = g by ring] at ha
  have := Int.le_of_dvd hg h₀
  have := mul_le_mul_of_nonneg_right hQ hg.le
  omega

theorem higher_weight (N Q g : ℤ)
    (hq : 0 < Q) (hg : 0 < g) (hn : Q*g < N) :
    0 < N-Q*g ∧ N-Q*g < N := by
  have := mul_pos hq hg
  omega

theorem reduction_invariance (N Q i j : ℤ) :
    i*N+j*Q=(i-Q)*N+(j+N)*Q := by ring

theorem primitive_invariance (N Q i j : ℤ) :
    (i-Q+1)*N+(j+1)*Q+((Q-1)*N-Q)=i*N+j*Q := by ring

theorem direct_coefficient (N Q i j : ℚ) (hq : 0 < Q) (hj : 0 ≤ j) :
    (Q*(j+1))⁻¹*(Q*(j+1))=1 ∧
    (Q*(j+1))⁻¹*N*(i-Q+1)=N*(i-Q+1)/(Q*(j+1)) := by
  have : 0 < j+1 := by linarith
  constructor
  · exact inv_mul_cancel₀ (by positivity)
  · ring

theorem dropped_coefficient (N Q i h : ℚ) (hn : 0 < N) (hi : 0 ≤ i) :
    (-1/(N*(i+1)))*(-N*(i+1)) = 1 ∧
    (-1/(N*(i+1)))*(Q*(h-1)*N)+Q*(h-1)/(i+1)=0 := by
  have : 0 < i+1 := by linarith
  constructor
  · field_simp
  · field_simp
    ring

theorem monomial_class (N j : ℚ) (hn : 0 < N) (hj : 0 ≤ j) :
    (1+N/(2*(j+1)))*(2*(j+1)/(2*(j+1)+N))=1 := by
  have : 0 < j+1 := by linarith
  field_simp

theorem shift_offset (A g N i s : ℤ) :
    (A-2*s)*g+i+s*N=A*g+i+s*(N-2*g) := by ring

theorem offset_excluded (N k A g : ℤ)
    (h : N ∣ A*g+1) (hp : 0 < k) (hl : k < N) : ¬ N ∣ A*g+k+1 := by
  intro h'
  have ha := dvd_sub h' h
  rw [show A*g+k+1-(A*g+1)=k by ring] at ha
  have := Int.le_of_dvd hp ha
  omega

theorem higher_index (A g N ν : ℤ)
    (h : A*g+1=ν*N) :
    (A-1)*g+1 = (2*ν-1)*g+ν*(N-2*g) := by linarith

theorem higher_weight_comparison (i j N P g : ℤ)
    (hn : 2*g < N) (hi : i < P) (h : P*N ≤ i*N+2*j) :
    P*g < i*g+j := by
  have h₁ := mul_pos (sub_pos.mpr hi) (sub_pos.mpr hn)
  linarith

theorem parity_order (A g ν N : ℤ) (hg : 0 < g)
    (hν : 2 ≤ ν) (hN : 2*g < N) (h : A*g+1=ν*N) :
    2*ν+1 ≤ A := by
  have hm := mul_le_mul_of_nonneg_left (show 2*g+1 ≤ N by omega) (show 0 ≤ ν by omega)
  by_contra! ha
  have := mul_le_mul_of_nonneg_right (show A ≤ 2*ν by omega) hg.le
  linarith

theorem simple_coefficient (g : ℤ) :
    let b := (g+1)*(2*g+1)*(3*g+1)*(4*g+1)*(5*g+1)
    b - 5*(2*g+1)*(3*g+1)*(4*g+1)*(5*g+1)
      + 10*(g+1)*(3*g+1)*(4*g+1)*(5*g+1)
      - 10*(g+1)*(2*g+1)*(4*g+1)*(5*g+1)
      + 5*(g+1)*(2*g+1)*(3*g+1)*(5*g+1)
      - (g+1)*(2*g+1)*(3*g+1)*(4*g+1)=120*g^5 := by
  dsimp
  ring

end PolynomialReduction

section FixedCosets

theorem overlap_probability (r t T k : ℚ) :
    k*(t*(t-1)/ (r*(r-1)))*(T*(T-1))+
    k*(k-1)*(t*T/r)^2 =
    k*t*(t-1)*T*(T-1)/(r*(r-1))+k*(k-1)*t^2*T^2/r^2 := by
  ring

theorem fixed_coset_mean (l γ Q : ℚ) (hl : 0 < l)
    (h : γ = (Q+(l-1)*1)/l) : Q-1 = l*(γ-1) := by
  rw [h]
  field_simp
  ring

theorem double_hit_count (n L J d g c : ℤ)
    (hn : n = L*c) (hl : L*g = d*J) :
    n*g = c*d*J := by
  rw [hn]
  linear_combination c*hl

theorem layer_hit (n H J L d g c : ℤ) (hJ : 0 < J)
    (hn : n = L*c) (hl : L*g = d*J) (hh : n = J*H) :
    d*c = g*H := by
  have he := double_hit_count n L J d g c hn hl
  apply mul_left_cancel₀ hJ.ne'
  linear_combination -he + g*hh

theorem self_projection (M a : ℚ) (ha : 1 < a) (hm : 2*a ≤ M) :
    1 ≤ (M-a)*(M-a-1)/(a*(a-1)) := by
  have hp : 0 < a*(a-1) := mul_pos (by linarith) (by linarith)
  rw [le_div_iff₀ hp]
  have h := mul_nonneg (show 0 ≤ M-1 by linarith) (show 0 ≤ M-2*a by linarith)
  linarith

theorem slope_comparison (N Q γ : ℚ) (hn : 0 < N) (hq : Q ≤ γ) :
    N*(Q-1) ≤ N*(γ-1) :=
  mul_le_mul_of_nonneg_left (by linarith) hn.le

theorem signed_projection {ι : Type*} (s : Finset ι) (x y : ι → ℚ)
    (h : ∑ i ∈ s, (x i-y i)*y i = 0) :
    ∑ i ∈ s, (y i)^2 ≤ ∑ i ∈ s, (x i)^2 := by
  have h' : (∑ i ∈ s, (x i)^2) =
      (∑ i ∈ s, (y i)^2) + (∑ i ∈ s, (x i-y i)^2)
         + 2*(∑ i ∈ s, (x i-y i)*y i) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [h', h, mul_zero, add_zero]
  exact le_add_of_nonneg_right (Finset.sum_nonneg fun i _ => sq_nonneg _)

end FixedCosets

section CyclicPaths

/-- Integer lifts of shifts of a common circular ordering. -/
inductive Walk (S : Set ℤ) : ℤ → Prop
| zero : Walk S 0
| single (a : ℤ) (ha : a ∈ S) : Walk S a
| plus {a b : ℤ} (ha : Walk S a) (hb : Walk S b) : Walk S (a+b)
| inv {a : ℤ} (ha : Walk S a) : Walk S (-a)

theorem walk_nat {S : Set ℤ} {a : ℤ} (h : Walk S a) (n : ℕ) :
    Walk S (a*n) := by
  induction n with
  | zero => simpa using (Walk.zero (S := S))
  | succ n ih =>
    rw [Nat.cast_succ, mul_add, mul_one]
    exact Walk.plus ih h

theorem walk_int {S : Set ℤ} {a : ℤ} (h : Walk S a) (n : ℤ) :
    Walk S (a*n) := by
  cases n with
  | ofNat n => exact walk_nat h n
  | negSucc n =>
    rw [show Int.negSucc n = -((n+1 : ℕ) : ℤ) by omega, mul_neg]
    exact Walk.inv (walk_nat h (n+1))

theorem walk_gcd {S : Set ℤ} {a b : ℤ} (ha : Walk S a) (hb : Walk S b) :
    Walk S (Int.gcd a b) := by
  rw [Int.gcd_eq_gcd_ab]
  exact Walk.plus (walk_int ha _) (walk_int hb _)

theorem walk_dvd {S : Set ℤ} {a d : ℤ} (h : Walk S a)
    (hd : ∀ j ∈ S, d ∣ j) : d ∣ a := by
  induction h with
  | zero => exact dvd_zero d
  | single a ha => exact hd a ha
  | plus _ _ ih ih' => exact dvd_add ih ih'
  | inv _ ih => exact dvd_neg.mpr ih

theorem walk_equivalence {S : Set ℤ} {a b d : ℤ}
    (hs : Walk S d) (hd : ∀ j ∈ S, d ∣ j) :
    Walk S (a-b) ↔ d ∣ (a-b) := by
  constructor
  · exact fun h => walk_dvd h hd
  · rintro ⟨v,hv⟩
    rw [hv]
    exact walk_int hs v

theorem walk_fold {S : Set ℤ} (A : List ℤ)
    (ha : ∀ v ∈ A, v ∈ S) :
    Walk S (A.foldr (fun u d => (Int.gcd u d : ℤ)) 0) := by
  induction A with
  | nil => exact Walk.zero
  | cons a R ih =>
    have h : Walk S a := Walk.single a (ha a (by simp))
    exact walk_gcd h (ih (fun v hv => ha v (by simp [hv])))

end CyclicPaths

section Pencil

theorem vector_decomposition (p q a b c d : ℚ) (h : a*p+b*q=1) :
    (p*c+q*d)*a-(a*d-b*c)*q=c ∧
    (p*c+q*d)*b+(a*d-b*c)*p=d := by
  constructor
  · linear_combination c*h
  · linear_combination d*h

theorem connection_bracket (a b p q ax bx ay by' xx xy yy : ℚ)
    (hx : ax*p+a*xx+bx*q+b*xy=0) (hy : ay*p+a*xy+by'*q+b*yy=0) :
    -a*xy-b*yy+q*ax-p*ay = (ax+by')*q ∧
    a*xx+b*xy+q*bx-p*by' = -(ax+by')*p := by
  constructor
  · linear_combination -hy
  · linear_combination hx

theorem discriminant_exponent (n : ℤ) :
    (n-1)*(n-2)+n=(n-1)^2+1 := by ring

theorem lagrange_bound (n a d B : ℤ)
    (h : 2*B = (n-1)*(n-2)) (h' : d ≤ B+1+n-1-a+B) :
    d+a ≤ (n-1)^2+1 := by linarith

theorem one_power (n j r : ℕ) (hn : 2 ≤ n) (hj : j < n) (hr : r < n) :
    r+j < n+n-1 := by omega

theorem affine_degree_after_step (n j : ℕ) (hn : 2 ≤ n)
    (hj : j ≤ 2*n-2) : j-n < n := by omega

theorem pencil_count (n H : ℤ) :
    2*(n*(H+1)-1)-n*(n-1) = 2*n*H + 3*n - n^2 - 2 := by ring

open Polynomial in
theorem pencil_minor_zero {K : Type*} [Field K] (f : K[X])
    (s : Finset K) (k : ℕ) (hd : f.natDegree ≤ k) (hk : k < s.card)
    (h : ∀ x ∈ s, f.eval x = 0) : f = 0 := by
  classical
  by_contra hne
  have hs : s ⊆ f.roots.toFinset := by
    intro x hx
    exact Multiset.mem_toFinset.mpr ((mem_roots hne).mpr (h x hx))
  have h₀ := Finset.card_le_card hs
  have h₁ := Multiset.toFinset_card_le f.roots
  have h₂ := Polynomial.card_roots' f
  omega

theorem two_constants (c r s : ℚ) (h₀ : c + 0*r = 1) (h₁ : c + 0*s = 0) :
    False := by linarith

theorem fiber_factor (U f v w : ℚ) (h : U ≠ 0) (he : U*v=f*w) :
    v = (f/U)*w := by
  field_simp
  linarith

theorem reducible_example (x y : ℚ) :
    (-x^2)*y+(1+2*x*y)*x=x+x^2*y ∧
    (-x^2)*(2*y^2)+(1+2*x*y)*(1+4*x*y)-1=6*y*(x+x^2*y) := by
  constructor <;> ring

end Pencil

section Recurrence

theorem highest_degree (n k d : ℕ) (hn : 0 < n)
    (hk : 0 < k) (hd : 0 < d) (hl : d < n) :
    n < n*k+d ∧ ¬ n ∣ n*k+d ∧ ¬ n*k+d ∣ n := by
  have he := Nat.mul_le_mul_left n (show 1 ≤ k by omega)
  have ht : n < n*k+d := by omega
  refine ⟨ht, ?_, ?_⟩
  · intro h
    have ha := Nat.dvd_sub h (dvd_mul_right n k)
    rw [Nat.add_sub_cancel_left] at ha
    have := Nat.le_of_dvd hd ha
    omega
  · intro h
    have := Nat.le_of_dvd hn h
    omega

theorem highest_bound (n k R d : ℕ)
    (hk : k < R) (hl : d < n) :
    n*k+d < n*R := by
  have ht := Nat.mul_le_mul_left n (show k+1 ≤ R by omega)
  rw [mul_add,mul_one] at ht
  omega

theorem telescope (v : ℕ → ℚ) (Z : ℚ) (n : ℕ) :
    (∑ j ∈ range n, Z^j*(v j - Z*v (j+1))) = v 0-Z^n*v n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, pow_succ]
    ring

theorem pencil_zero_step (r : ℕ → ℚ) (Z : ℚ) (n : ℕ)
    (h : r n = 0) :
    (∑ j ∈ range n, Z^j*(r j - Z*r (j+1))) = r 0 := by
  rw [telescope, h, mul_zero, sub_zero]

theorem tail_dependence (c w : ℕ → ℚ) (n a d : ℕ)
    (ha : a < n) (hc : c a ≠ 0) (hp : ∀ j, j < a → c j = 0)
    (hn : w (a+d) ≠ 0) (he : ∀ j, a+d < j → w j = 0)
    (hr : w (n+d) = ∑ j ∈ range n, c j * w (j+d)) : False := by
  have hs : (∑ j ∈ range n, c j * w (j+d)) = c a * w (a+d) := by
    apply Finset.sum_eq_single_of_mem a (mem_range.mpr ha)
    intro j _ hj
    rcases lt_or_gt_of_ne hj with h | h
    · rw [hp j h, zero_mul]
    · rw [he (j+d) (by omega), mul_zero]
  rw [hs, he (n+d) (by omega)] at hr
  exact mul_ne_zero hc hn hr.symm

end Recurrence

#print axioms pole_at_zero
#print axioms pole_zero_bound
#print axioms pole_nonzero_bound
#print axioms no_split_multiple
#print axioms no_split_state
#print axioms split_window
#print axioms no_split_end
#print axioms rectangle_obstruction
#print axioms low_root_obstruction
#print axioms orbit_transfer
#print axioms no_second_width
#print axioms full_rotation_factor
#print axioms common_fold
#print axioms pole_cancel
#print axioms local_genus
#print axioms genus_necessary
#print axioms circle_winding
#print axioms circle_multiplicity
#print axioms all_holes
#print axioms low_original
#print axioms degree_coverage
#print axioms congruence_induction
#print axioms divisor_index
#print axioms even_step
#print axioms at_most_seven
#print axioms only_small_sum
#print axioms no_zero_six
#print axioms one_zero_seven
#print axioms six_multiplicity
#print axioms six_characteristic
#print axioms primitive_index
#print axioms seven_multiplicity
#print axioms weighted_column
#print axioms residual_inverse
#print axioms sparse_minor
#print axioms sparse_positive
#print axioms two_classes
#print axioms higher_weight
#print axioms reduction_invariance
#print axioms primitive_invariance
#print axioms direct_coefficient
#print axioms dropped_coefficient
#print axioms monomial_class
#print axioms shift_offset
#print axioms offset_excluded
#print axioms higher_index
#print axioms higher_weight_comparison
#print axioms parity_order
#print axioms simple_coefficient
#print axioms overlap_probability
#print axioms fixed_coset_mean
#print axioms double_hit_count
#print axioms layer_hit
#print axioms self_projection
#print axioms slope_comparison
#print axioms signed_projection
#print axioms walk_nat
#print axioms walk_int
#print axioms walk_gcd
#print axioms walk_dvd
#print axioms walk_equivalence
#print axioms walk_fold
#print axioms vector_decomposition
#print axioms connection_bracket
#print axioms discriminant_exponent
#print axioms lagrange_bound
#print axioms one_power
#print axioms affine_degree_after_step
#print axioms pencil_count
#print axioms pencil_minor_zero
#print axioms two_constants
#print axioms fiber_factor
#print axioms reducible_example
#print axioms highest_degree
#print axioms highest_bound
#print axioms telescope
#print axioms pencil_zero_step
#print axioms tail_dependence

end Widths

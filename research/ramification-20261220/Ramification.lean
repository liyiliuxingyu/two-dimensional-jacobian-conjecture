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
namespace Ramification

section Axis

-- Two different nontrivial uniform stabilizers exhaust at least b.
theorem one_stabilizer {b j k : ℚ} (hb : 0 < b)
    (hj : 2 ≤ j) (hk : 2 ≤ k)
    (budget : b*(1-1/j) + b*(1-1/k) ≤ b-1) : False := by
  have aux : ∀ z : ℚ, 2 ≤ z → b/2 ≤ b*(1-1/z) := by
    intro z hz
    have hz' : 0 < z := by linarith
    have g : 1/z ≤ (1:ℚ)/2 := by
      rw [div_le_div_iff₀ hz' (by norm_num : (0:ℚ)<2)]
      linarith
    nlinarith [mul_le_mul_of_nonneg_left g hb.le]
  linarith [aux j hj, aux k hk]

theorem only_stabilizer {b j : ℚ} (hj : 0 < j)
    (h : b-1 = b*(1-1/j)) : b=j := by
  field_simp at h
  linarith

-- Residual length from the polar derivative, G381.
theorem residual_length (j k r d q : ℤ)
    (ord : q + (j*k*r-1) = j*k*(2*d+r-1)) :
    q = j*k*(2*d-1)+1 := by linear_combination ord

theorem smooth_branch {j k : ℕ} (hj : 1 ≤ j) (hk : 1 ≤ k)
    (h : j*k ≤ 1) : j = 1 ∧ k = 1 := by
  have h1 : j*1 ≤ j*k := Nat.mul_le_mul_left j hk
  have h2 : 1*k ≤ j*k := Nat.mul_le_mul_right k hj
  simp only [mul_one,one_mul] at h1 h2
  omega

theorem axis_square {e f h δ C T Δ : ℚ}
    (pull : e*C + T = f*(2*δ-h))
    (finite : e*T = 2*e*f*δ-Δ) :
    e^2*C = -(e*f)*h+Δ := by linear_combination e*pull - finite

theorem torus_mu {m μ r n j k : ℚ} (hμ : μ ≠ 0) (hm : m ≠ 0)
    (h : r*n*m*(1-m/μ) = m*(r*n-r-n+1/(j*k))) :
    (r+n-1/(j*k))*μ=m*r*n := by
  apply mul_left_cancel₀ hm
  have hx := congrArg (fun x : ℚ => x*μ) h
  rw [show r*n*m*(1-m/μ)*μ=r*n*m*(μ-m) by field_simp] at hx
  linear_combination hx

theorem torus_rank_one (r e : ℚ) :
    e*r*(r*(e-1)+1) = (r+(r*(e-1)+1)-1)*(r*(e-1)+1) := by ring

theorem torus_rank_zero (r : ℚ) :
    4*r*(r+1)=(r+(r+1)-1)*(2*r+2) := by ring

end Axis

section PositiveWeights

variable {ι : Type*} [Fintype ι]

def energy (Q : ι → ι → ℚ) (x : ι → ℚ) :=
  ∑ i, ∑ j, Q i j * (x i*x j)

def PSD (Q : ι → ι → ℚ) : Prop :=
  ∀ x : ι → ℚ, 0 ≤ energy Q x

theorem shift_energy (Q : ι → ι → ℚ) (x : ι → ℚ) (a : ℚ) :
    energy Q (fun i => x i - a) = energy Q x -
      a * (∑ i, ∑ j, Q i j * x i) - a * (∑ i, ∑ j, Q i j * x j)
      + a^2 * (∑ i, ∑ j, Q i j) := by
  unfold energy
  simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

-- A weighted second-moment inequality including the equality case.
theorem center_energy {Q : ι → ι → ℚ} (pos : PSD Q)
    (symm : ∀ i j, Q i j = Q j i)
    {K : ℚ} (hK : 0 < K) (total : (∑ i, ∑ j, Q i j) = K)
    (x : ι → ℚ) :
    (∑ i, ∑ j, Q i j * x i)^2 ≤ K * energy Q x := by
  let a := ∑ i, ∑ j, Q i j * x i
  have e : (∑ i, ∑ j, Q i j * x j) = a := by
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    rw [symm j i]
  have g := pos (fun i => x i - a/K)
  rw [shift_energy, total, e] at g
  change 0 ≤ energy Q x - a/K*a - a/K*a + (a/K)^2*K at g
  change a^2 ≤ K * energy Q x
  field_simp at g
  linarith

theorem kernel_energy {Q : ι → ι → ℚ} (pos : PSD Q)
    {x : ι → ℚ} (hz : energy Q x = 0)
    (y : ι → ℚ) (symm : ∀ i j, Q i j = Q j i) :
    (∑ i, ∑ j, Q i j * (x i*y j)) = 0 := by
  let a := ∑ i, ∑ j, Q i j * (x i*y j)
  by_contra ha
  have b : (∑ i, ∑ j, Q i j * (x j*y i)) = a := by
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    rw [symm j i]
  let t := -(energy Q y + 1)/(2*a)
  have f : energy Q (fun i => t*x i + y i) =
      t^2 * energy Q x + t * (∑ i, ∑ j, Q i j * (x i*y j)) +
      t * (∑ i, ∑ j, Q i j * (x j*y i)) + energy Q y := by
    unfold energy
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    ring
  have g := pos (fun i => t*x i + y i)
  rw [f, hz, b] at g
  change 0 ≤ t^2 * 0 + t*a + t*a + energy Q y at g
  have ha' : a ≠ 0 := ha
  have c : t*a = -(energy Q y+1)/2 := by
    dsimp only [t]
    field_simp
  rw [c] at g
  linarith

theorem weighted_gram {Q : ι → ι → ℚ} (pos : PSD Q)
    {α : Type*} [Fintype α] (v : ι → α → ℚ) :
    0 ≤ ∑ i, ∑ j, Q i j * ∑ a, v i a * v j a := by
  simp only [Finset.mul_sum]
  have h : (∑ i, ∑ j, ∑ a, Q i j * (v i a * v j a)) =
      ∑ a, energy Q (fun i => v i a) := by
    unfold energy
    conv_lhs =>
      enter [2,i]
      rw [sum_comm]
    rw [sum_comm]
  rw [h]
  exact sum_nonneg fun a _ => pos _

theorem local_lower {K L U m μ : ℚ} (hμ : 0 < μ)
    (C : K*m^2/μ ≤ U) (e : U=m*L) (hm : 0 < m) : K*m ≤ μ*L := by
  rw [e,div_le_iff₀ hμ] at C
  apply le_of_mul_le_mul_left _ hm
  linarith

end PositiveWeights

section Projection

variable {ι α : Type*} [Fintype ι] [Fintype α]

-- Summing the centered inclusion inequalities over every label.
theorem incidence_norm {Q : ι → ι → ℚ} (pos : PSD Q)
    (symm : ∀ i j, Q i j = Q j i)
    {K μ m : ℚ} (hK : 0 < K) (hμ : 0 < μ)
    (total : (∑ i, ∑ j, Q i j) = K)
    (card : (Fintype.card α : ℚ) = μ) (v : ι → α → ℚ)
    (uniform : ∀ a, (∑ i, ∑ j, Q i j * v i a) = K*m/μ) :
    K*m^2/μ ≤ ∑ a, energy Q (fun i => v i a) := by
  have p : ∀ a, (K*m/μ)^2 ≤ K*energy Q (fun i => v i a) := by
    intro a
    have h := center_energy pos symm hK total (fun i => v i a)
    rw [uniform a] at h
    exact h
  have h := sum_le_sum (s:=univ) (fun a _ => p a)
  rw [sum_const,card_univ,nsmul_eq_mul,card,← Finset.mul_sum] at h
  apply le_of_mul_le_mul_left _ hK
  rw [show K*(K*m^2/μ) = μ*(K*m/μ)^2 by field_simp]
  exact h

theorem intersection_kernel {s t : ℚ} (hs : 1 < s) (ht : 1 < t) (a : ℚ) :
    a*(a-1)/(s*(s-1)) - 2*a*(s-a)/(s*t) + (s-a)*(s-a-1)/(t*(t-1)) =
    1 + (s*(s-1)/(t*(t-1))-1)*(s-a)/s -
      ((s+t-1)*(s+t-2)/(s*(s-1)*(t*(t-1))))*a*(s-a) := by
  have hs' : 0 < s-1 := by linarith
  have ht' : 0 < t-1 := by linarith
  have hs0 : 0 < s := by linarith
  have ht0 : 0 < t := by linarith
  field_simp
  ring

theorem diagonal {d s : ℚ} (hd : 0 < d) (hs : 0 < s) (h δ Δ ρ Ω : ℚ) :
    2*δ-h+(d-1)*(2*δ-Δ/s)-ρ*Ω =
      -d*(h/d-2*δ+(1-1/d)*Δ/s+ρ/d*Ω) := by
  field_simp
  ring

theorem second_projection {Q : ι → ι → ℚ} (pos : PSD Q)
    (a : ι → ι → ℚ) (z : ι → α → ℚ) (x y : ℚ)
    (gram : ∀ i j, 2*(∑ b, z i b*z j b) =
        a i j ^2 - x*a i j + y) :
    x * (∑ i, ∑ j, Q i j * a i j) - y * (∑ i, ∑ j, Q i j)
      ≤ ∑ i, ∑ j, Q i j * a i j ^2 := by
  apply sub_nonneg.mp
  have w := weighted_gram pos z
  refine (mul_nonneg (by norm_num : (0:ℚ) ≤ 2) w).trans_eq ?_
  simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  simp only [← Finset.mul_sum]
  linear_combination Q i j * gram i j

theorem cross_projection {Q : ι → ι → ℚ} (pos : PSD Q)
    (a b : ι → ι → ℚ) (z : ι → α → ℚ) (x y : ℚ)
    (gram : ∀ i j, (∑ c, z i c*z j c) = (a i j-x)*(b i j-y)) :
    x * (∑ i, ∑ j, Q i j * b i j) + y * (∑ i, ∑ j, Q i j * a i j) -
       x*y * (∑ i, ∑ j, Q i j) ≤ ∑ i, ∑ j, Q i j * (a i j*b i j) := by
  apply sub_nonneg.mp
  refine (weighted_gram pos z).trans_eq ?_
  simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  simp only [← Finset.mul_sum]
  linear_combination Q i j * gram i j

end Projection

section Pencil

open Polynomial
variable {F : Type*} [Field F]


-- The coefficient of z^(n-1) for the normalized polynomial family, n > 0.
noncomputable def jacCoeff (P Q : ℕ → F[X]) (n : ℕ) : F[X] :=
  ∑ i ∈ range (n+1), (i : F[X]) *
    (P i * derivative (Q (n-i)) - Q i * derivative (P (n-i)))

-- G397b: no assumption about the degree of Q at the central fibre.
theorem rotation_coeff [CharZero F] {P Q : ℕ → F[X]} {E : ℕ}
    (cop : IsCoprime (derivative (P 0)) (derivative (Q 0)))
    (deg : ∀ i, 0 < i → (P i).natDegree < (derivative (P 0)).natDegree)
    (eq : ∀ i, ¬ E ∣ i → jacCoeff P Q i = 0) (n : ℕ) :
    ¬ E ∣ n → P n = 0 ∧ Q n = 0 := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    intro hn
    have hn0 : n ≠ 0 := fun h => hn (h.symm ▸ dvd_zero E)
    have d := deg n (Nat.pos_of_ne_zero hn0)
    have r := eq n hn
    unfold jacCoeff at r
    rw [sum_range_succ] at r
    have s : (∑ i ∈ range n, (i : F[X]) *
        (P i * derivative (Q (n-i)) - Q i * derivative (P (n-i)))) = 0 := by
      apply sum_eq_zero
      intro i hi
      have hin := mem_range.mp hi
      by_cases hi0 : i = 0
      · simp [hi0]
      by_cases he : E ∣ i
      · have hk : ¬ E ∣ n-i := by
          intro h
          exact hn (by simpa [Nat.add_sub_of_le hin.le] using dvd_add he h)
        obtain ⟨a,b⟩ := ih (n-i) (by omega) hk
        simp [a,b]
      · obtain ⟨a,b⟩ := ih i hin he
        simp [a,b]
    rw [s, zero_add, Nat.sub_self] at r
    have c : (n : F[X]) ≠ 0 := Nat.cast_ne_zero.mpr hn0
    have t := sub_eq_zero.mp ((mul_eq_zero.mp r).resolve_left c)
    have divp := cop.dvd_of_dvd_mul_right (show derivative (P 0) ∣ P n * derivative (Q 0) by
      rw [t]
      exact dvd_mul_left _ _)
    have a : P n = 0 := by
      by_contra h
      exact d.not_ge (natDegree_le_of_dvd divp h)
    have b : derivative (P 0) ≠ 0 := by
      intro h
      rw [h,natDegree_zero] at d
      omega
    rw [a, zero_mul] at t
    exact ⟨a, (mul_eq_zero.mp t.symm).resolve_right b⟩

end Pencil

section Bounds

theorem slope_mono {ι : Type*} [Fintype ι] (a : ι → ℚ)
    (x y : ℚ) (h : x + ∑ i, min x (a i) = y + ∑ i, min y (a i)) :
    x = y := by
  have aux : ∀ u v : ℚ, u < v →
      u + ∑ i, min u (a i) < v + ∑ i, min v (a i) := by
    intro u v huv
    refine add_lt_add_of_lt_of_le huv (sum_le_sum ?_)
    intro i _
    exact min_le_min huv.le le_rfl
  exact le_antisymm (le_of_not_gt (fun g => (aux y x g).ne h.symm))
    (le_of_not_gt (fun g => (aux x y g).ne h))

theorem short_root {n R l v : ℤ} (hr : 2 ≤ R) (h : R ≤ n)
    (hv : R ≤ v) (hl : n*v ≤ l)
    (ineq : n*R*(l-1) ≤ (R-1)*(n+1)*l) :
    n=R ∧ v=R ∧ l=R^2 := by
  have hn : 0 < n := by omega
  have hl' : n*R ≤ l := (mul_le_mul_of_nonneg_left hv hn.le).trans hl
  have lp : 0 < l := lt_of_lt_of_le (mul_pos hn (by omega)) hl'
  have g : (n-R)*l ≤ 0 := by nlinarith
  have hn' : n=R := by
    by_contra H
    exact (not_lt_of_ge g) (mul_pos (by omega) lp)
  have hx : l=n*R := by nlinarith [mul_nonneg (sub_nonneg.mpr h) lp.le]
  have he : v=R := by nlinarith
  exact ⟨hn', he, by rw [hx,hn',sq]⟩

theorem zero_count {T k K R : ℤ} (hr : 0 < R)
    (h : R*T-(R-1) < k*R*K) : T ≤ k*K := by
  by_contra e
  have w : k*K + 1 ≤ T := by omega
  nlinarith [mul_le_mul_of_nonneg_left w hr.le]

theorem orbit_count {R T J K S : ℤ} (hr : 2 ≤ R)
    (h : (R-1)*J ≤ R^2)
    (l : R*T-J ≤ S) (u : S < R*K) : T ≤ K+1 := by
  have j : J ≤ 2*R := by
    by_contra e
    have g : 2*R < J := by omega
    nlinarith [mul_lt_mul_of_pos_left g (show 0 < R-1 by omega)]
  have t : T < K+2 := by
    by_contra e
    nlinarith [mul_le_mul_of_nonneg_left (not_lt.mp e) (show 0 ≤ R by omega)]
  omega

theorem orbit_count_zero {R T J K S : ℤ} (hr : 2 ≤ R)
    (h : (R-1)*J+1 ≤ R^2)
    (l : R*T-J-(R-1) ≤ S) (u : S < R*K) : T ≤ K+1 := by
  have j : J ≤ R+1 := by
    by_contra e
    have g : R+1 < J := by omega
    nlinarith [mul_lt_mul_of_pos_left g (show 0 < R-1 by omega)]
  by_contra e
  nlinarith [mul_le_mul_of_nonneg_left (show K+2 ≤ T by omega) (show 0 ≤ R by omega)]

theorem discriminant (p q K v : ℤ) :
    (p*K-K)*(q*K)-(K-v)*(p*K-v)-(v-1)*(p*K+1)-(p*K-1)
    = (p*q-p-q)*K^2+v*(K-v-1)+2 := by ring

theorem delta_lower {K v a : ℤ} (ha : 1 ≤ a)
    (hv : 2 ≤ v) (h : 2*v ≤ K) :
    K*(K+1) ≤ a*K^2 + v*(K-v-1)+2 := by
  nlinarith [mul_nonneg (show 0 ≤ v-1 by omega) (show 0 ≤ K-v-2 by omega),
    mul_le_mul_of_nonneg_right ha (sq_nonneg K)]

theorem delta_equal {K v a : ℤ} (ha : 1 ≤ a)
    (hv : 2 ≤ v) (h : 2*v ≤ K)
    (u : a*K^2 + v*(K-v-1)+2 ≤ K*(K+1)) :
    v = 2 ∧ K = 4 ∧ a = 1 := by
  have d : (v-1)*(K-v-2) ≤ 0 := by
    nlinarith [mul_le_mul_of_nonneg_right ha (sq_nonneg K)]
  have b : K-v-2 ≤ 0 := by
    by_contra H
    exact d.not_gt (mul_pos (by omega) (by omega))
  have he : v=2 := by omega
  have hk : K=4 := by omega
  rw [he,hk] at u
  refine ⟨he,hk,?_⟩
  norm_num at u
  omega

theorem ordinary_immersed {K T k : ℤ} (hk : 1 ≤ k) (hK : 1 ≤ K)
    (ht : 1 ≤ T) (le : T ≤ k*K)
    (ineq : K*(K+1)*k*(2*k-1) ≤ T*(T-1)) : False := by
  have m : T*(T-1) ≤ k*K*(k*K-1) :=
    mul_le_mul le (by omega) (by omega) (by omega)
  have g : k*K*(k*K-1) < K*(K+1)*k*(2*k-1) := by
    have d : k*K-1 < (K+1)*(2*k-1) := by
      nlinarith [mul_nonneg (show 0 ≤ k-1 by omega) (show 0 ≤ K by omega)]
    have f : 0 < k*K := mul_pos (by omega) (by omega)
    nlinarith [mul_lt_mul_of_pos_left d f]
  exact g.not_ge (ineq.trans m)

end Bounds

section Cusp

-- Shift the five real bounds to the edge K=4, leaving positive coefficients.
def Fmany (x : ℚ) : ℚ := 2*(x-2)^2/3+4*x^2/9

theorem many_other {K : ℚ} (hk : 4 ≤ K) :
    Fmany (K+7/2) < 3*K^2 := by
  unfold Fmany
  nlinarith [sq_nonneg (K-4)]

theorem many_small {K : ℚ} (hk : 4 ≤ K) :
    Fmany (24/37*(K+7/2)) < K*(K+1) := by
  unfold Fmany
  nlinarith [sq_nonneg (K-4)]

theorem one_high {K : ℚ} (hk : 4 ≤ K) : 2*(K+2)^2 < 5*K^2 := by
  nlinarith [sq_nonneg (K-4)]

theorem one_other {K : ℚ} (hk : 4 ≤ K) :
    2*(3*(K+5)/4-2)^2 < 3*K^2 := by
  nlinarith [sq_nonneg (K-4)]

theorem one_small {K : ℚ} (hk : 16 ≤ K) :
    2*(24*K+46)^2 < 37^2*K*(K+1) := by
  nlinarith [sq_nonneg (K-16)]

theorem one_ordinary {K : ℚ} (hk : 5 ≤ K) :
    2*(24*K+22)^2 < 37^2*K*(K+1) := by
  nlinarith [sq_nonneg (K-5)]

theorem one_large_R {K : ℚ} (hk : 9 ≤ K) :
    2*(96*K+170)^2 < 155^2*K*(K+1) := by
  nlinarith [sq_nonneg (K-9)]

theorem remaining_table {K t : ℤ} (ht : 0 ≤ t)
    (row : K=4 ∨ K=6 ∨ K=8 ∨ K=10 ∨ K=12 ∨ K=14)
    (ineq : (28*K-1)*t ≤ 18*K^2+34*K+2)
    (h : K^2+2*K-4 ≤ 2*t^2) : K=6 ∧ t=5 := by
  rcases row with h4 | h6 | h8 | h10 | h12 | h14 <;> subst K <;> norm_num at ineq h ⊢
  · nlinarith [show t ≤ 3 by omega]
  · have g : 5 ≤ t := by
      by_contra r
      have u : t ≤ 4 := by omega
      nlinarith
    omega
  · nlinarith [show t ≤ 6 by omega]
  · nlinarith [show t ≤ 7 by omega]
  · nlinarith [show t ≤ 8 by omega]
  · nlinarith [show t ≤ 10 by omega]

theorem final_row (T S : ℤ) (hT : T=4) (hS : S=2*(T-1))
    (outer : (5*(12-1)-1)*7 ≤ 6*((12-2)*(9+T-S)-(12-T))) : False := by
  subst T
  subst S
  norm_num at outer

theorem truncate_square {n : ℚ} (hp : 0 < n)
    (L a : ℚ) : -(n*L+a)/n = (-a/n-n+1)-(L+1-n) := by
  field_simp
  ring

theorem early_delta (p q B l : ℤ) :
    (p*B-B)*(q*B)-(B-1)*(p*B-l)-p*B+1 =
      (p*q-p-q)*B^2+l*(B-1)+1 := by ring

theorem single_early {B M l a : ℤ} (hb : 2 ≤ B) (ha : 1 ≤ a)
    (hl : 2 ≤ l) (hm : 4 ≤ M) (U : M ≤ B+2)
    (h : 2*(a*B^2 + l*(B-1)+1) ≤
        (1-l)*((M-2)*(M-3))+2*(M-1)*(M-2)) : False := by
  have f : 0 ≤ (M-2)*(M-3) := mul_nonneg (by omega) (by omega)
  have g : (1-l)*((M-2)*(M-3)) ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by omega) f
  have d : (M-1)*(M-2) ≤ (B+1)*B :=
    mul_le_mul (by omega) (by omega) (by omega) (by omega)
  nlinarith [mul_le_mul_of_nonneg_right ha (sq_nonneg B),
    mul_le_mul_of_nonneg_right hl (show 0 ≤ B-1 by omega)]

theorem two_fibres {T S a : ℚ} (h : a*S ≥ a+(T-1)/2)
    {T' S' b : ℚ} (h' : b*S' ≥ b+(T'-1)/2)
    (p : a+b=1) : (T+T')/2 ≤ a*S+b*S' := by linarith

theorem two_fibres_q2 {p M B T : ℚ} (hp : 0 < p) (hb : 1 < B)
    (sum : M=T+2) (h : B ≤ T)
    (outer : (p+2-1/B)*M ≤ 2*p*(B-T/2)) : False := by
  have g : 1/B ≤ 1 := by
    rw [div_le_iff₀ (by linarith : (0:ℚ) < B)]
    linarith
  nlinarith [mul_le_mul_of_nonneg_right g (show 0 ≤ M by linarith),
    mul_le_mul_of_nonneg_left h hp.le, congrArg (fun z : ℚ => p*z) sum]

end Cusp

section Two

theorem block_loss (R ν t : ℚ) (hr : 0 < R) :
    (ν+1)*(t+1)*(t-2*R)/(R+1)+ν*(ν+1)-(t-R+1)*(t-R)
      = (ν-R)*((t+1)*(t-2*R)/(R+1)+ν+R+1) := by
  have : 0 < R+1 := by positivity
  field_simp
  ring

theorem block_square (t R : ℤ) (h : R-1 ≤ t) :
    -R*(R+1) ≤ (t+1)*(t-2*R) := by
  have e : 0 ≤ (t-R)*(t-R+1) := by
    by_cases s : t < R
    · have q : t=R-1 := by omega
      rw [q]
      ring_nf
      exact le_rfl
    · exact mul_nonneg (by omega) (by omega)
  nlinarith

theorem lower_nu {R ν K : ℤ} (hr : R ≤ ν) (hk : 2*ν ≤ K) :
    R*(K-R-1) ≤ ν*(K-ν-1) := by
  rcases hr.eq_or_lt with r|r
  · rw [r]
  nlinarith [mul_nonneg (show 0 ≤ ν-R by omega) (show 0 ≤ K-ν-R-1 by omega)]

theorem one_shift {K R t : ℚ}
    (h : K^2+R*(K-R-1)+2 ≤ 3*t^2+t-(t-R+1)*(t-R)) :
    K^2+R*(K-2)+2 ≤ 2*t*(t+R) := by linarith

theorem orbit_weight {T : ℤ} (h : 1 ≤ T) :
    4*T-2 ≤ max (3*T) (6*(T-1)) := by omega

theorem orbit_end {B t : ℚ} (hb : 3 ≤ B) (ht : 1 ≤ t)
    (h : (9*B-1)*t ≤ 6*B^2-2*B+2)
    (d : B^2+B ≤ 2*t*(t+1)) : False := by
  have w : t < 2*B/3 := by
    by_contra! r
    nlinarith [mul_le_mul_of_nonneg_left r (show 0 ≤ 9*B-1 by linarith)]
  nlinarith [mul_pos (show 0 < 2*B/3-t by linarith)
                     (show 0 < 2*B/3+t+1 by linarith)]

def Ftwo (x : ℚ) : ℚ := 2*(x-2)^2/3+8*x^2/9
def Ffive (x : ℚ) : ℚ := 5*(x-2)^2/9+50*x^2/81

theorem multi_three {K : ℚ} (hk : 4 ≤ K) :
    Ftwo (K+4) < 5*K^2+K := by
  unfold Ftwo
  nlinarith [sq_nonneg (K-4)]

theorem multi_other {K : ℚ} (hk : 4 ≤ K) :
    Ftwo (3*(K+9/2)/4) < 3*K^2+K := by
  unfold Ftwo
  nlinarith [sq_nonneg (K-4)]

theorem multi_five {K : ℚ} (hk : 4 ≤ K) :
    Ffive (96*(K+21/5)/161) < K*(K+1) := by
  unfold Ffive
  nlinarith [sq_nonneg (K-4)]

theorem multi_two {K : ℚ} (hk : 12 ≤ K) :
    Ftwo (24*(K+9/2)/37) < K*(K+1) := by
  unfold Ftwo
  nlinarith [sq_nonneg (K-12)]

theorem multi_max {K : ℚ} (hk : 4 ≤ K) :
    3*(K+3)^2+(K+3) < 10*K^2+K := by
  nlinarith [sq_nonneg (K-4)]

theorem multi_mid {K : ℚ} (hk : 11 ≤ K) :
    3*(3*K/4+5/2)^2+3*K/4+5/2 < 3*K^2+K := by
  nlinarith [sq_nonneg (K-11)]

theorem two_poles {K : ℚ} (hk : 38 ≤ K) :
    2*((24*K+70)/37)*((24*K+70)/37+2) < K^2+2*(K-2)+2 := by
  nlinarith [sq_nonneg (K-38)]

theorem many_poles {K : ℚ} (hk : 62 ≤ K) :
    2*((96*K+266)/155)^2+K*(2*((96*K+266)/155)-K+2)/2 < K^2+2 := by
  nlinarith [sq_nonneg (K-62)]

theorem single_large {B : ℚ} (hb : 4 ≤ B) :
    3*(B+1)^2+5*(B+1) < 2*(3*B^2+2*B-1) := by
  nlinarith [sq_nonneg (B-4)]

theorem single_small {B : ℚ} (hb : 15 ≤ B) :
    3*(48*(B+4)/67-2)^2+5*(48*(B+4)/67-2) < 2*(B^2+2*B-1) := by
  nlinarith [sq_nonneg (B-15)]

end Two

#print axioms one_stabilizer
#print axioms only_stabilizer
#print axioms residual_length
#print axioms smooth_branch
#print axioms axis_square
#print axioms torus_mu
#print axioms torus_rank_one
#print axioms torus_rank_zero
#print axioms shift_energy
#print axioms center_energy
#print axioms kernel_energy
#print axioms weighted_gram
#print axioms local_lower
#print axioms incidence_norm
#print axioms intersection_kernel
#print axioms diagonal
#print axioms second_projection
#print axioms cross_projection
#print axioms rotation_coeff
#print axioms slope_mono
#print axioms short_root
#print axioms zero_count
#print axioms orbit_count
#print axioms orbit_count_zero
#print axioms discriminant
#print axioms delta_lower
#print axioms delta_equal
#print axioms ordinary_immersed
#print axioms many_other
#print axioms many_small
#print axioms one_high
#print axioms one_other
#print axioms one_small
#print axioms one_ordinary
#print axioms one_large_R
#print axioms remaining_table
#print axioms final_row
#print axioms truncate_square
#print axioms early_delta
#print axioms single_early
#print axioms two_fibres
#print axioms two_fibres_q2
#print axioms block_loss
#print axioms block_square
#print axioms lower_nu
#print axioms one_shift
#print axioms orbit_weight
#print axioms orbit_end
#print axioms multi_three
#print axioms multi_other
#print axioms multi_five
#print axioms multi_two
#print axioms multi_max
#print axioms multi_mid
#print axioms two_poles
#print axioms many_poles
#print axioms single_large
#print axioms single_small

end Ramification

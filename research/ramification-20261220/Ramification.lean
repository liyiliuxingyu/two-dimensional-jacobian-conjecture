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

end Ramification

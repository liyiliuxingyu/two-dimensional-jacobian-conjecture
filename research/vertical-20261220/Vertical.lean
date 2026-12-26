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
namespace Vertical

section LocalAxes

theorem forbidden_diagonal (l f j N : ℕ)
    (he : j+1=l*N)
    (h : ∀ t : ℕ, t ≤ l*f → j*t+t ≠ l*f) :
    ¬ N ∣ f := by
  rintro ⟨t, ht⟩
  have h₁ : j*t+t=l*f := by
    rw [ht, ← mul_assoc, ← he]
    ring
  exact h t (by omega) h₁

theorem tangent_bound (l j N f : ℕ)
    (he : j+1=l*N) (hd : ¬ N ∣ f) :
    2*l ≤ j+1 := by
  have hn : N ≠ 0 := by
    intro h
    rw [h,mul_zero] at he
    omega
  have h₁ : N ≠ 1 := by
    intro h
    exact hd (by rw [h]; exact one_dvd _)
  have h₂ : 2 ≤ N := by omega
  rw [he,mul_comm 2 l]
  exact Nat.mul_le_mul_left l h₂

theorem node_degree (l j N v : ℤ) (he : j+1=l*N) :
    l*(v+j*v)=l*(N*(l*v)) := by
  linear_combination (l*v)*he

theorem node_second_orientation (l k j v e d : ℤ)
    (he : e=l*v) (hd : l*d=j*k) :
    e*d=k*(j*v) := by
  linear_combination d*he+v*hd

theorem node_first_orientation (l k v e d : ℤ)
    (he : e=l*v) (hd : l*d=k) :
    e*d=k*v := by
  linear_combination d*he+v*hd

theorem node_gcd (l j N v : ℕ) (he : j+1=l*N) :
    Nat.gcd N (j*v) = Nat.gcd N v := by
  apply Nat.dvd_antisymm
  · refine Nat.dvd_gcd (Nat.gcd_dvd_left ..) ?_
    have h : Nat.gcd N (j*v) ∣ (j+1)*v := by
      rw [he]
      exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (Nat.gcd_dvd_left ..) _) _
    rw [add_mul,one_mul] at h
    exact (Nat.dvd_add_right (Nat.gcd_dvd_right N (j*v))).mp h
  · exact Nat.dvd_gcd (Nat.gcd_dvd_left ..)
      (dvd_mul_of_dvd_right (Nat.gcd_dvd_right ..) _)

theorem odd_chart (k u t : ℤ) (hk : k=2*u+1) :
    (k*t-1)-2*u=k*(t-1) := by linarith

theorem odd_operator (D n z P Q : ℚ) :
    (z^2-(D+1))*Q-2*z*(D*n*P/2-D*z*Q/2) =
      (D+1)*(z^2-1)*Q-D*n*z*P := by ring

theorem odd_intersection (k f r : ℤ) :
    k*f+1+k*(r-f)=k*r+1 := by ring

theorem sum_mixed (a r : ℤ) :
    a*r+((a+1)*r+1)=(2*a+1)*r+1 := by ring

theorem sum_odd (a u r : ℤ) :
    2*(a-u)*r+((2*u+1)*r+1)=(2*a+1)*r+1 := by ring

end LocalAxes

section PrincipalClasses

theorem odd_free_class (l u : ℤ) :
    l*(2*u+1)+u*(-2*l)=l := by ring

theorem odd_class_twice (E F d l u b : ℤ)
    (hw : 2*l*E+(2*u+1)*F=0) (ht : l*E+u*F=b*d) :
    F= -2*b*d := by linarith

theorem odd_primitive (l g k b : ℕ)
    (hl : 0 < l) (hg : 0 < g) (hk : l ≤ k) (he : l=g*(b*k)) :
    g=1 ∧ b=1 ∧ k=l := by
  have hb : b ≠ 0 := by intro h; rw [h,zero_mul,mul_zero] at he; omega
  have h₁ : g*b ≤ 1 := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < k by omega)
    rw [mul_assoc,← he,one_mul]
    exact hk
  have h₂ : g ≤ 1 := le_trans (Nat.le_mul_of_pos_right _ (show 0 < b by omega)) h₁
  have h₃ : g=1 := by omega
  rw [h₃,one_mul] at h₁
  have h₄ : b=1 := by omega
  rw [h₃,h₄,one_mul,one_mul] at he
  exact ⟨h₃,h₄,he.symm⟩

theorem pole_equation (q A B K R : ℤ) (hq : 0 < q)
    (hb : B=R*K) (h : -R*q*A+q*B*(R+1)+q*K=0) :
    R*A=(R^2+R+1)*K := by
  apply mul_left_cancel₀ hq.ne'
  linear_combination -h+q*(R+1)*hb

theorem unique_m (q p b m δ r : ℤ) (hr : 0 < r)
    (hb : b=3*r) (hp : q*b=2*p+r)
    (ha : 2*δ=q*m-1) (he : b*δ=p*m) : m=3 := by
  apply mul_left_cancel₀ hr.ne'
  linear_combination -b*ha + 2*he + hb - m*hp

theorem node_leading (q δ : ℤ) (he : 2*δ=3*q-1) :
    3*(q+1)-2*δ-2=2 := by linarith

end PrincipalClasses

section LeadingDerivation

def det (A B i j : ℤ) := A*j-B*i

theorem det_shift (A B a b i j : ℤ) :
    det A B (i+(A-a-1)) (j+(B-b-1)) =
      det A B i j-(A*(b+1)-B*(a+1)) := by unfold det; ring

theorem no_early_shift (A B a b : ℤ) (f : ℕ → ℤ)
    (N : ℕ) (h : ∀ i : ℕ, i < N → f (i+1)=f i-(A*(b+1)-B*(a+1))) :
    f N=f 0-N*(A*(b+1)-B*(a+1)) := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [h n (by omega),ih (fun i hi => h i (by omega))]
    push_cast
    ring

theorem positive_step (A L n : ℤ) (ha : 0 < A) (hn : 0 ≤ n)
    (he : A=n*L) : 0 < L := by
  by_contra! hl
  exact ha.not_ge (he.trans_le (mul_nonpos_of_nonneg_of_nonpos hn hl))

theorem step_value (A K R r a : ℤ)
    (hk : K=3*r+1) (ha : A=3*a) :
    3*(A*(R*r+1)-R*K*(a+1))=A*(3-R)-3*R*K := by
  rw [hk,ha]
  ring

theorem pole_one (A K R : ℤ) (ha : 0 < A) (hk : 0 < K)
    (hr : 0 < R) (he : R*A=(R^2+R+1)*K)
    (h : 0 < A*(3-R)-3*R*K) : R=1 ∧ A=3*K := by
  have h₁ : R < 3 := by
    by_contra! h₂
    have h₃ := mul_nonpos_of_nonneg_of_nonpos ha.le (sub_nonpos.mpr h₂)
    nlinarith [mul_pos hr hk]
  have h₂ : R=1 ∨ R=2 := by omega
  rcases h₂ with rfl | rfl
  · exact ⟨rfl,by linarith⟩
  · exfalso; linarith

theorem first_cancellation (K r : ℤ) (hk : K=3*r+1) :
    (3*K)*(r+1)-K*(K+1)=K := by rw [hk]; ring

end LeadingDerivation

section ConjugateGroups

theorem one_packet {ι : Type*} (s : Finset ι) (p : ι → ℕ)
    (hp : ∀ i ∈ s, 1 ≤ p i) (h : ∑ i ∈ s, p i=1) :
    s.card=1 := by
  have h₁ : s.card ≤ 1 := by
    have h₂ := Finset.sum_le_sum hp
    simpa [h] using h₂
  have h₂ : s.card ≠ 0 := by
    intro h₃
    have h₄ := Finset.card_eq_zero.mp h₃
    rw [h₄] at h
    simp at h
  omega

theorem unit_packet (δ v s : ℕ) (hs : 0 < s) (hd : s ∣ δ)
    (h : δ*v=s) : δ=s ∧ v=1 := by
  have hv : 0 < v := by
    by_contra! hn
    rw [show v=0 by omega,mul_zero] at h
    omega
  have hδ : 0 < δ := by
    by_contra! hn
    rw [show δ=0 by omega,zero_mul] at h
    omega
  have h₁ := Nat.le_of_dvd hδ hd
  have h₂ := Nat.le_mul_of_pos_right δ hv
  have h₃ : δ=s := by omega
  rw [h₃] at h
  exact ⟨h₃, Nat.eq_of_mul_eq_mul_left hs (by simpa using h)⟩

theorem powers_at_edge (k K C r : ℤ) (h : K=C+3*k) (hk : K=3*r+1) :
    3*(r-k)=C-1 := by linarith

theorem veronese_exponent (i j h : ℤ) (he : i-j=h)
    (hd : h ≤ 2*j) : i ≤ 3*j := by omega

theorem edge_divisibility (C k : ℕ)
    (hc : 0 < C) (h : C / Nat.gcd C k ≤ 1) : C ∣ k := by
  have hp := Nat.gcd_pos_of_pos_left k hc
  have h₁ := Nat.div_mul_cancel (Nat.gcd_dvd_left C k)
  have h₂ := Nat.mul_le_mul_right (Nat.gcd C k) h
  have h₃ := Nat.le_of_dvd hc (Nat.gcd_dvd_left C k)
  rw [one_mul,h₁] at h₂
  have h₄ : C=Nat.gcd C k := by omega
  exact h₄.symm ▸ Nat.gcd_dvd_right C k

theorem small_factor (C a m K : ℤ) (hc : C=3*m+1)
    (hC : 0 < C) (hA : 4 ≤ a)
    (he : a*C=K) (hk : K < 16) : C=1 := by
  by_contra h
  have h₁ : 4 ≤ C := by omega
  nlinarith

end ConjugateGroups

section SmallCompanion

theorem leading_change (w z t : ℚ) (ht : t ≠ 0) (b : ℚ)
    (he : w=t^3*z+t^2+b*t) :
    w*(1/t)^3-b*(1/t)^2-1/t=z := by
  rw [he]
  field_simp
  ring

theorem base_volume (s t m : ℚ) (he : t=s+m) (ht : t ≠ 0) :
    -s/t=m/t-1 := by
  field_simp
  linarith

theorem cubic_operator (L w F A C D a c : ℚ) :
    (L^2+F)*(3*w*L^2+2*A*L+C)-2*w*L*(L^3+a*L^2+c*L+D) =
     w*L^4+(2*A-2*w*a)*L^3+(C+3*w*F-2*w*c)*L^2+
        2*(F*A-w*D)*L+F*C := by ring

theorem translate_quartic (B b w L : ℚ) :
   w*(L-B)^4-b*(L-B)^3-(L-B)^2+b*(L-B)-1 =
   w*L^4+(-4*w*B-b)*L^3+(6*w*B^2+3*b*B-1)*L^2+
   (-4*w*B^3-3*b*B^2+2*B+b)*L+(w*B^4+b*B^3-B^2-b*B-1) := by ring

theorem first_constraint (D B b w G R : ℚ)
    (hc : w^2*G*D=B^4+b*B^3-w*B^2-b*w^2*B-w^3)
    (he : 3*D-2*w*R+3*w^2*G=6*B^2+3*b*B-w) :
    3*D^2-2*w*D*R-(6*B^2+3*b*B-w)*D+
        3*(B^4+b*B^3-w*B^2-b*w^2*B-w^3)=0 := by
  linear_combination D*he-3*hc

theorem q_three_exclusion {k : Type*} [Field k] [CharZero k]
    (L u M : k) (hu : u ≠ 0)
    (h₈ : -5*L^2-6*L+3=0)
    (h₇ : (-8*L-6)*u^2*M=0)
    (h₅ : M=0 → (5*L+3)*u^2=0) : False := by
  have h₁ : -8*L-6 ≠ 0 := by
    intro h
    have hL : L = -3/4 := by linear_combination -h/8
    rw [hL] at h₈
    norm_num at h₈
  have hm := (mul_eq_zero.mp h₇).resolve_left (mul_ne_zero h₁ (pow_ne_zero _ hu))
  have h₂ := (mul_eq_zero.mp (h₅ hm)).resolve_right (pow_ne_zero _ hu)
  have hL : L = -3/5 := by linear_combination h₂/5
  rw [hL] at h₈
  norm_num at h₈

end SmallCompanion

section GeneralPoles

theorem pole_congruence (R S l : ℤ) (hr : l ∣ R) (hs : l ∣ S)
    (hlt : R < S) (hle : S ≤ R+l) : S=R+l := by
  obtain ⟨n,hn⟩ := dvd_sub hs hr
  have hl : 0 < l := by omega
  have hp : 0 < n := by
    by_contra! h
    have := mul_nonpos_of_nonneg_of_nonpos hl.le h
    omega
  nlinarith

theorem reset_shift (A K R r a m : ℤ)
    (hk : a*K=m*r+1) :
    m*(A*(R*r+1)-R*K)-R*K*A*a = A*(m-R)-m*R*K := by
  linear_combination -A*R*hk

theorem pole_bound (A K a m R : ℤ) (ha : 0 < a) (hk : 0 < K)
    (hA : 0 < A) (hm : m=2*a+1) (hr : 0 < R) (hd : a ∣ R)
    (he : R*A=((R+a)*R+a)*K)
    (hl : 0 < A*(m-R)-m*R*K) : R=a := by
  have hpos : 0 < m*R*K := mul_pos (mul_pos (by omega) hr) hk
  have hlt : R < m := by
    by_contra! h
    have := mul_nonpos_of_nonneg_of_nonpos hA.le (sub_nonpos.mpr h)
    omega
  obtain ⟨s,hs⟩ := hd
  have h₁ : 0 < s := by
    by_contra! h
    have := mul_nonpos_of_nonneg_of_nonpos ha.le h
    omega
  have h₂ : s ≤ 2 := by
    by_contra! h
    nlinarith
  by_cases h : s=1
  · rw [hs,h,mul_one]
  have hs₂ : s = 2 := by omega
  have hR : R=2*a := by rw [hs,hs₂,mul_comm]
  rw [hR,hm] at hl
  rw [hR] at he
  have hop : 0 < a*K := mul_pos ha hk
  have hdiff : 0 ≤ (a-1)*(8*a+6)+1 := by nlinarith
  have hk₂ := mul_nonneg hdiff hop.le
  have hm₂ := mul_pos (show 0 < 2*a by omega) hl
  linarith only [he,hm₂,hk₂,hop]

theorem reset_face (a K m k r : ℤ) (hk : a*K=m*r+1) :
    a*K-m*k=m*(r-k)+1 := by linear_combination hk

theorem edge_pair (a m K k C : ℤ) (hm : m=2*a+1)
    (he : a*K-m*k=C) : m*(K-2*k)=K+2*C := by
  linear_combination K*hm+2*he

theorem large_C (a m r K : ℤ) (hm : m=2*a+1)
    (hk : a*K=m*r+1) (ha : 1 ≤ a) (h : (m-2)*(m+1) ≤ K) :
    a*(m-1)-1 ≤ r := by
  have ht := mul_le_mul_of_nonneg_left h (show 0 ≤ a by omega)
  have hmul : m*(a*(m-1)-1) ≤ m*r := by
    linarith
  exact le_of_mul_le_mul_left hmul (by omega)

theorem edge_linear (a m K k i j : ℤ)
    (he : a*K-m*k=1) (ha : 0 < a) (h : K*j ≤ k*i) :
    k*(1-a*i+m*j) ≤ k-j := by
  have hm := mul_le_mul_of_nonneg_left h ha.le
  linear_combination hm-j*he

end GeneralPoles

section CompanionPower

theorem companion_weight (a d q r m p : ℤ)
    (hq : q=2*d+1) (hm : m=2*a+1) (hp : p=r*(q*a+d)) :
    p-d*m*r=a*r := by
  linear_combination hp+r*a*hq-d*r*hm

theorem highest_exponent (a t m r : ℤ) (hm : m=2*a+1)
    (hr : r=a-1+a*t) : a*(1+t+2*r)=m*r+1 := by
  linear_combination -r*hm-hr

theorem quintic_power {k : Type*} [Field k] (w Q : k) :
    (Q*(w*Q^2+Q-1)-1)^2=(w*Q^3+Q^2-Q-1)^2 := by ring

theorem quintic_exclusion {k : Type*} [Field k] [CharZero k]
    (h g₁ : k)
    (hA : -3*h^3+9*h^2+15*h+11=0)
    (hB : g₁*(-23*h^2+36*h+27)=0)
    (hC : g₁=0 → 3*h^2-6*h-5=0) : False := by
  have hg : g₁=0 := by
    rcases mul_eq_zero.mp hB with hg|hp
    · exact hg
    · have hc : (90112:k)=0 := by
        linear_combination (12323-5037*h)*hA + (657*h^2-2550*h-1683)*hp
      norm_num at hc
  have hc : (64:k)=0 := by
    linear_combination (9-3*h)*hA+(-3*h^2+12*h+7)*(hC hg)
  norm_num at hc

end CompanionPower

#print axioms forbidden_diagonal
#print axioms tangent_bound
#print axioms node_degree
#print axioms node_second_orientation
#print axioms node_first_orientation
#print axioms node_gcd
#print axioms odd_chart
#print axioms odd_operator
#print axioms odd_intersection
#print axioms sum_mixed
#print axioms sum_odd
#print axioms odd_free_class
#print axioms odd_class_twice
#print axioms odd_primitive
#print axioms pole_equation
#print axioms unique_m
#print axioms node_leading
#print axioms det_shift
#print axioms no_early_shift
#print axioms positive_step
#print axioms step_value
#print axioms pole_one
#print axioms first_cancellation
#print axioms one_packet
#print axioms unit_packet
#print axioms powers_at_edge
#print axioms veronese_exponent
#print axioms edge_divisibility
#print axioms small_factor
#print axioms leading_change
#print axioms base_volume
#print axioms cubic_operator
#print axioms translate_quartic
#print axioms first_constraint
#print axioms q_three_exclusion
#print axioms pole_congruence
#print axioms reset_shift
#print axioms pole_bound
#print axioms reset_face
#print axioms edge_pair
#print axioms large_C
#print axioms edge_linear
#print axioms companion_weight
#print axioms highest_exponent
#print axioms quintic_power
#print axioms quintic_exclusion

end Vertical

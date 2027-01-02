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
open Finset
namespace AxisDefect

section Lengths

theorem complete_pair {I T U V W : ℤ}
    (hpair : W+V=U) (hchain : I+V=T+W) : I-T=U-2*V := by omega

theorem both_sides {I T DU DV RU RV : ℤ}
    (hu : I-T=DU-2*RU) (hv : I-T=DV-2*RV) :
    DU-DV=2*(RU-RV) ∧ 2*(I-T+RU+RV)=DU+DV := by omega

theorem parity_branch {I T δ d R : ℤ} (h : I-T=(2*δ)*d-2*R) :
    ∃ n : ℤ, I-T = 2*n := by
  exact ⟨δ*d-R, by rw [h]; ring⟩

theorem torsion_zero {s : Finset ℕ} {r b d : ℕ → ℕ} {L : ℕ}
    (hl : ∑ i ∈ s, r i*(b i-d i) ≤ L) (he : L=0)
    (hr : ∀ i ∈ s, 0 < r i) (hd : ∀ i ∈ s, d i ≤ b i) :
    ∀ i ∈ s, d i=b i := by
  intro i hi
  have hle := Finset.single_le_sum
    (f := fun j => r j * (b j - d j)) (fun j _ => Nat.zero_le _) hi
  have h0 : r i*(b i-d i)=0 := by omega
  have hz := (Nat.mul_eq_zero.mp h0).resolve_left (hr i hi).ne'
  have := hd i hi
  omega

theorem lower_upper {s : Finset ℕ} {e r c : ℕ → ℕ}
    (h : ∀ i ∈ s, r i ≤ e i ∧ e i ≤ c i) :
    ∑ i ∈ s, r i ≤ ∑ i ∈ s, e i ∧ ∑ i ∈ s, e i ≤ ∑ i ∈ s, c i := by
  exact ⟨sum_le_sum fun i hi => (h i hi).1, sum_le_sum fun i hi => (h i hi).2⟩

theorem supermodular_length {rX rY rU rI rE i₁ i₂ t₁ t₂ : ℤ}
    (h₁ : rX=rE+rI+i₁-t₁) (h₂ : rU=rE+rY+i₂-t₂)
    (hinc : t₂ - t₁ ≤ i₂ - i₁) : rX+rY≤rU+rI := by omega

theorem submodular_loss {rX rY rU rI dX dY dU dI : ℤ}
    (h : rX+rY≤rU+rI) (hd : dX+dY=dU+dI) :
    dU-2*rU+(dI-2*rI) ≤ dX-2*rX+(dY-2*rY) := by omega

theorem polar_branch {r k h c j v δ : ℤ}
    (hval : (r*k-1)+(c+h-1)+v=(h-1)+(2*δ+r-1)*k+j) :
    j=k-1+c+v-2*δ*k := by
  linear_combination -hval

theorem axis_length {m δ D I e ρ τ : ℤ}
    (hd : D=2*m*δ-m+1) (hi : I=e*D) (hp : I-τ=2*(e*m*δ-ρ)) :
    τ=2*ρ-e*(m-1) := by
  linear_combination hi + e*hd - hp

theorem ordinary_length {m δ D q d b g : ℤ}
    (hd : D=2*m*δ-m+1) (hi : 2*g=D+d-b+2*q) :
    2*g=2*m*δ+(d-m)+(b-1)+2*(q-b+1) := by omega

theorem strict_length {m d b q g δ : ℤ}
    (hi : 2*g=2*m*δ+(d-m)+(b-1)+2*(q-b+1))
    (hd : m≤d) (hb : 1≤b) (hq : b-1≤q) :
    m*δ≤g ∧ (g=m*δ ↔ d=m ∧ b=1 ∧ q=0) := by
  rw [show 2*m*δ=2*(m*δ) by ring] at hi
  omega

end Lengths


section Jets

variable {ι K : Type*} [DecidableEq ι] [Field K] [CharZero K]

def jet (a : K) : ℕ → K
| 0 => 1
| n+1 => (a-n)*jet a n / (n+1)

theorem jet_recurrence (a b : K) (n : ℕ) :
    (a-b)*jet a n=((n:K)+1)*jet a (n+1)+((n:K)-b)*jet a n := by
  rw [jet]
  have hn : (n:K)+1≠0 := by exact_mod_cast Nat.succ_ne_zero n
  field_simp
  ring

theorem jet_independent (s : Finset ι) (x c : ι → K)
    (hx : Set.InjOn x (s : Set ι))
    (h : ∀ n : ℕ, n<s.card → ∑ i ∈ s, c i*jet (x i) n=0) :
    ∀ i ∈ s, c i=0 := by
  induction s using Finset.induction_on generalizing c with
  | empty => simp
  | @insert a s ha ih =>
    have ha' : a ∈ insert a s := mem_insert_self _ _
    have hs : Set.InjOn x (s : Set ι) :=
      fun _ hu _ hv he => hx (mem_insert_of_mem hu) (mem_insert_of_mem hv) he
    have step : ∀ n : ℕ, n<s.card →
        ∑ i ∈ s, (c i*(x i-x a))*jet (x i) n=0 := by
      intro n hn
      rw [card_insert_of_notMem ha] at h
      have h0 := h n (by omega)
      have h1 := h (n+1) (by omega)
      calc
        _ = ∑ i ∈ insert a s, (c i*(x i-x a))*jet (x i) n := by
          rw [sum_insert ha]
          simp
        _ = ((n:K)+1)*(∑ i ∈ insert a s, c i*jet (x i) (n+1))+
            ((n:K)-x a)*(∑ i ∈ insert a s, c i*jet (x i) n) := by
          rw [mul_sum, mul_sum, ← sum_add_distrib]
          apply sum_congr rfl
          intro i _
          rw [mul_assoc, jet_recurrence]
          ring
        _ = 0 := by rw [h0,h1]; ring
    have he := ih (fun i => c i*(x i-x a)) hs step
    have hc : ∀ i ∈ s, c i=0 := by
      intro i hi
      have hne : x i≠x a := by
        intro hp
        exact ha ((hx (mem_insert_of_mem hi) ha' hp) ▸ hi)
      exact (mul_eq_zero.mp (he i hi)).resolve_right (sub_ne_zero.mpr hne)
    intro i hi
    rcases mem_insert.mp hi with rfl | hi
    · have h0 := h 0 (card_pos.mpr ⟨i, ha'⟩)
      rw [sum_insert ha, sum_eq_zero (fun j hj => by rw [hc j hj,zero_mul])] at h0
      simpa [jet] using h0
    · exact hc i hi

end Jets


section Axis

variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem delayed_seven {g a x L D U V : K} (ha : a ≠ 0)
    (h₁ : a*(L^2-D^2)+x*U=0) (h₂ : a*D^2+x*V=0)
    (h₃ : U+g*V=0) : L^2=(1-g)*D^2 := by
  apply mul_left_cancel₀ ha
  linear_combination h₁ + g*h₂ - x*h₃

theorem seven_no_rational_ratio {g x : ℚ} (hg : 1 < g) :
    x^2 ≠ 1-g := by
  have hx := sq_nonneg x
  linarith

theorem seven_no_cancel {g : ℕ} {L D : K}
    (hg : 1 < g) (hd : D ≠ 0) (h : L^2=(1-(g:K))*D^2)
    (s t : ℕ) (ht : 0 < t) : (s:K)*L^2-(t:K)*D^2 ≠ 0 := by
  have ha : 0 < s*(g-1)+t := by omega
  have hne : ((s*(g-1)+t : ℕ):K) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt ha)
  rw [Nat.cast_add, Nat.cast_mul, Nat.cast_sub (by omega : 1 ≤ g), Nat.cast_one] at hne
  intro h0
  apply mul_ne_zero hne (pow_ne_zero 2 hd)
  linear_combination s*h - h0

theorem seven_minor {g : ℕ} {L D : K}
    (hg : 1 < g) (hd : D ≠ 0) (h : L^2=(1-(g:K))*D^2) :
    D*(D-7*L) ≠ 0 ∧ L+28*D ≠ 0 := by
  have aux := seven_no_cancel hg hd h
  constructor
  · refine mul_ne_zero hd ?_
    intro hz
    have hn := aux 49 1 (by decide)
    norm_num at hn
    apply hn
    linear_combination -(D+7*L)*hz
  · intro hz
    have hn := aux 1 784 (by decide)
    norm_num at hn
    apply hn
    linear_combination (L-28*D)*hz

theorem seventh_det (D L : K) :
    9*D^2-(L+5*D)*7*D/4=D*(D-7*L)/4 := by ring

theorem seven_quotient {g m κ ρ τ : ℤ}
    (h : ρ=21*(g-1-m)+κ) (h' : τ=2*ρ-7*(m-1)) :
    τ=42*(g-1-m)+2*κ-7*(m-1) := by omega

theorem six_quotient {g ρ D τ : ℤ}
    (h : ρ=15*(g-1)) (h' : τ=2*ρ) (hv : D=7*g^2-5*g) :
    τ=30*(g-1) ∧ 6*D-τ=6*(7*g^2-10*g+5) := by
  constructor
  · omega
  · linear_combination 6*hv - h' - 2*h

end Axis


section Ruled

theorem far_delta (s r h β v u N : ℤ) :
    N*u*(u-1) + v*((s*r-1)*(s*h-1)+(s-1)*β) + v*(v-1)*s^2*r*h =
    N*u*(u-1)+s^2*r*h*v^2+(1-s*(r+h)+(s-1)*β)*v := by ring

theorem finite_pair (m r p q u w v z s t N : ℤ) :
    r*(p*(N*w+t*(m*r+1)*z)+q*(N*u+s*(m*r+1)*v)
       -m*p*q-N*u*w-s*t*r*(m*r+1)*v*z) =
    (N*r+1)*p*q-N*r*(p-u)*(q-w)-(m*r+1)*(p-s*r*v)*(q-t*r*z) := by ring

theorem finite_axis (m r p v s N : ℤ) :
    (N*r+1)*p-(m*r+1)*(p-s*r*v)=
      r*((N-m)*(p-s*r*v)+s*(N*r+1)*v) := by ring

theorem finite_self (N m p s r v u β : ℤ) :
    (2*p*(N*u+s*(m*r+1)*v)-m*p^2+(m-2)*p-2*(N*u+s*(m*r+1)*v))
      -(N*u*(u-1)+s^2*r*(m*r+1)*v^2+(1-s*(r+m*r+1)+(s-1)*β)*v) =
    (2*p*(N*u+s*(m*r+1)*v)-m*p^2-N*u^2-s^2*r*(m*r+1)*v^2)
      -p+(m-1)*(p-s*r*v)-N*u-(s+1)*v-(s-1)*β*v := by ring

theorem component_budget {N p u v m β V s l Q : ℤ} (h : l=(N+1-s)*u+v) :
    Q-p+(m-1)*V-N*u-(s+1)*v-(s-1)*β*v+l+u+v =
    Q-(p-u)+(m-1)*V-(s-1)*(u+(β+1)*v) := by rw [h]; ring

theorem graph_comparison {n D R ρ τ f g W : ℤ}
    (h : n*D=R+2*g+τ) (hf : W=R+2*f) (hr : ρ=f-g) :
    2*ρ-τ=W-n*D := by omega

theorem degree_total {N n u v l : ℤ} (hN : 0<N) (hv : 0<v)
    (h₁ : N*u+1≤l) (h₂ : 3*l+v≤N*n+1) : 3*u+1≤n := by
  by_contra! hn
  have hm := mul_le_mul_of_nonneg_left (show n ≤ 3*u by omega) hN.le
  linarith

theorem identity_formula (d n r u v : ℤ) :
    let m := d*n+2
    let h := m*r+1
    n*(d*u+h*v)-(d*u^2+2*h*u*v-r*h*v^2+(m-1)*(u-r*v)) =
      (n+1-2*u+r*v)*h*v-(r+1)*v-u-d*u^2 := by
  dsimp
  ring

theorem identity_strict {u d r v n h : ℤ}
    (hu : 0≤u) (hd : 1≤d) (hr : 1≤r) (hv : 1≤v)
    (hn : 3*u+1 ≤ n) (hh : 3*d*u+d+(2*r+1)*v ≤ h*v) :
    2*d*u^2 < (n+1-2*u+r*v)*h*v-(r+1)*v-u-d*u^2 := by
  have h0 : 1 ≤ r*v := by nlinarith
  have hd0 : 0 ≤ d*u := mul_nonneg (by omega) hu
  have h1 : u+3 ≤ n+1-2*u+r*v := by omega
  have h2 : 0 ≤ h*v := by linarith
  have ha := mul_le_mul_of_nonneg_right h1 h2
  have hb := mul_le_mul_of_nonneg_left hh (show 0≤u+3 by omega)
  have hc := mul_nonneg hu (show 0≤r*v by omega)
  have he := mul_le_mul_of_nonneg_left hd hu
  have hf := mul_nonneg hu (show 0≤v by omega)
  linarith

theorem rankone_bound {N H n M : ℤ} (hN : 2<N)
    (h : M-(n+1)-1 ≤ N*(M-(n+1))-n*(N-1)*H) : n*H≤M-n-1 := by
  by_contra! hbad
  have he := mul_le_mul_of_nonneg_left (show M-n ≤ n*H by omega)
    (show 0 ≤ N-1 by omega)
  linarith

end Ruled


section Blocks

theorem triple_additive {a b c ab ac : ℤ}
    (h : 2*ab=a+b-c) (h' : 2*ac=a+c-b) : ab+ac=a := by omega

theorem common_defect {a b c d ab ac ad x y z : ℤ}
    (hx : 2*x=a+b-ab) (hy : 2*y=a+c-ac) (hz : 2*z=a+ad-d) :
    2*(x+y-z)=a+b+c+d-ab-ac-ad := by omega

theorem dvr_defect {a b c x : ℤ} (h : c+x=a+b) (hx : 0≤x) :
    c-a-b≤0 ∧ (c-a-b=0 ↔ x=0) := by omega

theorem leaf_row {h k σ R e ε c J : ℚ} (hh : h ≠ 0)
    (hk : R*k=h*σ)
    (he : h*J-(h-1)=(e-1)*h-(k-1)-ε*e*h+c*k) :
    R*J=R*(1-ε)*e+(c-1)*σ := by
  apply mul_left_cancel₀ hh
  linear_combination R*he + (c-1)*hk

theorem leaf_shift {q σ e a b : ℚ} (h : e+q=σ*(1+a)) :
    q+σ*(b-a)=σ*(1+b)-e := by linear_combination h

theorem leaf_total (D E b K a : ℚ) :
    D*(b*K-a)-E*(b*K-1)=(D-E)*(b*K-1)-D*(a-1) := by ring

theorem graph_lattice {a g d w i j t : ℤ}
    (h₁ : i=w+g*a) (h₂ : i=d+j) (h₃ : t=j) :
    t=g*a-d+w := by omega

theorem six_axis {g s x y : ℤ}
    (hs : s=5*(g-1)) (h₁ : x=6*s-6*g) (h₂ : y=6*g) :
    x=24*g-30 ∧ x+y=30*(g-1) := by omega

theorem short_long_total {l s g d : ℤ} (h : 2*l=5*g+1) (hs : s=5*(g-1)) :
    (l-1)*(2*g-1)+d-1+s*(s-1)-2*g*(s-l)+2*g*s =
    5*(7*g^2-5*g)-(3*l-6)+(s+d)-30*(g-1) := by
  rw [hs]
  linear_combination (2*g+1)*h

theorem single_long {c g : ℤ} (h : 4*c=5*g+1) :
    5*g^2-(c-1)-(c-1)*(g-1)-c*g=2*c*g := by
  linear_combination -g*h

theorem enlarged_index {c g B w : ℤ}
    (h : 2*c*g=4*c*g-(B-2*c*g)+w) : w=B-4*c*g := by
  linear_combination -h

end Blocks


section Reduction

variable {ι F K : Type*} [Fintype ι] [DecidableEq ι] [Field F] [Field K] [CharZero K]

theorem residue_kernel (w x : ι → F) {c : F} (hc : c ≠ 0)
    (hw : ∑ j, w j = 0)
    (he : ∀ i, ∑ j, (w j + if i=j then c else 0)*x j=0) :
    ∀ i, x i=0 := by
  have h (i : ι) : (∑ j, w j*x j) + c*x i = 0 := by
    simpa [add_mul, sum_add_distrib, ite_mul] using he i
  intro i
  have same (j : ι) : x j=x i := by
    apply mul_left_cancel₀ hc
    exact add_left_cancel ((h j).trans (h i).symm)
  have hwx : ∑ j, w j*x j=0 := by
    calc
      _ = ∑ j, w j*x i := sum_congr rfl (fun j _ => by rw [same j])
      _ = 0 := by rw [← sum_mul, hw, zero_mul]
  have hh := h i
  rw [hwx, zero_add] at hh
  exact (mul_eq_zero.mp hh).resolve_left hc

theorem det_transfer (A : Matrix ι ι ℤ) (f : ℤ →+* F)
    (h : ∀ x : ι → F, (∀ i, ∑ j, f (A i j) * x j=0) → ∀ i, x i=0)
    (x : ι → K) (he : ∀ i, ∑ j, (A i j : K)*x j=0) : ∀ i, x i=0 := by
  have hinj : Function.Injective (f.mapMatrix A).mulVec := by
    intro y z heq
    have hz : (f.mapMatrix A).mulVec (y-z)=0 := by
      rw [Matrix.mulVec_sub, heq, sub_self]
    have eq0 := h (y-z) (fun i => congrFun hz i)
    exact sub_eq_zero.mp (funext eq0)
  have hs := Matrix.mulVec_injective_iff_isUnit.mp hinj
  rw [Matrix.isUnit_iff_isUnit_det, ← RingHom.map_det] at hs
  have hz : A.det ≠ 0 := by
    intro hz
    apply hs.ne_zero
    rw [hz, map_zero]
  let g := Int.castRingHom K
  have hg : Function.Injective (g.mapMatrix A).mulVec := by
    rw [Matrix.mulVec_injective_iff_isUnit, Matrix.isUnit_iff_isUnit_det, ← RingHom.map_det]
    exact isUnit_iff_ne_zero.mpr (Int.cast_ne_zero.mpr hz)
  have h0 : (g.mapMatrix A).mulVec x = 0 := funext he
  have hx := hg (h0.trans (Matrix.mulVec_zero (g.mapMatrix A)).symm)
  intro i
  rw [hx]
  rfl

def clearRows (A B : ι → ι → ℤ) : Matrix ι ι ℤ :=
  Matrix.of fun i j => A i j * ∏ k ∈ univ.erase j, B i k

theorem clear_row (A B : ι → ι → ℤ) (f : ℤ →+* F) (x : ι → F) (i : ι)
    (hB : ∀ j, f (B i j)≠0) :
    (∑ j, f (clearRows A B i j)*x j) =
      (∏ k, f (B i k))*(∑ j, f (A i j)/f (B i j)*x j) := by
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  simp only [clearRows, Matrix.of_apply, map_mul, map_prod]
  rw [← mul_prod_erase univ (fun k => f (B i k)) (mem_univ j)]
  have h := hB j
  field_simp

theorem lifted_kernel (A B : ι → ι → ℤ) (f : ℤ →+* F)
    (w : ι → F) {c d : F} (hc : c≠0) (hd : d≠0) (hw : ∑ j, w j=0)
    (hA : ∀ i j, f (A i j)=w j + if i=j then c else 0)
    (hB : ∀ i j, f (B i j)=d)
    (x : ι → K) (he : ∀ i, ∑ j, (A i j:K)/(B i j:K)*x j=0) :
    ∀ i, x i=0 := by
  apply det_transfer (clearRows A B) f
  · intro y hy
    apply residue_kernel w y hc hw
    intro i
    have hh := hy i
    have hnb (j : ι) : f (B i j) ≠ 0 := by rw [hB]; exact hd
    rw [clear_row A B f y i hnb] at hh
    have h0 := (mul_eq_zero.mp hh).resolve_left (prod_ne_zero_iff.mpr fun j _ => hnb j)
    calc
      _ = d * (∑ j, f (A i j) / f (B i j) * y j) := by
        rw [mul_sum]
        apply sum_congr rfl
        intro j _
        rw [hA,hB]
        field_simp
      _ = 0 := by rw [h0, mul_zero]
  · intro i
    let g := Int.castRingHom K
    have hb (j : ι) : g (B i j) ≠ 0 := by
      apply Int.cast_ne_zero.mpr
      intro hh
      apply hd
      rw [← hB i j, hh, map_zero]
    change (∑ j, g (clearRows A B i j)*x j)=0
    rw [clear_row A B g x i hb]
    have h : ∑ j, g (A i j)/g (B i j)*x j=0 := he i
    rw [h, mul_zero]

end Reduction


section Sweep

def den (p c r u : ℤ) : ℤ :=
  if u ≤ r then c+p*r-p*u else c+p*r+p^2-p*u

def num (p c r u : ℤ) : ℤ :=
  if u ≤ r then c+p*r-p^2 else c+p*r+p^2

def co (p c r u : ℤ) : ℤ :=
  if u < r then u-p else if u = r then u+c+p*(p-u-1) else u

theorem consecutive (p c r u : ℤ) :
    num p c (r-1) u * den p c r u - num p c r u * den p c (r-1) u =
    p^2 * co p c r u := by
  rcases lt_trichotomy u r with h | rfl | h
  · simp only [num, den, co, ite_eq_left h, ite_eq_left h.le, ite_eq_left (show u ≤ r-1 by omega)]
    ring
  · simp [num, den, co]
    ring
  · simp only [num, den, co, ite_eq_right h.not_gt, ite_eq_right h.ne', ite_eq_right h.not_ge,
        ite_eq_right (show ¬ u ≤ r-1 by omega)]
    ring

variable {ι F K : Type*} [Fintype ι] [DecidableEq ι] [Field F] [Field K] [CharZero K]

def entry (K : Type*) [Field K] (p c r u : ℤ) : K :=
  (num p c r u : K) / (den p c r u : K)

theorem denominator_class {p : ℤ} (f : ℤ →+* F) (hp : f p=0) (c r u : ℤ) :
    f (den p c r u)=f c := by
  have hp₀ : (p : F) = 0 := by simpa using hp
  unfold den
  split <;> simp [hp₀]

theorem entry_difference {p c : ℤ} (f : ℤ →+* F) (hp : f p=0) (hc : f c≠0)
    (r u : ℤ) :
    entry K p c (r-1) u - entry K p c r u =
      (p:K)^2 * ((co p c r u:K) / ((den p c r u * den p c (r-1) u : ℤ):K)) := by
  have h (i : ℤ) : (den p c i u : K)≠0 := by
    apply Int.cast_ne_zero.mpr
    intro hh
    apply hc
    rw [← denominator_class f hp c i u, hh, map_zero]
  have h₁ := h r
  have h₂ := h (r-1)
  have he := congrArg (fun x : ℤ => (x:K)) (consecutive p c r u)
  simp only [Int.cast_mul, Int.cast_sub, Int.cast_pow] at he
  unfold entry
  rw [Int.cast_mul]
  field_simp
  linear_combination he

theorem sweep_kernel {p c : ℤ} (f : ℤ →+* F)
    (hp : f p=0) (hne : p ≠ 0) (hc : f c≠0) (u : ι → ℤ)
    (hu : Function.Injective u) (hs : ∑ j, f (u j)=0) (x : ι → K)
    (h₁ : ∀ i, ∑ j, entry K p c (u i) (u j)*x j=0)
    (h₂ : ∀ i, ∑ j, entry K p c (u i-1) (u j)*x j=0) :
    ∀ j, x j=0 := by
  have hp₀ : (p : F) = 0 := by simpa using hp
  let A := fun i j => co p c (u i) (u j)
  let B := fun i j => den p c (u i) (u j) * den p c (u i-1) (u j)
  have ha (i j) : f (A i j)=f (u j) + if i=j then f c else 0 := by
    by_cases hij : i=j
    · subst j
      simp [A, co, hp₀]
    · have h : u j ≠ u i := fun h => hij (hu h.symm)
      simp only [A, co, ite_eq_right hij, ite_eq_right h, add_zero]
      split <;> simp [hp₀]
  have hb (i j) : f (B i j)=f c*f c := by
    simp only [B, map_mul, denominator_class f hp]
  apply lifted_kernel A B f (fun j => f (u j)) hc (mul_ne_zero hc hc) hs ha hb
  intro i
  have hpK : (p:K)≠0 := Int.cast_ne_zero.mpr hne
  apply mul_left_cancel₀ (pow_ne_zero 2 hpK)
  rw [mul_zero, mul_sum]
  calc
    _ = ∑ j, (entry K p c (u i-1) (u j)-entry K p c (u i) (u j))*x j := by
      apply sum_congr rfl
      intro j _
      rw [entry_difference f hp hc, mul_assoc]
    _ = 0 := by simp only [sub_mul, sum_sub_distrib, h₁, h₂, sub_zero]

end Sweep


section Interval

variable {F K : Type*} [Field F] [Field K] [CharZero K]

theorem sweep_interval (p : ℕ) (hp : 2 < p) (f : ℤ →+* F)
    (hchar : f (p:ℤ)=0) (hodd : (2:F)≠0) (c : ℤ) (hc : f c≠0)
    (x : Fin (p-1) → K)
    (h : ∀ r : ℤ, 0≤r → r<(p:ℤ) →
      ∑ j, entry K (p:ℤ) c r ((j.val:ℤ)+1)*x j=0) :
    ∀ j, x j=0 := by
  let u := fun j : Fin (p-1) => (j.val:ℤ)+1
  have hu : Function.Injective u := by
    intro i j e
    apply Fin.ext
    dsimp [u] at e
    omega
  have hpair (i : Fin (p-1)) : u i + u (Fin.revPerm i) = (p:ℤ) := by
    change (i.val:ℤ)+1+((i.rev.val:ℤ)+1)=(p:ℤ)
    rw [Fin.val_rev]
    omega
  have hs : ∑ j, f (u j) = 0 := by
    apply mul_left_cancel₀ hodd
    rw [mul_zero, two_mul]
    conv_lhs =>
      rhs
      rw [← Equiv.sum_comp Fin.revPerm (fun j => f (u j))]
    rw [← sum_add_distrib]
    exact sum_eq_zero fun i _ => by rw [← map_add, hpair, hchar]
  have hne : (p:ℤ)≠0 := by omega
  apply sweep_kernel f hchar hne hc u hu hs
  · intro i
    exact h (u i) (by dsimp [u]; omega) (by dsimp [u]; omega)
  · intro i
    exact h (u i-1) (by dsimp [u]; omega) (by dsimp [u]; omega)

end Interval


section Power

theorem sweep_prime {K : Type*} [Field K] [CharZero K]
    (p : ℕ) [Fact p.Prime] (hp : 2 < p)
    (c : ℕ) (hc1 : 0<c) (hc2 : c<p) (x : Fin (p-1) → K)
    (h : ∀ r : ℤ, 0≤r → r<(p:ℤ) →
      ∑ j, entry K (p:ℤ) (c:ℤ) r ((j.val:ℤ)+1)*x j=0) :
    ∀ j, x j=0 := by
  have nz (n : ℕ) (hn : 0<n) (hm : n<p) : (n:ZMod p) ≠ 0 := by
    rw [Ne, ZMod.natCast_eq_zero_iff]
    exact Nat.not_dvd_of_pos_of_lt hn hm
  have hn : (2:ZMod p) ≠ 0 := by simpa using nz 2 (by omega) hp
  refine sweep_interval (F := ZMod p) p hp (Int.castRingHom (ZMod p)) ?_ hn (c:ℤ) ?_ x h
  · simp
  · simpa using nz c hc1 hc2

theorem triple_weight (I J K D δ : ℤ) :
    K*(1+I+J+D*δ)+J*(1+I+K+D*δ)+I*(1+J+K+D*δ)=
    2*(I*J+I*K+J*K)+(1+δ*D)*(I+J+K) := by ring

theorem pole_value (P v a b h δ : ℤ) (hs : a+b=(1+δ)*h-v) :
    let K := 1+P*v
    K ∣ v^2*(2*(P*a*(P*b)+P*a*K+P*b*K)
        +(1+δ*P*h)*(P*a+P*b+K))
        -(2*a*b+(v-δ*h)*(v-(1+δ)*h)) := by
  dsimp
  have hU : P*a+P*b+(1+P*v)=1+P*((1+δ)*h) := by
    linear_combination P*hs
  rw [hU]
  refine ⟨2*a*b*(P*v-1)+2*v^2*P*(a+b)+
    v*(δ*h+(1+δ)*h)+δ*h*((1+δ)*h)*(P*v-1), ?_⟩
  ring

theorem numerator_reduce (v a b h δ : ℤ) (hs : a+b=(1+δ)*h-v) :
    2*a*b+(v-δ*h)*(v-(1+δ)*h)=a*(a-h)+b*(4*a+b-h) := by
  have hv : v=(1+δ)*h-a-b := by linarith
  rw [hv]
  ring

theorem cyclic_span {r x y l : ℤ} (hx : -r ≤ x ∧ x ≤ r)
    (hy : -r ≤ y ∧ y ≤ r) (hl : 2*r < l) (hd : l ∣ x-y) : x=y := by
  rcases hd with ⟨k,hk⟩
  rcases lt_trichotomy k 0 with hk' | hk' | hk'
  · have hn : k ≤ -1 := by omega
    have he := mul_le_mul_of_nonneg_left hn (show 0≤l by omega)
    linarith
  · rw [hk', mul_zero] at hk
    omega
  · have hn : 1 ≤ k := by omega
    have he := mul_le_mul_of_nonneg_left hn (show 0≤l by omega)
    linarith

end Power

#print axioms complete_pair
#print axioms both_sides
#print axioms parity_branch
#print axioms torsion_zero
#print axioms lower_upper
#print axioms supermodular_length
#print axioms submodular_loss
#print axioms polar_branch
#print axioms axis_length
#print axioms ordinary_length
#print axioms strict_length
#print axioms jet_recurrence
#print axioms jet_independent
#print axioms delayed_seven
#print axioms seven_no_rational_ratio
#print axioms seven_no_cancel
#print axioms seven_minor
#print axioms seventh_det
#print axioms seven_quotient
#print axioms six_quotient
#print axioms far_delta
#print axioms finite_pair
#print axioms finite_axis
#print axioms finite_self
#print axioms component_budget
#print axioms graph_comparison
#print axioms degree_total
#print axioms identity_formula
#print axioms identity_strict
#print axioms rankone_bound
#print axioms triple_additive
#print axioms common_defect
#print axioms dvr_defect
#print axioms leaf_row
#print axioms leaf_shift
#print axioms leaf_total
#print axioms graph_lattice
#print axioms six_axis
#print axioms short_long_total
#print axioms single_long
#print axioms enlarged_index
#print axioms residue_kernel
#print axioms det_transfer
#print axioms clear_row
#print axioms lifted_kernel
#print axioms consecutive
#print axioms denominator_class
#print axioms entry_difference
#print axioms sweep_kernel
#print axioms sweep_interval
#print axioms sweep_prime
#print axioms triple_weight
#print axioms pole_value
#print axioms numerator_reduce
#print axioms cyclic_span

end AxisDefect

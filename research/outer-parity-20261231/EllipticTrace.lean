import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Complex.Basic

namespace EllipticTrace

theorem squareResidual {K : Type} [Field K] (R S x y : K)
    (hr : R ≠ 0) (hf : R-x ≠ 0) :
    (S-y)^2/(R-x) = S^2/R+(S/R)^2*x-2*(S/R)*y+((S/R)*x-y)^2/(R-x) := by
  field_simp
  ring

theorem traceRule {K V : Type} [Field K] [AddCommGroup V] [Module K V]
    (a b c : K) (u v w z : V) (hu : u=0) (hv : v=0) (hw : w=0) :
    a • u + b • v + c • w + z = z := by simp [hu,hv,hw]

theorem relativeOrder (d : ℤ) (hd : 2 ≤ d) :
    -15-11+16+10*d=10*(d-1) ∧ 0 < 10*(d-1) ∧ 5*d ≠ 1 := by omega

theorem localOrder (r e k : ℤ) (hr : 1 ≤ r) (hk : 0 ≤ k)
    (hs : r = 1 → 1 ≤ k) :
    1-e ≤ k + 2*(r-1)-r-(e-1) := by omega

theorem divisibleLocal (e n : ℤ) (he : 0 < e)
    (h : 1-e ≤ n) (hn : e ∣ n) : 0 ≤ n := by
  obtain ⟨j,rfl⟩ := hn
  by_contra hh
  have hj : j ≤ -1 := by
    by_contra hk
    exact hh (mul_nonneg he.le (by omega))
  have hd := mul_le_mul_of_nonneg_left hj he.le
  omega

theorem proportional {K : Type} [Field K] (c x y u v : K)
    (h0 : 1=c^2*1) (h1 : x=c^2*u) (h2 : y=c^2*v) :
    x=u ∧ y=v := by
  have h : c^2=1 := by simpa using h0.symm
  simp [h] at h1 h2
  exact ⟨h1,h2⟩

theorem twoValues {K : Type} [Field K] (a b c d p q : K)
    (h : a*d-b*c ≠ 0) :
    ∃ u v, a*u+b*v=p ∧ c*u+d*v=q := by
  refine ⟨(d*p-b*q)/(a*d-b*c), (a*q-c*p)/(a*d-b*c), ?_, ?_⟩
  · rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, div_eq_iff h]
    ring
  · rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, div_eq_iff h]
    ring

theorem nonzeroMinor :
    (1348962471869869299159848701556809931250000 : ℕ) % 1009 = 592 := by decide

#print axioms squareResidual
#print axioms traceRule
#print axioms relativeOrder
#print axioms localOrder
#print axioms divisibleLocal
#print axioms proportional
#print axioms twoValues
#print axioms nonzeroMinor

end EllipticTrace

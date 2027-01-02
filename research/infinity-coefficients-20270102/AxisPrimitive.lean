import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.RingTheory.Polynomial.Basic

open Polynomial

namespace AxisPrimitive

variable {K : Type*} [Field K]

theorem parallel {A B a b : K[X]} (hc : IsCoprime A B)
    (he : a * B = b * A) : ∃ c, a = c * A ∧ b = c * B := by
  obtain ⟨l,r,hl⟩ := hc
  refine ⟨l * a + r * b, ?_, ?_⟩
  · linear_combination -a * hl + r * he
  · linear_combination -b * hl - l * he

theorem cancel_common {A B a b d : K[X]} (hd : d ≠ 0)
    (he : a * (d * B) - b * (d * A) = 0) :
    a * B = b * A := by
  apply mul_left_cancel₀ hd
  linear_combination he

theorem along {A B a b t : K[X]} (hc : IsCoprime A B)
    (he : a * B.comp t = b * A.comp t) :
    ∃ c, a = c * A.comp t ∧ b = c * B.comp t := by
  have hi : IsCoprime (A.comp t) (B.comp t) := by
    obtain ⟨l,r,h⟩ := hc
    refine ⟨l.comp t,r.comp t,?_⟩
    simpa only [add_comp, mul_comp, one_comp] using
      congrArg (fun x : K[X] => x.comp t) h
  exact parallel hi he

theorem tangent (c A B : K[X]) :
    c*A*derivative (c*B) - c*B*derivative (c*A) =
    c^2*(A*derivative B - B*derivative A) := by
  rw [derivative_mul, derivative_mul]
  ring

theorem row_factor (t A B c r f₂ g₂ : K[X]) :
    c*A.comp t*derivative (c*B.comp t) - c*B.comp t*derivative (c*A.comp t)
    + 2*f₂*(derivative t*r*B.comp t) - 2*g₂*(derivative t*r*A.comp t) =
    derivative t * (c^2*(A.comp t*(derivative B).comp t -
      B.comp t*(derivative A).comp t) + 2*r*(f₂*B.comp t-g₂*A.comp t)) := by
  rw [tangent, derivative_comp, derivative_comp]
  ring

theorem row_divisibility {t A B a b d f₂ g₂ J : K[X]}
    (hd : d ≠ 0) (hc : IsCoprime A B) (ht : derivative t ∣ d)
    (he : a*(d*B.comp t) - b*(d*A.comp t) = 0)
    (hj : a*derivative b - b*derivative a +
      2*f₂*(d*B.comp t) - 2*g₂*(d*A.comp t) = J) :
    derivative t ∣ J := by
  obtain ⟨c,ha,hb⟩ := along hc (cancel_common hd he)
  obtain ⟨r,hr⟩ := ht
  rw [ha,hb,hr,row_factor] at hj
  exact ⟨_,hj.symm⟩

theorem reduced (p q : K[X]) (hq : q ≠ 0) :
    ∃ D A B, p = D*A ∧ q = D*B ∧ IsCoprime A B := by
  classical
  let _ : GCDMonoid K[X] := EuclideanDomain.gcdMonoid K[X]
  have hn : gcd p q ≠ 0 := by
    intro he
    have h := gcd_dvd_right p q
    rw [he,zero_dvd_iff] at h
    exact hq h
  refine ⟨gcd p q,p / gcd p q,q / gcd p q,?_,?_,isCoprime_div_gcd_div_gcd hq⟩
  · exact (EuclideanDomain.mul_div_cancel' hn (gcd_dvd_left p q)).symm
  · exact (EuclideanDomain.mul_div_cancel' hn (gcd_dvd_right p q)).symm

theorem axis_divisor {t f g a b f₂ g₂ J : K[X]}
    (hg : derivative (g.comp t) ≠ 0)
    (he : a*derivative (g.comp t) - b*derivative (f.comp t) = 0)
    (hj : a*derivative b - b*derivative a +
      2*f₂*derivative (g.comp t) - 2*g₂*derivative (f.comp t) = J) :
    derivative t ∣ J := by
  have hn : derivative g ≠ 0 := by
    intro hd
    rw [derivative_comp,hd,zero_comp,mul_zero] at hg
    contradiction
  obtain ⟨D,A,B,hf,hb,hc⟩ := reduced (derivative f) (derivative g) hn
  have lef : derivative (f.comp t) = derivative t * D.comp t * A.comp t := by
    rw [derivative_comp,hf,mul_comp,mul_assoc]
  have rig : derivative (g.comp t) = derivative t * D.comp t * B.comp t := by
    rw [derivative_comp,hb,mul_comp,mul_assoc]
  have hd : derivative t * D.comp t ≠ 0 := by
    intro h
    rw [rig,h,zero_mul] at hg
    contradiction
  rw [lef,rig] at he hj
  exact row_divisibility hd hc (dvd_mul_right _ _) he hj

theorem only_affine [CharZero K] {t f g a b f₂ g₂ : K[X]} {c : K}
    (hc : c ≠ 0) (hg : derivative (g.comp t) ≠ 0)
    (he : a*derivative (g.comp t) - b*derivative (f.comp t) = 0)
    (hj : a*derivative b - b*derivative a +
      2*f₂*derivative (g.comp t) - 2*g₂*derivative (f.comp t) = C c) :
    t.natDegree = 1 := by
  have le := natDegree_le_of_dvd (axis_divisor hg he hj) (C_ne_zero.mpr hc)
  have hn := derivative_ne_zero.mp hg
  rw [natDegree_comp] at hn
  rw [natDegree_derivative, natDegree_C] at le
  have ht : t.natDegree ≠ 0 := by
    intro he'
    rw [he',mul_zero] at hn
    contradiction
  omega

theorem critical_tangent {A B a b c d f₂ g₂ u v J : K}
    (hj : a*d - b*c + 2*f₂*v - 2*g₂*u = J)
    (hu : u = 0) (hv : v = 0) (ha : a = A) (hb : b = B) :
    A*d - B*c = J := by simpa [hu,hv,ha,hb] using hj

theorem poles_forbidden {a b c d f₂ g₂ u v J : K}
    (hj : a*d - b*c + 2*f₂*v - 2*g₂*u = J)
    (hJ : J ≠ 0) (ha : a = 0) (hb : b = 0)
    (hf : f₂ = 0) (hg : g₂ = 0) : False := by
  apply hJ
  simpa [ha,hb,hf,hg] using hj.symm

theorem higher_example (x s : K) :
    s * (48*s^5 + 36*x*s^2) - (4*s^3+x) * (12*s^3+6*x) = -6*x^2 := by
  ring

theorem compensated_row (a b c d z u v : K) :
    (a * z) * (d * z + b * v) - (b * z) * (c * z + a * v) + u =
      z^2*(a*d-b*c)+u := by ring

#print axioms parallel
#print axioms cancel_common
#print axioms along
#print axioms tangent
#print axioms row_factor
#print axioms row_divisibility
#print axioms reduced
#print axioms axis_divisor
#print axioms only_affine
#print axioms critical_tangent
#print axioms poles_forbidden
#print axioms higher_example
#print axioms compensated_row

end AxisPrimitive

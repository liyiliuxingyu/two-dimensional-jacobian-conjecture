import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.RingTheory.Polynomial.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace CrossPowers

open Polynomial

variable {K : Type*} [CommRing K]

noncomputable def op (L A F : K[X]) := L*derivative (derivative F)+A*derivative F

noncomputable def cross (L A D F G : K[X]) :=
  2*L*(derivative F*G-F*derivative G)+(A-D)*F*G

theorem prodOp (L A B f : K[X]) :
    op L A (B*f)=op L A B*f+2*L*derivative B*derivative f+B*op L A f := by
  unfold op
  simp only [derivative_mul,map_add]
  ring

theorem prodCross (L A D B f g : K[X]) :
    cross L A D (B*f) (B*g)=B^2*cross L A D f g := by
  unfold cross
  simp only [derivative_mul]
  ring

theorem reduced (L A D B f g U V : K[X])
    (hf : op L A (B*f)=U*(B*f)) (hg : op L D (B*g)=V*(B*g)) :
    derivative B*cross L A D f g =
      B*((U-V)*f*g-op L A f*g+op L D g*f) := by
  rw [prodOp] at hf hg
  unfold op at *
  unfold cross
  linear_combination g*hf - f*hg

theorem cube (L A D B f g U V : K[X]) (hc : IsCoprime B (derivative B))
    (hf : op L A (B*f)=U*(B*f)) (hg : op L D (B*g)=V*(B*g)) :
    B^3 ∣ cross L A D (B*f) (B*g) := by
  have h : B ∣ derivative B*cross L A D f g :=
    ⟨_,reduced L A D B f g U V hf hg⟩
  obtain ⟨q,hq⟩ := hc.dvd_of_dvd_mul_left h
  rw [prodCross,hq]
  exact ⟨q,by ring⟩

noncomputable def raiseOp (z m h F W : K[X]) :=
  F*(z*derivative W-(2*m-h)*W)-3*W*(z*derivative F-m*F)

theorem fourth (z m h B f W : K[X]) (hc : B^3 ∣ W) :
    B^4 ∣ raiseOp z m h (B*f) W := by
  obtain ⟨w,rfl⟩ := hc
  refine ⟨raiseOp z m h f w, ?_⟩
  unfold raiseOp
  rw [derivative_mul,derivative_mul,derivative_pow]
  rw [map_natCast]
  norm_num
  ring

theorem both (L A D B f g U V z m h : K[X]) (hc : IsCoprime B (derivative B))
    (hf : op L A (B*f)=U*(B*f)) (hg : op L D (B*g)=V*(B*g)) :
    B^4 ∣ raiseOp z m h (B*f) (cross L A D (B*f) (B*g)) :=
  fourth z m h B f _ (cube L A D B f g U V hc hf hg)

theorem productError (s r : ℚ) (hs : 0<s) (hr : s<2*r) :
    s<2*min r s := by
  rcases le_total r s with h|h
  · rwa [min_eq_left h]
  · rw [min_eq_right h]
    linarith

theorem largePrime (p h s : ℚ) (hp : 7≤p) (hs : 0<s)
    (hm : p*(p-1)*s≤p+1) (hh : 2*h≤p+1) :
    s<2*(1-h*s) := by
  have h1 : (p+2)*(p+1)<2*(p*(p-1)) := by nlinarith
  have h2 : (p+2)*(p*(p-1)*s) ≤ (p+2)*(p+1) := by
    exact mul_le_mul_of_nonneg_left hm (by linarith)
  have h3 : (p+2)*s<2 := by
    apply lt_of_mul_lt_mul_left _ (show 0≤p*(p-1) by nlinarith)
    linarith
  nlinarith

theorem five (h s : ℚ) (hh : h=2 ∨ h=3) (hs : s≤3/10)
    (he : 2*(1-h*s)≤s) : h=3 ∧ 2/7≤s := by
  rcases hh with rfl|rfl <;> constructor <;> linarith

theorem first (c : ℚ) :
    1+2*(4*c/(1*2))=4*c+1 ∧ 1+2*(4*c/(2*3))=(4*c+3)/3 := by
  constructor <;> ring

theorem second (c : ℚ) :
    4*(16*c*(c-1)/(1*2*3*4))+4*c/(1*2)-1/3=(4*c+1)*(2*c-1)/3 ∧
    4*(16*c*(c-1)/(2*3*4*5))+4*c/(2*3)-1/5=(4*c+3)*(2*c-1)/15 := by
  constructor <;> ring

theorem secondTerm (u v b q : K) :
    2*(2*q*u^2+b*u*(b*v)-2*q*v^2-b*v*(b*u))+(u-v)*(b*u+b*v)
       =(4*q+b)*(u^2-v^2) := by ring

#print axioms prodOp
#print axioms prodCross
#print axioms reduced
#print axioms cube
#print axioms fourth
#print axioms both
#print axioms productError
#print axioms largePrime
#print axioms five
#print axioms first
#print axioms second
#print axioms secondTerm

end CrossPowers

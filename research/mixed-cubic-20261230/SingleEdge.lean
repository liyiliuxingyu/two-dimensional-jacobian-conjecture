import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace SingleEdge

theorem origins (i j l : ℤ) (hi : 0≤i) (hj : 0≤j) (hl : 2≤l)
    (ht : 4*i+(4*l-3)*j≤7) :
    (i=0 ∧ j=0) ∨ (i=1 ∧ j=0) ∨ (i=0 ∧ j=1 ∧ l=2) := by
  have h1 : 5*j≤(4*l-3)*j := by nlinarith
  have hv : j=0 ∨ j=1 := by omega
  rcases hv with hj0 | hj1
  · subst j
    omega
  · subst j
    omega

theorem sixthAndSeventh (h : ℤ) (hh : 2≤h) :
    let n:=3*h+1
    let p:=4*h
    3*(n-4)-2*(p-6)=h+3 ∧ 3*(n-5)-2*(p-7)=h+2 ∧
      1≤n-5 ∧ p≥7 := by
  dsimp
  omega

theorem slopeDegrees : 35*86+49*61=5999 := by norm_num

variable {K : Type*} [Field K]

theorem mixedWeight (h s a b t r : K)
    (ha : a=h*s*t) (hb : 2*b=h*(h-1)*s*t^2) (hr : r=h*s) :
    2*r*b=(h-1)*a^2 := by
  rw [hr,ha]
  linear_combination h*s*hb

theorem crossWeight (h s a r t : K) (ha : a=h*s*t) :
    h*s*((h-1)*r*t)=(h-1)*r*a := by rw [ha]; ring

theorem combineNumerators (b h : K) :
    2*((36*h-6)*b-5*h)-(36*b*h-h-3)=3*(3*h-1)*(4*b-1) := by ring

theorem recover (x l m a b u v : K)
    (h0 : a*x+u=0) (h1 : b*x+v=0) (hn : l*a+m*b=1) :
    x= -l*u-m*v ∧ b*u-a*v=0 := by
  constructor
  · linear_combination l*h0+m*h1-x*hn
  · linear_combination b*h0-a*h1

theorem residual (E G P Q : K) (h0 : E*P=0) (h1 : G*P=0)
    (h2 : E*Q=0) (h3 : G*Q=0) (hn : E≠0 ∨ G≠0) : P=0 ∧ Q=0 := by
  rcases hn with hE | hG
  · exact ⟨(mul_eq_zero.mp h0).resolve_left hE, (mul_eq_zero.mp h2).resolve_left hE⟩
  · exact ⟨(mul_eq_zero.mp h1).resolve_left hG, (mul_eq_zero.mp h3).resolve_left hG⟩

#print axioms origins
#print axioms sixthAndSeventh
#print axioms slopeDegrees
#print axioms mixedWeight
#print axioms crossWeight
#print axioms combineNumerators
#print axioms recover
#print axioms residual

end SingleEdge

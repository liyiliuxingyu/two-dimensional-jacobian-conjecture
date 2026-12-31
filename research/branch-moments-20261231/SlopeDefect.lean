import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Polynomial
namespace SlopeDefect

variable {K : Type*} [Field K]

theorem expand (A h f p v y k R e : K)
    (hk : 2*A*p=2*h*k+3*h*f) (he : e=h^2-R^2*A^3) :
    A*(4*(3*h*y^2+2*v*y+p)^2-9*R^2*(f+A*y^2)*(2*A*y)^2) =
      36*A*e*y^4+48*A*h*v*y^3+(24*h^2*k+36*e*f+16*A*v^2)*y^2+
        16*A*v*p*y+4*A*p^2 := by
  rw [he]
  linear_combination 12*h*y^2*hk

theorem derivativeRatio (u v a b j t r q : K)
    (h1 : j*b=t*a) (h2 : 2*t=3*r*j*q+2*u) (h4 : v=q^2) :
    (4*b^2-9*r^2*v*a^2)*j^2=4*a^2*u*(3*r*j*q+u) := by
  rw [h4]
  linear_combination 4*(j*b+t*a)*h1+a^2*(2*t+3*r*j*q+2*u)*h2

theorem atZero [CharZero K] (f u v : K[X]) (hu : eval 0 u=8) (hv : eval 0 v=0)
    (r : K) : 4*u^2-9*C r^2*f*v^2≠0 := by
  intro e
  have h := congrArg (eval 0) e
  simp only [eval_sub,eval_mul,eval_pow,eval_ofNat,eval_zero,hu,hv] at h
  norm_num at h

theorem common (f u v g a b : K[X]) (r : K) (hu : u=g*b) (hv : v=g*a) :
    4*u^2-9*C r^2*f*v^2=g^2*(4*b^2-9*C r^2*f*a^2) := by
  rw [hu,hv]
  ring

theorem degreeLower (g y f : K[X]) (he : f=g^2*y) (hn : f≠0) :
    2*g.natDegree ≤ f.natDegree := by
  have hy : y≠0 := by intro e; apply hn; rw [he,e,mul_zero]
  have hg : g≠0 := by intro e; apply hn; rw [he,e]; ring
  rw [he,natDegree_mul (pow_ne_zero 2 hg) hy,natDegree_pow]
  omega

theorem upperOrders (j z t v p k e : ℤ) (hj : j≥2)
    (ht : 2*t=4*z+2-j) (hp : p=t+j) (hv : v=z+2-2*j)
    (hk : k=2+2*z-3*j) (he : e=j+2) :
    let d := 3*j+2+4*z
    2*j+e+4*z=d ∧ 2*j+3*j+v+3*z=d ∧ 6*j+k+2*z=d ∧
      e+t+2*z<d ∧ 2*j+2*v+2*z<d ∧ 2*j+v+p+z<d ∧ 2*j+2*p=d := by
  dsimp only
  omega

theorem improve (j z t g m : ℕ) (ht : 2*t+j=4*z+2) (hg : g+2=5*j+t)
    (hl : 2*g≤m) (hu : m≤4*(j+2+4*z)) :
    5*j≤12*z+10 := by omega

theorem narrow (j z t : ℕ) (hj : 6≤j) (hz : z%2=1) (hs : z+2≤j)
    (hc : 5*j≤12*z+10) (ht : 2*t+j=4*z+2) :
    3≤z ∧ j≤3*z ∧ 2*(j+z)<5*j-2 ∧ 3≤t ∧ 2*t≤3*z ∧
      2*t<2*(j+z) := by omega

theorem four (j z : ℕ) (hz : z%2=1) (z3 : 3≤z)
    (hc : 5*j≤12*z+10) (ht : 8+j=4*z+2) :
    ((z=3 ∧ j=6) ∨ (z=5 ∧ j=14)) ∧ (4*(j+z)-5)%3≠0 := by omega

#print axioms expand
#print axioms derivativeRatio
#print axioms atZero
#print axioms common
#print axioms degreeLower
#print axioms upperOrders
#print axioms improve
#print axioms narrow
#print axioms four

end SlopeDefect

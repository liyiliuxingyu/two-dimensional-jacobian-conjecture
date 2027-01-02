import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace ProjectiveJet

theorem smallIndex (a l d k : ℤ) (ha : 2 ≤ a) (hl : 1 ≤ l)
    (hd : 0 ≤ d) (hk : 1 < k) (he : 2 = a*l-1+d*k) :
    a=3 ∧ l=1 ∧ d=0 := by
  have hdk : 0 ≤ d*k := by nlinarith
  have hla : 2*l ≤ a*l := by nlinarith
  have h1 : l=1 := by omega
  subst l
  by_cases hp : d=0
  · subst d
    omega
  · have hdp : 1 ≤ d := by omega
    have hkp : 2 ≤ k := by omega
    have hx : 2 ≤ d*k := by nlinarith
    omega

theorem nextIndex (h : ℤ) (hh : 0<h) (hc : h%3=2) : h=2 ∨ 5≤h := by omega

theorem forbiddenThree (h k : ℤ) (hc : h%3=2) (hk : 5*h+1=3*k) : False := by
  omega

theorem firstDrop (a i j l : ℤ) (ha : 2≤a) (hl : 1≤l)
    (hc : a≠2 ∨ l≠1) (hi : 0≤i) (hj : 0≤j) (hn : 1≤i+j) :
    7≤i*(3*a+1)+j*(l*(3*a+1)-3) := by
  have hll : 10 ≤ l*(3*a+1) := by
    rcases hc with hx | hx
    · have ha3 : 3 ≤ a := by omega
      nlinarith
    · have hl2 : 2 ≤ l := by omega
      nlinarith
  have h1 : 7*i≤i*(3*a+1) := by nlinarith
  have h2 : 7*j≤j*(l*(3*a+1)-3) := by nlinarith
  omega

variable {K : Type*} [Field K]

theorem fourthLayer (b h w g T U : K)
    (he : b*(h+2)*U - (w-1)*(w*g^2*T) = h*w*(w-1)*g^2*T/2)
    (ht : (2:K) ≠ 0) :
    (h+2)*(2*b*U-w*(w-1)*g^2*T)=0 := by
  have hq := div_mul_cancel₀ (h*w*(w-1)*g^2*T) ht
  linear_combination 2*he + hq

theorem determinant (h w : K) :
    (h-1)*(h+2)+(4*h+6*w+2)*(2*h+6*w+1)=9*(h+2*w)*(h+2*w+1) := by
  ring

theorem bothProducts (A B C D u v e y z : K)
    (h0 : (A*e+B*y)*z + u=0) (h1 : (C*e+D*y)*z + v=0) :
    D*u-B*v=(B*C-A*D)*e*z ∧ A*v-C*u=(B*C-A*D)*y*z := by
  constructor
  · linear_combination D*h0-B*h1
  · linear_combination A*h1-C*h0

theorem quadratic (a b c e y z : K) :
    (a*e^2+b*e*y+c*y^2)*z=a*e*(e*z)+(b*e+c*y)*(y*z) := by ring

theorem separateFinite (x : K) (hx : x≠1) : x^2-2*x+1≠0 := by
  rw [show x^2-2*x+1=(x-1)^2 by ring]
  exact pow_ne_zero _ (sub_ne_zero.mpr hx)

theorem separateInfinite (x : K) (hx : x≠1) (h0 : x≠0) : x^3-2*x^2+x≠0 := by
  rw [show x^3-2*x^2+x=x*(x-1)^2 by ring]
  exact mul_ne_zero h0 (pow_ne_zero _ (sub_ne_zero.mpr hx))

#print axioms smallIndex
#print axioms nextIndex
#print axioms forbiddenThree
#print axioms firstDrop
#print axioms fourthLayer
#print axioms determinant
#print axioms bothProducts
#print axioms quadratic
#print axioms separateFinite
#print axioms separateInfinite

end ProjectiveJet
